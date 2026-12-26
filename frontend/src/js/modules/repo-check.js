/*
 * Repository check tool. Runs in the visitor's browser: it asks GitHub for the
 * file list and a few files, and sends nothing about the repository to us.
 * Repository contents are untrusted, so results are built with textContent only.
 */
import {
  MAX_READS, checkFile, firstInstall, groupFindings, parseRepository, planCheck, visibleText,
} from "./repo-check-rules.js";

const API = "https://api.github.com/repos/";
const RAW = "https://raw.githubusercontent.com/";
const SHOWN = 8;
const root = document.querySelector("[data-repo-check]");
const form = root.querySelector("form");
const input = form.querySelector("input");
const button = form.querySelector("button");
const status = root.querySelector("[data-repo-check-status]");
const output = root.querySelector("[data-repo-check-output]");
let current = null;

class CheckError extends Error {
  constructor(state, message) {
    super(message);
    this.state = state;
  }
}

function el(tag, className, children = []) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  for (const child of [].concat(children)) node.append(child);
  return node;
}

const encodePath = (path) => path.split("/").map(encodeURIComponent).join("/");
const plural = (count, word) => `${count.toLocaleString("en-US")} ${word}${count === 1 ? "" : "s"}`;

async function api(path, signal, accept) {
  let response;
  try {
    response = await fetch(API + path, { signal, headers: { Accept: accept } });
  } catch (error) {
    if (error.name === "AbortError") throw error;
    throw new CheckError("network", "Your browser couldn't reach api.github.com. Check your connection, or whether an extension blocks it.");
  }
  if (response.ok) return response;
  if (response.status === 404) {
    throw new CheckError("not_found", "GitHub has no public repository with that name. Check the spelling. Private repositories can't be checked here.");
  }
  if (response.status === 409) throw new CheckError("empty", "That repository is empty.");
  if (response.status === 403 || response.status === 429) {
    const reset = Number(response.headers.get("X-RateLimit-Reset")) * 1000;
    const when = response.headers.get("X-RateLimit-Remaining") === "0" && reset
      ? ` You can try again at ${new Date(reset).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}.`
      : " Try again later.";
    throw new CheckError("rate_limited", `GitHub limits how many checks can come from your network in an hour, and that limit is used up.${when}`);
  }
  throw new CheckError("error", `GitHub answered with an error (${response.status}). Try again in a minute.`);
}

async function readFiles(repository, sha, items, signal) {
  const texts = new Map();
  const queue = [...items];
  const worker = async () => {
    while (queue.length) {
      const item = queue.shift();
      try {
        const response = await fetch(`${RAW}${repository}/${sha}/${encodePath(item.path)}`, { signal });
        if (response.ok) texts.set(item.path, await response.text());
      } catch (error) {
        if (error.name === "AbortError") throw error;
      }
    }
  };
  await Promise.all(Array.from({ length: 10 }, worker));
  return texts;
}

async function check(repository, signal) {
  const commit = await api(`${repository}/commits/HEAD`, signal, "application/vnd.github.sha");
  const sha = (await commit.text()).trim();
  if (!/^[0-9a-f]{40,64}$/.test(sha)) throw new CheckError("error", "GitHub sent an answer this tool didn't expect. Try again in a minute.");
  const listing = await (await api(`${repository}/git/trees/${sha}?recursive=1`, signal, "application/vnd.github+json")).json();
  const plan = planCheck(listing.tree || []);
  const texts = await readFiles(repository, sha, plan.toRead, signal);
  const findings = [...plan.findings];
  const unread = [...plan.unread];
  const present = [];
  for (const item of plan.toRead) {
    if (!texts.has(item.path)) {
      unread.push({ path: item.path, reason: "it didn't load" });
      continue;
    }
    try {
      const items = checkFile(item, texts.get(item.path), plan.paths);
      findings.push(...items);
      if (!items.length) present.push(item.path);
    } catch {
      unread.push({ path: item.path, reason: "its contents don't follow the expected format" });
    }
  }
  return {
    repository,
    sha,
    renamed: commit.redirected,
    truncated: Boolean(listing.truncated),
    fileCount: plan.fileCount,
    readCount: texts.size,
    submodules: plan.submodules,
    vendored: plan.vendored,
    findings,
    unread,
    present,
    commands: firstInstall(plan.paths, texts.get("package.json") || ""),
  };
}

