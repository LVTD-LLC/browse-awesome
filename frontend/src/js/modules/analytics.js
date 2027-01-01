/* Shared bootstrap for normal navigation and HTMX. No form contents are captured. */
(() => {
  const config = document.currentScript.dataset;
  let ph = window.posthog;
  if (!ph || !config.posthogKey) return;
  const safeUrl = (value) => {
    try {
      const url = new URL(value, window.location.origin);
      // Account, checkout, and subscription URLs can carry bearer tokens in paths.
      if (/\/(accounts|admin|settings|sponsor|highlighted|newsletter)\b/.test(url.pathname)) {
        return `${url.origin}/[private]`;
      }
      return `${url.origin}${url.pathname}`;
    } catch { return ""; }
  };
  let lastUrl = null;
  // Only fixed, first-party task labels: never link text, search input, or a URL.
  const discoveryActions = new Map([
    ["awesome-selfhosted/awesome-selfhosted", "directory_self_hosted"],
    ["vinta/awesome-python", "directory_python"],
    ["agarrharr/awesome-cli-apps", "directory_cli"],
    ["bradAGI/awesome-cli-coding-agents", "directory_coding_agents"],
    ["public-apis/public-apis", "directory_apis"],
    ["directory_checklist", "directory_checklist"],
    ["directory_empty_repositories", "directory_empty_repositories"],
    ["directory_topic_list", "directory_topic_list"],
    ["directory_topic_repositories", "directory_topic_repositories"],
    ["selfhosted_bookmarks", "selfhosted_bookmarks"],
    ["selfhosted_checklist", "selfhosted_checklist"],
    ["selfhosted_offline_test", "selfhosted_offline_test"],
    ["chatgpt_browser", "chatgpt_browser"],
    ["chatgpt_telegram", "chatgpt_telegram"],
    ["chatgpt_ollama", "chatgpt_ollama"],
    ["chatgpt_checklist", "chatgpt_checklist"],
    ["python_cli_click", "python_cli_click"],
    ["python_cli_typer", "python_cli_typer"],
    ["python_cli_compare", "python_cli_compare"],
    ["django_authentication", "django_authentication"],
    ["django_dependency_guide", "django_dependency_guide"],
    ["coding_agents", "coding_agents"],
    ["coding_multiplexers", "coding_multiplexers"],
    ["coding_harnesses", "coding_harnesses"],
    ["coding_checklist", "coding_checklist"],
    ["coding_mcp_guide", "coding_mcp_guide"],
    ["repository_file_discovery", "repository_file_discovery"],
    ["stack_search_django", "stack_search_django"],
    ["stack_search_fastapi", "stack_search_fastapi"],
    ["stack_search_nextjs", "stack_search_nextjs"],
    ["repository_growth_guide", "repository_growth_guide"],
    ["filter_growth_guide", "filter_growth_guide"],
    ["empty_search_across_catalog", "empty_search_across_catalog"],
    ["empty_spelling", "empty_spelling"],
    ["empty_open_list", "empty_open_list"],
    ["empty_check_repository", "empty_check_repository"],
    ["empty_open_github", "empty_open_github"],
    ["empty_search_by_meaning", "empty_search_by_meaning"],
    ["empty_keep_search", "empty_keep_search"],
    ["empty_reset_filters", "empty_reset_filters"],
    ["empty_browse_lists", "empty_browse_lists"],
    ["empty_remove_license", "empty_remove_license"],
    ["empty_license_guide", "empty_license_guide"],
    ["filter_license_guide", "filter_license_guide"],
    ["repository_compare", "repository_compare"],
    ["catalog_repository_compare", "catalog_repository_compare"],
    ["comparison_missing_edit", "comparison_missing_edit"],
    ["comparison_missing_search", "comparison_missing_search"],
    ["comparison_license_evidence", "comparison_license_evidence"],
    ["comparison_dependency_evidence", "comparison_dependency_evidence"],
    ["comparison_write_path_trial", "comparison_write_path_trial"],
    ["list_best_guide", "list_best_guide"],
    ["repository_best_guide", "repository_best_guide"],
    ["landing_best_guide", "landing_best_guide"],
    ["landing_best_index", "landing_best_index"],
    ["landing_list", "landing_list"],
    ["landing_lists_index", "landing_lists_index"],
    ["landing_similar_tool", "landing_similar_tool"],
    ["nav_best_guides", "nav_best_guides"],
    ["similar_tool_result", "similar_tool_result"],
    ["similar_tool_compare", "similar_tool_compare"],
    ["similar_tool_search", "similar_tool_search"],
    ["repository_similar_tool", "repository_similar_tool"],
    ["hidden_gems_page", "hidden_gems_page"],
    ["hidden_gems_repository", "hidden_gems_repository"],
    ["hidden_gems_list", "hidden_gems_list"],
    ["hidden_gems_filter", "hidden_gems_filter"],
    ["directory_top_pick", "directory_top_pick"],
    ["facet_language", "facet_language"],
    ["facet_topic", "facet_topic"],
    ["landing_gem", "landing_gem"],
    ["landing_lens_active", "landing_lens_active"],
    ["landing_lens_curated", "landing_lens_curated"],
    ["landing_lens_gems", "landing_lens_gems"],
    ["landing_lens_new", "landing_lens_new"],
    ["landing_lens_popular", "landing_lens_popular"],
    ["landing_lens_trending", "landing_lens_trending"],
    ["landing_new_all", "landing_new_all"],
    ["landing_recent", "landing_recent"],
    ["landing_surprise_me", "landing_surprise_me"],
    ["landing_trending", "landing_trending"],
    ["landing_trending_all", "landing_trending_all"],
    ["lens_active", "lens_active"],
    ["lens_curated", "lens_curated"],
    ["lens_gems", "lens_gems"],
    ["lens_new", "lens_new"],
    ["lens_popular", "lens_popular"],
    ["lens_trending", "lens_trending"],
    ["new_repos_2026", "new_repos_2026"],
    ["package_usage_2027", "package_usage_2027"],
    ["python_cli_guide", "python_cli_guide"],
    ["repository_more_from_owner", "repository_more_from_owner"],
    ["repository_similar", "repository_similar"],
    ["repo_check_tool", "repo_check_tool"],
    ["safety_guide", "safety_guide"],
    ["surprise_me", "surprise_me"],
    ["tools_mcp_guide", "tools_mcp_guide"],
    ["tools_surprise_me", "tools_surprise_me"],
    ["updates_latest_issue", "updates_latest_issue"],
  ]);
  const catalogFilters = new Set([
    "mode", "list", "also_in", "language", "topic", "generated_tag", "framework", "stack",
    "package_manager", "license", "has_file", "min_stars", "updated_days", "unmaintained_days",
    "min_age_years", "min_velocity_percent", "min_star_growth_percent",
    "min_liability_percent", "archived", "ai_development", "sort_direction", "sort", "page",
  ]);
  const catalogSorts = new Set([
    "relevance", "stars", "forks", "recent", "created", "oldest", "commits", "velocity",
    "commits_growth_7d", "star_growth", "stars_growth_7d", "liability", "awesome",
    "least_awesome", "name", "repos", "indexed", "scanned",
  ]);
  const comparisonStates = new Set(["empty", "example", "prepared", "compared", "unobserved", "invalid"]);
  const similarStates = new Set(["empty", "example", "found", "unavailable", "unobserved", "invalid"]);
  const repoCheckStates = new Set(["found", "none", "incomplete", "invalid", "not_found", "empty", "rate_limited", "network", "error"]);
  ph.init(config.posthogKey, {
    api_host: window.location.hostname === "browseawesome.com" && config.posthogHost === "https://us.i.posthog.com" ? "https://e.browseawesome.com" : config.posthogHost,
    ui_host: "https://us.posthog.com",
    defaults: "2025-05-24",
    person_profiles: "identified_only",
    capture_pageview: false,
    capture_pageleave: true,
    capture_exceptions: false,
    capture_performance: { web_vitals: true },
    disable_session_recording: true,
    autocapture: { mask_all_text: true, mask_all_element_attributes: true },
    before_send: (event) => {
      if (!event) return null;
      const scrub = (properties) => {
        if (!properties || typeof properties !== "object") return;
        for (const key of Object.keys(properties || {})) {
          if (/email|password|authorization|token|cookie/i.test(key)) {
            delete properties[key];
          } else if (typeof properties[key] === "object") {
            scrub(properties[key]);
          } else if (/url|referrer/i.test(key) && typeof properties[key] === "string") {
            properties[key] = safeUrl(properties[key]);
          } else if (key === "$pathname") {
            properties[key] = new URL(safeUrl(properties[key])).pathname;
          }
        }
        delete properties.$search_keyword;
      };
      // The SDK's public project token routes ingestion; it is not a user secret.
      const projectToken = event.properties?.token === config.posthogKey;
      scrub(event.properties);
      if (projectToken) event.properties.token = config.posthogKey;
      return event;
    },
    loaded: (client) => {
      // The async SDK replaces the bootstrap queue with its live client instance.
      ph = client;
      if (config.posthogProfile) client.identify(config.posthogProfile);
      else if (client.get_property("$user_id")) client.reset();
      client.register({ app: "browseawesome" });
      if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", pageview, { once: true });
      } else {
        pageview();
      }
    },
  });
  function pageview() {
    const url = window.location.href;
    if (url === lastUrl) return;
    lastUrl = url;
    ph.capture("$pageview", { $current_url: safeUrl(url) });
    const path = window.location.pathname;
    const params = new URLSearchParams(window.location.search);
    if (path === "/repos/" || path === "/lists/") {
      const page = Number(params.get("page"));
      ph.capture("catalog_browsed", {
        catalog: path === "/repos/" ? "repositories" : "lists",
        has_query: Boolean(params.get("q")),
        filter_names: [...new Set(params.keys())].filter((key) => catalogFilters.has(key)).sort(),
        sort: catalogSorts.has(params.get("sort")) ? params.get("sort") : "default",
        page: Number.isSafeInteger(page) && page > 0 ? page : 1,
      });
    } else if (/^\/repos\/[^/]+\/[^/]+\/$/.test(path)) {
      ph.capture("repository_viewed", { repository: path.split("/").slice(2, 4).join("/") });
    } else if (path === "/tools/compare-github-repositories/") {
      // State comes from the rendered result, never from input or query values.
      const state = document.querySelector("[data-comparison-state]")?.dataset.comparisonState;
      if (comparisonStates.has(state)) ph.capture("repository_comparison_viewed", { state });
    } else if (path === "/tools/similar-github-repositories/") {
      // Rendered result state only; the looked-up repository is never sent.
      const state = document.querySelector("[data-similar-state]")?.dataset.similarState;
      if (similarStates.has(state)) ph.capture("similar_repositories_viewed", { state });
    }
  }
  document.addEventListener("ba:repo-check", (event) => {
    // The outcome only. The checked repository is never part of this event.
    const state = event.detail?.state;
    if (repoCheckStates.has(state)) ph.capture("repo_check_finished", { state });
  });
  document.addEventListener("htmx:pushedIntoHistory", pageview);
  document.addEventListener("htmx:replacedInHistory", pageview);
  document.addEventListener("htmx:historyRestore", pageview);
  document.addEventListener("htmx:configRequest", (event) => {
    if (ph.get_distinct_id()) event.detail.headers["X-POSTHOG-DISTINCT-ID"] = ph.get_distinct_id();
    if (ph.get_session_id()) event.detail.headers["X-POSTHOG-SESSION-ID"] = ph.get_session_id();
  });
  document.addEventListener("click", (event) => {
    const link = event.target.closest("a[href], button[data-discovery-action]");
    if (!link) return;
    const action = discoveryActions.get(link.dataset?.discoveryAction);
    // Tool buttons submit a form to our own pages; they have no link to read.
    const url = link.href ? new URL(link.href, window.location.origin) : null;
    if (action && (!url || url.origin === window.location.origin)) {
      ph.capture("discovery_action_clicked", { action });
    }
    if (!url) return;
    if (url.hostname === "github.com") {
      ph.capture("github_link_clicked", { destination: safeUrl(url.href) });
    } else if (url.origin !== window.location.origin && /^https?:$/.test(url.protocol)) {
      ph.capture("outbound_link_clicked", { destination_host: url.hostname });
    }
  });
})();
