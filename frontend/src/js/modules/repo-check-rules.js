/*
 * Rules for the repository check tool: which files can run code, and when.
 * Pure functions only, so scripts/repo-check.test.mjs can run them in Node.
 * Everything here is third-party text. Callers must render it with textContent.
 */

export const GROUPS = [
  { id: "bypass", title: "Can run even with install scripts turned off" },
  { id: "install", title: "Can run when you install" },
  { id: "approve", title: "Lets dependencies run their install scripts" },
  { id: "open", title: "Can run when you open the folder" },
  { id: "build", title: "Can run when you build or test" },
];

const MAX_TEXT = 400;
const MAX_FILE_BYTES = 1_000_000;
export const MAX_READS = 100;

/** Accepts owner/repo or a github.com URL. Returns "owner/repo" or null. */
export function parseRepository(input) {
  let value = String(input || "").trim();
  value = value.replace(/^git@github\.com:/i, "").replace(/^(https?:\/\/)?(www\.)?github\.com\//i, "");
  value = value.split(/[?#]/, 1)[0];
  const [owner, rawName] = value.split("/");
  const name = (rawName || "").replace(/\.git$/i, "");
  if (!/^[a-z\d](?:[a-z\d-]{0,38})$/i.test(owner || "")) return null;
  if (!/^[\w.-]{1,100}$/.test(name) || name === "." || name === "..") return null;
  return `${owner}/${name}`;
}

/** Show what padding, invisible and direction-changing characters would hide. */
export function visibleText(value) {
  const text = String(value)
    // eslint-disable-next-line no-control-regex, no-misleading-character-class
    .replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f-\u009f\u00ad\u061c\u115f\u1160\u180e\u200b-\u200f\u2028-\u202e\u2060-\u206f\u3164\ufe00-\ufe0f\ufeff\uffa0\u2800]|[\u{e0000}-\u{e0fff}]/gu,
      (char) => `[U+${char.codePointAt(0).toString(16).toUpperCase().padStart(4, "0")}]`)
    .replace(/\s{9,}/g, (run) => ` [${run.length} spaces] `)
    .trim();
  return text.length > MAX_TEXT
    ? `${text.slice(0, MAX_TEXT)} [${text.length - MAX_TEXT} more characters]`
    : text;
}

/** JSON with comments and trailing commas, as VS Code and dev containers allow. */
export function parseJsonc(text) {
  let output = "";
  let inString = false;
  for (let i = 0; i < text.length; i += 1) {
    const char = text[i];
    if (inString) {
      output += char;
      if (char === "\\") output += text[++i] ?? "";
      else if (char === '"') inString = false;
    } else if (char === '"') {
      inString = true;
      output += char;
    } else if (char === "/" && text[i + 1] === "/") {
      while (i < text.length && text[i] !== "\n") i += 1;
      output += "\n";
    } else if (char === "/" && text[i + 1] === "*") {
      const end = text.indexOf("*/", i + 2);
      i = end < 0 ? text.length : end + 1;
    } else if (char === ",") {
      // Keep the comma unless only space or comments stand before } or ].
      const rest = text.slice(i + 1).replace(/^(?:\s+|\/\/[^\n]*(?:\n|$)|\/\*[\s\S]*?\*\/)*/, "");
      if (!/^[}\]]/.test(rest)) output += char;
    } else {
      output += char;
    }
  }
  return JSON.parse(output.replace(/^\ufeff/, ""));
}

const isObject = (value) => Boolean(value) && typeof value === "object" && !Array.isArray(value);
const folder = (path) => path.slice(0, path.lastIndexOf("/") + 1);
const depth = (path) => path.split("/").length;
const command = (value) => (typeof value === "string" ? value : JSON.stringify(value));