function fileLink(result, path) {
  const link = el("a", "ba-link break-all font-mono text-sm", visibleText(path));
  link.href = `https://github.com/${result.repository}/blob/${result.sha}/${encodePath(path)}`;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  return link;
}

function codeBlock(lines) {
  const code = el("code", "", lines.map(visibleText).join("\n"));
  return el("pre", "mt-2 whitespace-pre-wrap break-words rounded-xl p-3 text-sm leading-6 bg-[var(--ba-surface-2)]", code);
}

/** The first few rows, then the rest behind a disclosure. */
function longList(rows, className) {
  const nodes = [el("ul", className, rows.slice(0, SHOWN))];
  if (rows.length > SHOWN) {
    const more = el("details", "mt-3", [
      el("summary", "ba-link min-h-11 cursor-pointer py-2 text-sm", `Show ${rows.length - SHOWN} more`),
      el("ul", className, rows.slice(SHOWN)),
    ]);
    nodes.push(more);
  }
  return nodes;
}

function card(title, children) {
  return el("section", "ba-card ba-card-pad mt-4", [el("h3", "ba-h3", title), ...children]);
}

const paragraph = (text) => el("p", "mt-2 text-sm leading-6 ba-text-2", text);

function shareButton(result) {
  const share = el("button", "ba-btn ba-btn-secondary ba-btn-sm", "Copy link to this check");
  share.type = "button";
  share.addEventListener("click", async () => {
    const url = `${window.location.origin}${window.location.pathname}#repo=${result.repository}`;
    try {
      await navigator.clipboard.writeText(url);
      share.textContent = "Link copied";
    } catch {
      share.replaceWith(el("code", "break-all text-sm", url));
    }
  });
  return share;
}

const isIncomplete = (result) => result.truncated || result.unread.length > 0;

