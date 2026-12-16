---
slug: awesome-mcp-servers
source: punkpeye/awesome-mcp-servers
updated: 2026-12-16
reviewed_by: Browse Awesome editors
title: About Awesome MCP Servers
---

[punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) is a list of Model Context Protocol (MCP) servers, the programs that give AI clients such as Claude, Cursor or Codex access to tools and data. GitHub user punkpeye maintains it and has made the large majority of its commits. The repository's homepage is the Glama MCP directory, and the README carries Glama advertising and community links. Clients and developer tooling are kept in separate sibling lists.

The core of the README is **Server Implementations**, split into 59 categories, from Aggregators and Browser Automation to Databases, Developer Tools, File Systems, Knowledge & Memory, Search & Data Extraction, Security and Version Control. Before the servers there are short sections on what MCP is, remote servers, tutorials and community links, and Frameworks and Tips and Tricks follow them. A legend of emoji marks each entry's language (🐍 Python, 📇 TypeScript, 🏎️ Go, 🦀 Rust), whether it runs locally (🏠) or calls a cloud service (☁️), its supported OS, and whether it is an official implementation (🎖️).

Picks from this list for common jobs:

- **Let an agent read and act on GitHub:** [github/github-mcp-server](https://github.com/github/github-mcp-server), under Version Control.
- **Drive a real browser:** [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp), under Browser Automation.
- **Feed current library docs to a coding agent:** [upstash/context7](https://github.com/upstash/context7), under Knowledge & Memory.
- **Start from reference implementations for files, Git, fetch or memory:** [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers), which several categories link into.

**Caveat:** the README links several thousand GitHub repositories, and the table below covers only part of them, so use the upstream README for the long tail. Inclusion isn't a security review. An MCP server runs with whatever access you give it, so read the code and permissions before you connect one to real accounts.