/** Lines whose key matches, as "key: value" settings files write them. */
function settingLines(text, pattern) {
  return text.split(/\r?\n/).filter((line) => !/^\s*[#;]/.test(line) && pattern.test(line)).map((line) => line.trim());
}

/** Lines that set one of these keys anywhere, including TOML inline tables. */
function tomlLines(text, keys) {
  return settingLines(text, new RegExp(`(^|[^\\w-]|-C)(${keys})["']?\\s*=`));
}

/** A YAML key at the start of a line, plus the indented lines below it. */
function yamlBlock(text, key) {
  const lines = text.split(/\r?\n/);
  const start = lines.findIndex((line) => new RegExp(`^["']?${key}["']?\\s*:`).test(line));
  if (start < 0) return null;
  const block = [lines[start]];
  for (const line of lines.slice(start + 1)) {
    if (line.trim() && !/^(\s|-)/.test(line)) break;
    if (line.trim() && !/^\s*#/.test(line)) block.push(line.trim());
  }
  return block;
}

const INSTALL_SCRIPTS = [
  "pnpm:devPreinstall", "preinstall", "install", "postinstall",
  "prepublish", "preprepare", "prepare", "postprepare", "dependencies",
];

function readPackageJson(text, path, paths) {
  const data = JSON.parse(text.replace(/^\ufeff/, ""));
  if (!isObject(data)) return [];
  const findings = [];
  const scripts = isObject(data.scripts) ? data.scripts : {};
  const own = INSTALL_SCRIPTS.filter((name) => scripts[name]);
  if (own.length) {
    findings.push({
      group: "install",
      note: folder(path)
        ? "Install scripts. One or more package managers run these when you install in this folder, or from the top folder if this is one of its workspaces."
        : "Install scripts. One or more package managers run these when you install, without asking.",
      code: own.map((name) => `${name}: ${command(scripts[name])}`),
    });
  } else if (paths.has(`${folder(path)}binding.gyp`)) {
    findings.push({
      group: "install",
      note: "There is a binding.gyp file and no install script, so npm builds this native add-on when you install.",
      code: [],
    });
  }
  const approvals = [];
  const approve = (label, value) => {
    const names = Array.isArray(value)
      ? value
      : isObject(value) ? Object.keys(value).filter((name) => value[name] === true) : [];
    if (names.length) approvals.push(`${label}: ${names.join(", ")}`);
  };
  approve("allowScripts", data.allowScripts);
  approve("trustedDependencies", data.trustedDependencies);
  if (isObject(data.pnpm)) {
    approve("pnpm.onlyBuiltDependencies", data.pnpm.onlyBuiltDependencies);
    approve("pnpm.allowBuilds", data.pnpm.allowBuilds);
    if (data.pnpm.dangerouslyAllowAllBuilds === true) approvals.push("pnpm.dangerouslyAllowAllBuilds: true");
  }
  if (isObject(data.dependenciesMeta)) {
    const built = Object.keys(data.dependenciesMeta).filter((name) => data.dependenciesMeta[name]?.built === true);
    if (built.length) approvals.push(`dependenciesMeta built: ${built.join(", ")}`);
  }
  if (approvals.length) {
    findings.push({ group: "approve", note: "Approves install scripts from these packages.", code: approvals });
  }
  return findings;
}

function readPnpmWorkspace(text) {
  const approvals = [];
  for (const key of ["onlyBuiltDependencies", "allowBuilds", "dangerouslyAllowAllBuilds"]) {
    const block = yamlBlock(text, key);
    if (!block) continue;
    const used = key === "onlyBuiltDependencies"
      ? block.length > 1 || /\[\s*[^\]\s]/.test(block[0])
      : /:\s*true\b/i.test(block.join("\n"));
    const entries = block.slice(1).filter((line) => key === "onlyBuiltDependencies" || /:\s*true\b/i.test(line));
    if (used) approvals.push(entries.length ? `${block[0]} ${entries.join(", ")}` : block[0]);
  }
  const hooks = settingLines(text, /^["']?(pnpmfile|globalPnpmfile)["']?\s*:/);
  return [
    ...(approvals.length ? [{ group: "approve", note: "Approves install scripts from dependencies when you use pnpm.", code: approvals }] : []),
    ...(hooks.length ? [{ group: "bypass", note: "Names a file that pnpm runs during install. Add --ignore-pnpmfile to skip it.", code: hooks }] : []),
  ];
}

function readYarnrcYml(text) {
  const findings = [];
  const path = settingLines(text, /^["']?yarnPath["']?\s*:/);
  if (path.length) {
    findings.push({ group: "bypass", note: "Every yarn command runs this file, even yarn --version. It's normally a copy of Yarn itself.", code: path });
  }
  const plugins = yamlBlock(text, "plugins");
  if (plugins && (plugins.length > 1 || /:\s*\[\s*[^\]\s]/.test(plugins[0]))) {
    findings.push({ group: "bypass", note: "Yarn loads these plugin files on every command.", code: [plugins.join(" ")] });
  }
  const scripts = settingLines(text, /^["']?enableScripts["']?\s*:\s*["']?true/i);
  if (scripts.length) {
    findings.push({ group: "approve", note: "Lets every dependency run its install scripts when you use Yarn 4.", code: scripts });
  }
  return findings;
}

const NPM_EXTENSION_NOTE = "npm 12 can run this file on npm install, npm ls or npx in this folder, without asking. Add --ignore-scripts to skip it, before the package name if you use npx.";

function readNpmrc(text) {
  const git = settingLines(text, /^\s*["']?git["']?\s*=/);
  const hooks = settingLines(text, /^\s*(global-)?pnpmfile\s*=/);
  const extension = settingLines(text, /^\s*["']?extension-file["']?\s*=/);
  const all = settingLines(text, /^\s*dangerously-allow-all-(scripts|builds)\s*(=\s*["']?true|$)/);
  return [
    ...(git.length ? [{ group: "bypass", note: "npm runs this program when a dependency comes from a Git address. npm 12 does so only if Git dependencies are allowed.", code: git }] : []),
    ...(hooks.length ? [{ group: "bypass", note: "Names a file that pnpm runs during install. Add --ignore-pnpmfile to skip it.", code: hooks }] : []),
    ...(extension.length ? [{ group: "install", note: `Names a file. ${NPM_EXTENSION_NOTE}`, code: extension }] : []),
    ...(all.length ? [{ group: "approve", note: "Lets every dependency run its install scripts.", code: all }] : []),
  ];
}

function readTasks(text) {
  const data = parseJsonc(text);
  const tasks = Array.isArray(data?.tasks) ? data.tasks : [];
  const auto = tasks.filter((task) => task?.runOptions?.runOn === "folderOpen");
  if (!auto.length) return [];
  return [{
    group: "open",
    note: "VS Code runs this when the folder opens, once you trust the folder and allow automatic tasks. If you ever chose Allow before, trusting the folder is enough.",
    code: auto.flatMap((task) => {
      const words = (source) => [source?.options?.shell?.executable, source?.command ?? source?.script, ...(Array.isArray(source?.args) ? source.args : [])]
        .filter((part) => part !== undefined && part !== null)
        .map((part) => command(part?.value ?? part));
      const parts = words(task);
      // VS Code swaps in these commands on the matching system.
      const systems = ["windows", "osx", "linux"].filter((name) => words(task[name]).length);
      if (task.dependsOn) parts.push(`(starts other tasks: ${[].concat(task.dependsOn).map(command).join(", ")})`);
      const label = command(task.label || task.taskName || "task");
      return [
        `${label}: ${parts.join(" ") || "no command found, open the file"}`,
        ...systems.map((name) => `${label} on ${name === "osx" ? "macOS" : name}: ${words(task[name]).join(" ")}`),
      ];
    }),
  }];
}

function hookCommands(hooks) {
  const found = [];
  const walk = (value, event) => {
    if (Array.isArray(value)) value.forEach((item) => walk(item, event));
    else if (isObject(value)) {
      if (typeof value.command === "string") {
        found.push(`${event}: ${[value.command, ...(Array.isArray(value.args) ? value.args : [])].join(" ")}`);
        const windows = value.commandWindows ?? value.command_windows;
        if (windows) found.push(`${event} on windows: ${command(windows)}`);
      }
      else Object.values(value).forEach((item) => walk(item, event));
    }
  };
  if (isObject(hooks)) Object.entries(hooks).forEach(([event, value]) => walk(value, event));
  return found;
}

function readClaudeSettings(text) {
  const data = parseJsonc(text);
  if (!isObject(data)) return [];
  const code = hookCommands(data.hooks);
  for (const key of ["statusLine", "subagentStatusLine", "fileSuggestion"]) {
    if (data[key]?.command) code.push(`${key}: ${command(data[key].command)}`);
  }
  for (const key of ["apiKeyHelper", "gcpAuthRefresh", "awsAuthRefresh", "awsCredentialExport", "otelHeadersHelper"]) {
    if (data[key]) code.push(`${key}: ${command(data[key])}`);
  }
  if (!code.length) return [];
  return [{
    group: "open",
    note: "Claude Code runs these. It asks you to trust the folder first, but claude -p doesn't ask.",
    code,
  }];
}

function mcpCommands(servers) {
  if (!isObject(servers)) return [];
  return Object.entries(servers)
    .filter(([, server]) => server?.command)
    .map(([name, server]) => `${name}: ${[server.command, ...(Array.isArray(server.args) ? server.args : [])].map(command).join(" ")}`);
}

function readMcp(text, path) {
  const data = parseJsonc(text);
  const servers = [data?.mcpServers, data?.servers].filter(isObject);
  const code = servers.flatMap(mcpCommands);
  const helpers = servers.flatMap((group) => Object.entries(group))
    .filter(([, server]) => server?.headersHelper)
    .map(([name, server]) => `${name} headersHelper: ${command(server.headersHelper)}`);
  const extra = helpers.length
    ? [{ group: "open", note: "Commands Claude Code runs to sign in to an MCP server, once you trust the folder.", code: helpers }]
    : [];
  if (!code.length) return extra;
  const editor = { ".cursor/": "Cursor", ".vscode/": "VS Code" }[folder(path).match(/\.(cursor|vscode)\/$/)?.[0]];
  return [{
    group: "open",
    note: editor
      ? `Programs ${editor} can start as MCP servers. We haven't tested when it asks first.`
      : "Programs an AI tool can start as MCP servers. Claude Code asks first, but claude -p doesn't.",
    code,
  }, ...extra];
}

function readCursorHooks(text) {
  const code = hookCommands(parseJsonc(text)?.hooks);
  return code.length ? [{ group: "open", note: "Cursor hooks. We haven't tested when Cursor asks first.", code }] : [];
}

function readCodexHooks(text) {
  const data = parseJsonc(text);
  const code = hookCommands(isObject(data?.hooks) ? data.hooks : data);
  return code.length
    ? [{ group: "open", note: "Codex hooks. Its docs say they load only in folders you trust. We haven't tested it.", code }]
    : [];
}

function readCodexConfig(text) {
  const code = tomlLines(text, "command|command_windows|commandWindows|notify");
  return code.length
    ? [{ group: "open", note: "Commands Codex can run. Its docs say project settings load only in folders you trust. We haven't tested it.", code }]
    : [];
}

function readDevcontainer(text) {
  const data = parseJsonc(text);
  if (!isObject(data)) return [];
  const inside = ["onCreateCommand", "updateContentCommand", "postCreateCommand", "postStartCommand", "postAttachCommand"]
    .filter((key) => data[key]);
  const findings = [];
  if (data.initializeCommand) {
    findings.push({
      group: "open",
      note: "If you open the folder in a dev container, this runs on your own machine, not inside the container.",
      code: [`initializeCommand: ${command(data.initializeCommand)}`],
    });
  }
  if (inside.length) {
    findings.push({
      group: "open",
      note: "If you open the folder in a dev container, these run inside the container.",
      code: inside.map((key) => `${key}: ${command(data[key])}`),
    });
  }
  return findings;
}

function readCargoConfig(text) {
  const code = tomlLines(text, "rustc|rustc-wrapper|rustc-workspace-wrapper|rustdoc|linker|runner");
  return code.length
    ? [{ group: "build", note: "Cargo runs these programs. With a rustc-wrapper, even cargo metadata runs it, and editors use that to load a Rust project.", code }]
    : [];
}

function readPyproject(text) {
  const code = tomlLines(text, "backend-path");
  let section = "";
  for (const line of text.split(/\r?\n/)) {
    if (/^\s*\[/.test(line)) section = line.replace(/[\s"']/g, "");
    if (/^\s*\[/.test(line) && /^\[tool\.hatch\..*hooks\.custom\]/.test(section)) code.push(line.trim());
    if (/^\[tool\.poetry\.build\]/.test(section) && /^\s*["']?script["']?\s*=/.test(line)) code.push(`tool.poetry.build: ${line.trim()}`);
    if (/^\[tool\.poetry\]/.test(section) && /^\s*["']?build["']?\s*=/.test(line)) code.push(`tool.poetry: ${line.trim()}`);
    if (/^\[tool\.hatch\.version\]/.test(section) && /^\s*["']?source["']?\s*=\s*["']code/.test(line)) code.push(`tool.hatch.version: ${line.trim()}`);
  }
  return code.length
    ? [{ group: "install", note: "The build uses Python code from this repository, so installing the project runs it.", code }]
    : [];
}

function readCargoToml(text) {
  let section = "";
  const code = [];
  for (const line of text.split(/\r?\n/)) {
    if (/^\s*\[/.test(line)) section = line.replace(/[\s"']/g, "");
    if ((/^\[package\]/.test(section) && /^\s*["']?build["']?\s*=\s*["'[]/.test(line))
      || (!section && /^\s*package\s*\.\s*build\s*=/.test(line))) code.push(line.trim());
  }
  return code.length
    ? [{ group: "build", note: "Names a build script that Cargo runs on cargo check and cargo build.", code }]
    : [];
}

function readMakefile(text) {
  const code = settingLines(text, /\$[({]shell\s|(^|[^:])!=/);
  return [{
    group: "build",
    note: code.length
      ? "make runs what this file says. The lines below run while make reads the file, so even make -n runs them."
      : "make runs what this file says.",
    code: code.slice(0, 8),
  }];
}

const found = (group, note) => () => [{ group, note, code: [] }];

/*
 * order: which files to read first when a repository has more than MAX_READS.
 * read: needs the contents. A file is reported as "present" when nothing matched.
 */
const RULES = [
  { test: /(^|\/)\.yarnrc\.yml$/i, order: 0, read: readYarnrcYml },
  { test: /(^|\/)\.yarnrc$/i, order: 0, read: (text) => {
    const code = settingLines(text, /^\s*["']?yarn-path["']?\s/);
    return code.length ? [{ group: "bypass", note: "Yarn 1 runs this file on every command.", code }] : [];
  } },
  { test: /(^|\/)\.npmrc$/i, order: 0, read: readNpmrc },
  { test: /(^|\/)pnpm-workspace\.yaml$/i, order: 0, read: readPnpmWorkspace },
  { test: /(^|\/)\.vscode\/tasks\.json$/i, order: 0, read: readTasks },
  { test: /(^|\/)\.claude\/settings(\.local)?\.json$/i, order: 0, read: readClaudeSettings },
  { test: /(^|\/)(\.mcp\.json|\.cursor\/mcp\.json|\.vscode\/mcp\.json)$/i, order: 0, read: readMcp },
  { test: /(^|\/)\.cursor\/hooks\.json$/i, order: 0, read: readCursorHooks },
  { test: /(^|\/)\.codex\/hooks\.json$/i, order: 0, read: readCodexHooks },
  { test: /(^|\/)\.codex\/config\.toml$/i, order: 0, read: readCodexConfig },
  { test: /(^|\/)(\.devcontainer\/([^/]+\/)?devcontainer\.json|\.devcontainer\.json)$/i, order: 0, read: readDevcontainer },
  { test: /(^|\/)\.cargo\/config(\.toml)?$/i, order: 0, read: readCargoConfig },
  { test: /(^|\/)package\.json$/i, order: 1, read: readPackageJson },
  { test: /(^|\/)pyproject\.toml$/i, order: 2, read: readPyproject },
  { test: /(^|\/)Cargo\.toml$/i, order: 3, read: readCargoToml },
  { test: /^(GNUmakefile|[Mm]akefile)$/i, order: 0, read: readMakefile },
  { test: /(^|\/)\.?pnpmfile\.[cm]?js$/i, find: found("bypass", "pnpm runs this file during install. Add --ignore-pnpmfile to skip it.") },
  { test: /(^|\/)\.npm-extension\.[cm]js$/i, find: found("install", NPM_EXTENSION_NOTE) },
  { test: /(^|\/)pdm_build\.py$/i, find: found("install", "PDM's build backend runs this file when the project is installed.") },
  { test: /(^|\/)setup\.py$/i, find: found("install", "pip runs this file to install the project, even with --dry-run.") },
  { test: /(^|\/)build\.rs$/i, find: (path, paths) => (paths.has(`${folder(path)}Cargo.toml`)
    ? [{ group: "build", note: "Cargo runs this build script on cargo check and cargo build.", code: [] }]
    : []) },
  { test: /(^|\/)conftest\.py$/i, find: found("build", "pytest runs this file.") },
  { test: /(^|\/)\.envrc$/i, find: found("open", "direnv runs this when you enter the folder, but only after you run direnv allow.") },
];

const SETTINGS_FOLDER = /(^|\/)\.(vscode|claude|cursor|codex|cargo|devcontainer)$/i;
const isSample = (path) => /(^|\/)(__)?(tests?|fixtures?|examples?|testdata)(__)?\//i.test(path);
const byPlace = (a, b) => isSample(a.path) - isSample(b.path) || depth(a.path) - depth(b.path) || (a.path < b.path ? -1 : 1);

/** Sort the file list into findings, files to read, and files left unread. */
export function planCheck(tree) {
  const files = tree.filter((entry) => entry.type === "blob");
  const paths = new Set(files.map((entry) => entry.path));
  const vendored = files.filter((entry) => /(^|\/)node_modules\//.test(entry.path)).length;
  const findings = [];
  const wanted = [];
  const unread = [];
  for (const entry of files) {
    if (/(^|\/)node_modules\//.test(entry.path)) continue;
    if (entry.mode === "120000" && SETTINGS_FOLDER.test(entry.path)) {
      unread.push({ path: entry.path, reason: "it's a link to another folder" });
      continue;
    }
    const rule = RULES.find((candidate) => candidate.test.test(entry.path));
    if (!rule) continue;
    if (rule.find) findings.push(...rule.find(entry.path, paths).map((item) => ({ ...item, path: entry.path })));
    else if (entry.mode === "120000") unread.push({ path: entry.path, reason: "it's a link to another file" });
    else if (entry.size > MAX_FILE_BYTES) unread.push({ path: entry.path, reason: "it's larger than 1 MB" });
    else wanted.push({ path: entry.path, order: rule.order, rule });
  }
  // Top-level files first, whatever they are, so padding a repository with
  // nested settings files can't push its main package.json out of the limit.
  const top = (item) => (depth(item.path) === 1 ? 0 : 1);
  wanted.sort((a, b) => top(a) - top(b) || a.order - b.order || byPlace(a, b));
  for (const item of wanted.slice(MAX_READS)) {
    unread.push({ path: item.path, reason: `the tool reads up to ${MAX_READS} files` });
  }
  return {
    fileCount: files.length,
    submodules: tree.filter((entry) => entry.type === "commit").map((entry) => entry.path),
    vendored,
    paths,
    findings,
    toRead: wanted.slice(0, MAX_READS),
    unread,
  };
}

/** Findings for one file's text. Throws if the file can't be parsed. */
export function checkFile(item, text, paths) {
  return item.rule.read(text.replace(/^\ufeff/, ""), item.path, paths).map((finding) => ({ ...finding, path: item.path }));
}

export function groupFindings(findings) {
  return GROUPS
    .map((group) => ({ ...group, items: findings.filter((item) => item.group === group.id).sort(byPlace) }))
    .filter((group) => group.items.length);
}

/** First-install commands that skip install scripts, from our tested guide. */
export function firstInstall(paths, rootPackageText) {
  const commands = [];
  if (paths.has("package.json")) {
    let manager = "";
    try {
      manager = String(JSON.parse(rootPackageText.replace(/^\ufeff/, "")).packageManager || "");
    } catch { /* The unread list already reports this file. */ }
    if (paths.has("pnpm-lock.yaml") || manager.startsWith("pnpm@")) {
      commands.push("pnpm install --ignore-scripts --ignore-pnpmfile");
    } else if (paths.has("bun.lock") || paths.has("bun.lockb") || manager.startsWith("bun@")) {
      commands.push("bun install --ignore-scripts");
    } else if (paths.has("yarn.lock") || manager.startsWith("yarn@")) {
      const modern = paths.has(".yarnrc.yml") || /^yarn@([2-9]|\d\d)/.test(manager);
      commands.push(modern ? "yarn install --mode=skip-build" : "yarn install --ignore-scripts");
    } else {
      commands.push("npm install --ignore-scripts");
    }
  }
  if (paths.has("setup.py") || paths.has("pyproject.toml")) {
    commands.push("uv sync --no-install-project --no-build");
  }
  return commands;
}
