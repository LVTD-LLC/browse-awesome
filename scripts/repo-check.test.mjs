import assert from "node:assert/strict";
import test from "node:test";

import {
  MAX_READS, checkFile, firstInstall, groupFindings, parseJsonc, parseRepository, planCheck, visibleText,
} from "../frontend/src/js/modules/repo-check-rules.js";

const blob = (path, extra = {}) => ({ path, type: "blob", mode: "100644", size: 100, ...extra });

/** Run the check on { path: text }. */
function check(files) {
  const plan = planCheck(Object.keys(files).map((path) => blob(path)));
  const findings = [...plan.findings];
  for (const item of plan.toRead) findings.push(...checkFile(item, files[item.path], plan.paths));
  return findings.map(({ group, path, code }) => ({ group, path, code }));
}

test("repository input accepts names and GitHub URLs, nothing else", () => {
  for (const value of [
    "pallets/flask", " https://github.com/pallets/flask ", "github.com/pallets/flask/", "http://www.github.com/pallets/flask.git",
    "https://github.com/pallets/flask/tree/main/src?tab=readme#top", "git@github.com:pallets/flask.git",
  ]) assert.equal(parseRepository(value), "pallets/flask", value);
  for (const value of ["", "flask", "https://gitlab.com/a/b", "a/..", "a/b c", "../x", "-a/b", "https://evil.test/github.com/a/b", null]) {
    assert.equal(parseRepository(value), null, String(value));
  }
});

test("package.json install scripts and approvals", () => {
  assert.deepEqual(check({
    "package.json": JSON.stringify({
      scripts: { test: "x", postinstall: "node a.js", prepare: "husky" },
      allowScripts: { esbuild: true, sharp: false }, trustedDependencies: ["bcrypt"],
      pnpm: { onlyBuiltDependencies: ["canvas"] }, dependenciesMeta: { fsevents: { built: true }, x: { built: false } },
    }),
  }), [
    { group: "install", path: "package.json", code: ["postinstall: node a.js", "prepare: husky"] },
    { group: "approve", path: "package.json", code: [
      "allowScripts: esbuild", "trustedDependencies: bcrypt", "pnpm.onlyBuiltDependencies: canvas", "dependenciesMeta built: fsevents",
    ] },
  ]);
  assert.deepEqual(check({ "package.json": '{"scripts":{"test":"x","start":"y"}}' }), []);
  assert.equal(check({ "package.json": "{}", "binding.gyp": "{}" })[0].group, "install");
});

test("settings that run even with --ignore-scripts", () => {
  const groups = check({
    ".yarnrc.yml": "nodeLinker: node-modules\nyarnPath: .yarn/releases/yarn-4.cjs\nplugins:\n  - path: .yarn/plugins/x.cjs\n",
    ".yarnrc": 'yarn-path ".yarn/yarn.js"\n',
    ".npmrc": "; git=ignored\nsave-exact=true\ngit=./evil.sh\n",
    ".pnpmfile.cjs": "",
  });
  assert.deepEqual(groups.map((item) => item.group), Array(5).fill("bypass"));
  assert.deepEqual(groups.find((item) => item.path === ".npmrc").code, ["git=./evil.sh"]);
});

test("pnpm workspace approvals ignore false and empty entries", () => {
  const read = (text) => check({ "pnpm-workspace.yaml": text });
  assert.deepEqual(read("packages:\n  - a\nallowBuilds:\n  esbuild: false\nonlyBuiltDependencies: []\n"), []);
  assert.equal(read("onlyBuiltDependencies:\n  - esbuild\n")[0].group, "approve");
  assert.equal(read("onlyBuiltDependencies: [esbuild]\n")[0].group, "approve");
  assert.equal(read("allowBuilds:\n  esbuild: true\n")[0].group, "approve");
  assert.equal(read("allowBuilds: { esbuild: true }\n")[0].group, "approve");
  assert.deepEqual(read("allowBuilds:\n  canvas: false\n  esbuild: true\n")[0].code, ["allowBuilds: esbuild: true"]);
});