function render(result) {
  const files = new Set(result.findings.map((item) => item.path)).size;
  const heading = el("h2", "ba-h2 break-words outline-none", files
    ? `${plural(files, "file")} in ${result.repository} can run code or let other code run`
    : isIncomplete(result) ? `Check incomplete: nothing on our list so far in ${result.repository}`
      : `Nothing on our list turned up in ${result.repository}`);
  heading.tabIndex = -1;
  const commit = el("a", "ba-link font-mono", result.sha.slice(0, 7));
  commit.href = `https://github.com/${result.repository}/tree/${result.sha}`;
  commit.target = "_blank";
  commit.rel = "noopener noreferrer";
  const nodes = [
    el("div", "flex flex-wrap items-start justify-between gap-3", [heading, shareButton(result)]),
    el("p", "mt-2 text-sm leading-6 ba-text-2", [
      `Checked ${plural(result.fileCount, "file name")} and read ${plural(result.readCount, "file")} at commit `,
      commit, " on the default branch.",
    ]),
    paragraph(files
      ? "Most projects have some of these, so a file here isn't a warning. Read what it does before you install, open or build."
      : "That doesn't mean the repository is safe. The program itself, its dependencies and anything the README tells you to run are not covered."),
  ];
  if (result.unread.length) nodes.push(paragraph(`${plural(result.unread.length, "file")} couldn't be checked. They are listed under “Not checked”.`));
  if (result.renamed) nodes.push(paragraph("GitHub redirected this name, so the project has moved or been renamed. Check that the new owner is who you expect."));
  if (result.truncated) nodes.push(paragraph("This repository is so large that GitHub sent only part of the file list. Files may be missing below."));

  for (const group of groupFindings(result.findings)) {
    const rows = group.items.map((item) => el("li", "border-t border-[var(--ba-line)] py-4 first:border-t-0 first:pt-0 last:pb-0", [
      fileLink(result, item.path),
      el("p", "mt-1 text-sm leading-6 ba-text-2", item.note),
      ...(item.code.length ? [codeBlock(item.code)] : []),
    ]));
    nodes.push(card(`${group.title} (${group.items.length})`, longList(rows, "mt-4")));
  }

  if (result.commands.length) {
    nodes.push(card("For the first install", [
      paragraph("In our tests these installed a project's dependencies without running its install scripts. They don't stop the files listed under “even with install scripts turned off”, except pnpm's own pnpmfile."),
      codeBlock(result.commands),
    ]));
  }
  const gaps = [
    ...result.unread.map((item) => el("li", "mt-2 text-sm leading-6 ba-text-2", [fileLink(result, item.path), `: ${item.reason}`])),
    ...result.submodules.map((path) => el("li", "mt-2 text-sm leading-6 ba-text-2", [el("span", "break-all font-mono", visibleText(path)), ": it's a submodule, which is another repository"])),
  ];
  if (result.vendored) {
    gaps.unshift(el("li", "mt-2 text-sm leading-6 ba-text-2", `node_modules: ${plural(result.vendored, "file")} committed with the project. It's unusual to commit this folder.`));
  }
  if (gaps.length) {
    nodes.push(card(`Not checked (${gaps.length})`, [
      paragraph("Open these yourself."),
      ...longList(gaps, "mt-2"),
    ]));
  }
  if (result.present.length) {
    nodes.push(card(`Read, nothing on our list found (${result.present.length})`,
      longList(result.present.map((path) => el("li", "mt-2", fileLink(result, path))), "mt-2")));
  }
  output.replaceChildren(...nodes);
  heading.focus({ preventScroll: true });
  output.scrollIntoView({ block: "start", behavior: "auto" });
}

function report(state) {
  // Only the outcome is recorded. The repository name never leaves this module.
  document.dispatchEvent(new CustomEvent("ba:repo-check", { detail: { state } }));
}

async function run(value) {
  current?.abort();
  const repository = parseRepository(value);
  output.replaceChildren();
  input.setAttribute("aria-invalid", String(!repository));
  if (!repository) {
    status.textContent = "Enter a GitHub URL or owner/repo, such as pallets/flask.";
    report("invalid");
    input.focus();
    return;
  }
  input.value = repository;
  const controller = new AbortController();
  current = controller;
  button.disabled = true;
  status.textContent = `Asking GitHub about ${repository} and reading up to ${MAX_READS} files…`;
  try {
    const result = await check(repository, controller.signal);
    if (current !== controller) return;
    render(result);
    status.textContent = "";
    report(result.findings.length ? "found" : isIncomplete(result) ? "incomplete" : "none");
  } catch (error) {
    if (current !== controller || error.name === "AbortError") return;
    const known = error instanceof CheckError;
    status.textContent = known ? error.message : "Something went wrong in the tool. Try again, or use the two commands in our guide.";
    report(known ? error.state : "error");
    input.focus();
  } finally {
    if (current === controller) button.disabled = false;
  }
}

function takeFragment() {
  const value = window.repoCheckFragment || window.location.hash;
  window.repoCheckFragment = "";
  const match = /^#repo=(.+)$/.exec(value);
  if (!match) return;
  if (window.location.hash) window.history.replaceState(null, "", window.location.pathname);
  try {
    run(decodeURIComponent(match[1]));
  } catch {
    run("");
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  run(input.value);
});
window.addEventListener("hashchange", takeFragment);
// Analytics listens on the document. Links to the checked repository stop here.
for (const type of ["click", "auxclick"]) {
  output.addEventListener(type, (event) => event.stopPropagation());
}
input.disabled = false;
button.disabled = false;
takeFragment();