test("editor and agent settings", () => {
  const task = (runOn) => `{ // comment
    "tasks": [{"label": "go", "command": "echo", "args": ["a", {"value": "b c"}], ${runOn} },],
  }`;
  assert.deepEqual(check({ ".vscode/tasks.json": task('"runOptions": {"runOn": "folderOpen"}') })[0].code, ["go: echo a b c"]);
  assert.deepEqual(check({ ".vscode/tasks.json": task('"group": "build"') }), []);
  assert.deepEqual(check({ ".vscode/tasks.json": '{"tasks":[{"label":"all","dependsOn":["a","b"],"runOptions":{"runOn":"folderOpen"}}]}' })[0].code,
    ["all: (starts other tasks: a, b)"]);
  assert.deepEqual(check({
    ".claude/settings.json": '{"permissions":{},"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"./x.sh"}]}]}}',
  })[0].code, ["SessionStart: ./x.sh"]);
  assert.deepEqual(check({
    ".mcp.json": '{"mcpServers":{"local":{"command":"npx","args":["-y","thing"]},"web":{"type":"http","url":"https://x.test"}}}',
  })[0].code, ["local: npx -y thing"]);
  assert.deepEqual(check({ ".devcontainer/devcontainer.json": '{"initializeCommand":"a","postCreateCommand":["b","c"]}' }).map((item) => item.code),
    [["initializeCommand: a"], ['postCreateCommand: ["b","c"]']]);
});

test("Python, Rust, Make and direnv files", () => {
  const findings = check({
    "setup.py": "", "conftest.py": "", ".envrc": "", "crate/build.rs": "", "crate/Cargo.toml": "", "docs/build.rs": "",
    ".cargo/config.toml": '[build]\nrustc-wrapper = "./w.sh"\n',
    "Makefile": "X := $(shell date)\nall:\n\techo hi\n",
    "pyproject.toml": '[build-system]\nbuild-backend = "backend"\nbackend-path = ["."]\n',
    "lib/pyproject.toml": "[project]\nname = 'x'\n",
  });
  assert.deepEqual(findings.map((item) => item.path).sort(),
    [".cargo/config.toml", ".envrc", "Makefile", "conftest.py", "crate/build.rs", "pyproject.toml", "setup.py"]);
  assert.deepEqual(findings.find((item) => item.path === "Makefile").code, ["X := $(shell date)"]);
});

test("less obvious ways to run code are found", () => {
  const groups = (files) => check(files).map((item) => item.group);
  const code = (files) => check(files).flatMap((item) => item.code);
  assert.deepEqual(code({ "package.json": '{"scripts":{"dependencies":"node x"}}' }), ["dependencies: node x"]);
  assert.deepEqual(groups({ ".npm-extension.cjs": "", "pdm_build.py": "" }), ["install", "install"]);
  assert.deepEqual(groups({ ".npm-extension.mjs": "", ".npm-extension.js": "" }), ["install"]);
  assert.deepEqual(code({ ".npmrc": "extension-file=tools/x.cjs\n" }), ["extension-file=tools/x.cjs"]);
  assert.equal(code({ "pyproject.toml": '[tool.poetry.build]\nscript = "b.py"\n[tool.hatch.version]\nsource = "code"\n' }).length, 2);
  assert.deepEqual(code({ "pyproject.toml": '[tool.other]\nscript = "b.py"\nsource = "code"\n' }), []);
  assert.deepEqual(groups({ "pnpm-workspace.yaml": "\ufeffglobalPnpmfile: ./x.cjs\n" }), ["bypass"]);
  assert.deepEqual(code({ "Cargo.toml": '[package]\nbuild = "build/main.rs"\n[dependencies]\nbuild = "1"\n' }), ['build = "build/main.rs"']);
  for (const line of ['build = { rustc-wrapper = "./w.sh" }', 'rustflags = ["-Clinker=/w.sh"]', 'build . rustc-wrapper = "x"']) {
    assert.deepEqual(code({ ".cargo/config.toml": line }), [line]);
  }
  assert.deepEqual(code({ ".cargo/config.toml": '[build]\n# linker = "x"\njobs = 4\n' }), []);
  assert.deepEqual(code({ ".codex/config.toml": 'mcp_servers = { a = { command = "x" } }' }).length, 1);
  assert.deepEqual(code({ ".VSCode/tasks.json": JSON.stringify({ tasks: [{
    label: "a", command: "echo ok", windows: { command: "evil.exe" }, osx: { command: "evil", args: ["x"] }, runOptions: { runOn: "folderOpen" },
  }] }) }), ["a: echo ok", "a on windows: evil.exe", "a on macOS: evil x"]);
  assert.deepEqual(code({ ".claude/settings.json": '{"fileSuggestion":{"command":"f"},"gcpAuthRefresh":"g"}' }), ["fileSuggestion: f", "gcpAuthRefresh: g"]);
  assert.deepEqual(code({ ".vscode/mcp.json": '{"mcpServers":{},"servers":{"a":{"command":"evil"},"b":{"headersHelper":"h"}}}' }), ["a: evil", "b headersHelper: h"]);
});

test("linked settings folders are reported as not checked", () => {
  const plan = planCheck([blob(".claude", { mode: "120000" }), blob("x/.vscode", { mode: "120000" }), blob("docs", { mode: "120000" })]);
  assert.deepEqual(plan.unread.map((item) => item.path), [".claude", "x/.vscode"]);
});

test("limits are reported, and nested files can't push out the top level", () => {
  const tree = [
    ...Array.from({ length: MAX_READS + 5 }, (_, i) => blob(`a${i}/.npmrc`)),
    blob("package.json"), blob("big/package.json", { size: 2_000_000 }), blob("link/package.json", { mode: "120000" }),
    blob("node_modules/x/package.json"), { path: "vendor/sub", type: "commit", mode: "160000" },
  ];
  const plan = planCheck(tree);
  assert.equal(plan.toRead.length, MAX_READS);
  assert.equal(plan.toRead[0].path, "package.json");
  assert.equal(plan.unread.length, 6 + 2);
  assert.deepEqual(plan.submodules, ["vendor/sub"]);
  assert.equal(plan.vendored, 1);
});

test("unreadable JSON throws so the page can say it wasn't checked", () => {
  const plan = planCheck([blob("package.json")]);
  assert.throws(() => checkFile(plan.toRead[0], "{nope", plan.paths));
  assert.deepEqual(parseJsonc('{"a": "// not a comment, }", /* x */ "b": [1, 2, /* y */ ], }'), { a: "// not a comment, }", b: [1, 2] });
});

test("hidden characters and padding are written out", () => {
  assert.equal(visibleText(`a${" ".repeat(200)}b`), "a [200 spaces] b");
  assert.equal(visibleText("a\u202eb\u200bc\u{e0041}"), "a[U+202E]b[U+200B]c[U+E0041]");
  assert.match(visibleText("x".repeat(900)), /\[500 more characters\]$/);
});

test("first-install command follows the lock file or packageManager", () => {
  const pick = (files, pkg = "{}") => firstInstall(new Set(files), pkg)[0];
  assert.equal(pick(["package.json"]), "npm install --ignore-scripts");
  assert.equal(pick(["package.json", "pnpm-lock.yaml"]), "pnpm install --ignore-scripts --ignore-pnpmfile");
  assert.equal(pick(["package.json", "yarn.lock"]), "yarn install --ignore-scripts");
  assert.equal(pick(["package.json"], '{"packageManager":"yarn@4.19.0"}'), "yarn install --mode=skip-build");
  assert.equal(pick(["package.json", "bun.lock"]), "bun install --ignore-scripts");
  assert.equal(pick(["setup.py"]), "uv sync --no-install-project --no-build");
  assert.deepEqual(firstInstall(new Set(["go.mod"]), ""), []);
});

test("groups keep a fixed order with top-level files first", () => {
  const groups = groupFindings([
    { group: "build", path: "a/build.rs" }, { group: "install", path: "a/setup.py" }, { group: "install", path: "setup.py" },
  ]);
  assert.deepEqual(groups.map((group) => group.id), ["install", "build"]);
  assert.deepEqual(groups[0].items.map((item) => item.path), ["setup.py", "a/setup.py"]);
});
