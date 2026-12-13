"use strict";

function initPriorWork() {
  const filters = document.getElementById("prior-filters");
  const search = document.getElementById("prior-search");
  const topic = document.getElementById("prior-group");
  const level = document.getElementById("prior-tier");
  const count = document.getElementById("prior-count");
  const results = document.getElementById("prior-results");
  const clear = document.getElementById("prior-clear");
  const retry = document.getElementById("prior-retry");
  const share = document.getElementById("prior-share");
  const copied = document.getElementById("prior-copied");
  const manual = document.getElementById("prior-manual");
  const linkField = document.getElementById("prior-link");
  const pages = document.getElementById("prior-pages");
  const previous = document.getElementById("prior-prev");
  const next = document.getElementById("prior-next");
  const pageNumber = document.getElementById("prior-page");
  const pageSize = 6;
  const tiers = {
    direct: {zh: "直接先例", en: "Direct precedent"},
    partial: {zh: "部分重合", en: "Partial overlap"},
    background: {zh: "理论与方法背景", en: "Theory and methods"}
  };
  const reviews = {
    passage: {zh: "已核段落", en: "Passage checked"},
    abstract: {zh: "摘要筛查", en: "Abstract screened"},
    reference: {zh: "规范和讲义", en: "Reference or lecture notes"},
    secondary: {zh: "二手来源", en: "Secondary source"},
    lead: {zh: "待核线索", en: "Lead to verify"}
  };
  let language;
  let entries = [];
  let page = 0;
  let state = "loading";

  function normalize(text) {
    return text.normalize("NFKC").toLowerCase().trim().replace(/\s+/g, " ");
  }

  function searchTerms(value) {
    const query = normalize(value).replace(/[“”]/g, '"');
    const tokens = query.match(/"[^"]+"|\S+/g) || [];
    return tokens.map(token => token.replace(/^"|"$/g, "")).filter(Boolean);
  }

  function indexEntry(source) {
    const required = ["id", "title", "group", "group_zh", "group_en", "zh", "en"];
    if (!required.every(key => typeof source[key] === "string" && source[key].trim()) ||
        !Array.isArray(source.tags) || !Object.hasOwn(tiers, source.tier) ||
        !Object.hasOwn(reviews, source.review)) {
      throw new Error("Invalid prior work entry");
    }
    const terms = [source.id, source.title, source.year, source.group, source.group_zh,
      source.group_en, source.zh, source.en, source.gap_zh, source.gap_en, ...source.tags,
      source.tier, ...Object.values(tiers[source.tier]), source.review, ...Object.values(reviews[source.review])];
    return {...source, keywords: terms.map(term => normalize(String(term ?? ""))).join("\n")};
  }

  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function entryRow(entry) {
    const row = element("article", "", "prior-entry");
    const heading = element("div");
    const title = element("h3");
    if (/^https?:\/\//i.test(entry.url)) {
      const link = element("a", entry.title);
      link.href = entry.url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      title.append(link);
    } else {
      title.textContent = entry.title;
    }
    const levelLabel = [tiers[entry.tier][language], entry["group_" + language]].join(" · ");
    const metadata = [entry.id, entry.year, reviews[entry.review][language], entry.locator, ...entry.tags];
    heading.append(element("p", levelLabel, "prior-label"), title,
      element("p", [...new Set(metadata.filter(Boolean))].join(" · "), "prior-meta"));
    const notes = element("div", "", "prior-notes");
    const summary = element("p");
    summary.append(element("strong", language === "en" ? "Prior work" : "已有研究"), entry[language]);
    notes.append(summary);
    const gap = entry["gap_" + language];
    if (gap) {
      const distinction = element("p");
      distinction.append(element("strong", language === "en" ? "Open test" : "待检验项"), gap);
      notes.append(distinction);
    }
    row.append(heading, notes);
    return row;
  }

  function render() {
    const english = language === "en";
    filters.disabled = state !== "ready" || !entries.length;
    share.disabled = filters.disabled;
    share.hidden = state === "error";
    copied.textContent = "";
    manual.hidden = true;
    retry.hidden = state !== "error";
    clear.hidden = state === "error";
    if (state === "loading") {
      count.textContent = english ? "Loading the index…" : "正在载入索引…";
      return;
    }
    if (state === "error") {
      count.textContent = english ? "The index could not load. Try again or open the full catalogue."
        : "索引加载失败，请重试或打开完整目录。";
      return;
    }
    const keywords = searchTerms(search.value);
    const matches = entries.filter(entry =>
      (!topic.value || topic.value === entry.group) &&
      (!level.value || level.value === entry.tier) &&
      keywords.every(word => entry.keywords.includes(word))
    );
    clear.disabled = !(search.value || topic.value || level.value);
    count.textContent = english
      ? `${matches.length} of ${entries.length} entries`
      : `命中 ${matches.length} 条，共 ${entries.length} 条`;
    if (!matches.length && entries.length) {
      count.textContent += english ? " · Try a different query or clear filters." : "。请换个关键词或清除筛选。";
    }
    const totalPages = Math.ceil(matches.length / pageSize);
    page = Math.min(page, Math.max(0, totalPages - 1));
    const start = page * pageSize;
    results.replaceChildren(...matches.slice(start, start + pageSize).map(entryRow));
    pages.hidden = totalPages <= 1;
    previous.disabled = page === 0;
    next.disabled = page + 1 >= totalPages;
    pageNumber.textContent = `${page + 1} / ${totalPages}`;
  }

  function setOptions(select, allLabel, choices) {
    const selected = select.value;
    select.replaceChildren(new Option(allLabel, ""));
    for (const [key, label] of choices) {
      select.add(new Option(label, key));
    }
    select.value = selected;
  }

  function localize() {
    language = document.documentElement.lang === "en" ? "en" : "zh";
    const english = language === "en";
    search.placeholder = english ? "Title, tag or “exact phrase”" : "题名、编号、标签或“完整词组”";
    const topics = new Map(entries.map(entry => [entry.group, entry["group_" + language]]));
    setOptions(topic, english ? "All topics" : "全部主题", topics);
    setOptions(level, english ? "All levels" : "全部重合程度",
      Object.entries(tiers).map(([key, label]) => [key, label[language]]));
  }

  function restoreSearch() {
    const params = new URLSearchParams(location.search);
    search.value = params.get("q") || "";
    const group = (params.get("group") || params.get("topic") || "").toUpperCase();
    const tier = (params.get("tier") || "").toLowerCase();
    if (entries.some(entry => entry.group === group)) topic.value = group;
    if (Object.hasOwn(tiers, tier)) level.value = tier;
    const requested = Number(params.get("page"));
    page = Number.isSafeInteger(requested) && requested > 0 ? requested - 1 : 0;
    if (!location.hash && (search.value || topic.value || level.value || page)) {
      document.getElementById("prior-work").scrollIntoView();
    }
  }

  function searchUrl() {
    const url = new URL("https://shokou1-llm-papers-twinkle.static.hf.space/");
    if (search.value) url.searchParams.set("q", search.value);
    if (topic.value) url.searchParams.set("group", topic.value);
    if (level.value) url.searchParams.set("tier", level.value);
    if (page) url.searchParams.set("page", page + 1);
    url.searchParams.set("lang", language);
    url.hash = "prior-work";
    return url.href;
  }

  async function copySearch() {
    const url = searchUrl();
    copied.textContent = "";
    manual.hidden = true;
    try {
      await navigator.clipboard.writeText(url);
      if (url === searchUrl()) {
        copied.textContent = language === "en" ? "Search link copied." : "检索链接已复制。";
      }
    } catch {
      if (url !== searchUrl()) return;
      linkField.value = url;
      manual.hidden = false;
      linkField.focus();
      linkField.select();
    }
  }

  function restart() {
    page = 0;
    render();
  }

  function movePage(direction) {
    page += direction;
    render();
    count.focus({preventScroll: true});
    count.scrollIntoView({block: "start"});
  }

  async function load() {
    state = "loading";
    render();
    try {
      const response = await fetch("index/overlap.json", {signal: AbortSignal.timeout(15000)});
      if (!response.ok) throw new Error("Index unavailable");
      const data = await response.json();
      const indexed = data.map(indexEntry);
      if (new Set(indexed.map(entry => entry.id)).size !== indexed.length) {
        throw new Error("Duplicate prior work ID");
      }
      entries = indexed;
      state = "ready";
    } catch {
      state = "error";
    }
    localize();
    if (state === "ready") restoreSearch();
    render();
  }

  document.getElementById("language").addEventListener("click", () => {
    localize();
    render();
  });
  search.addEventListener("input", restart);
  topic.addEventListener("change", restart);
  level.addEventListener("change", restart);
  clear.addEventListener("click", () => {
    search.value = topic.value = level.value = "";
    restart();
    search.focus();
  });
  previous.addEventListener("click", () => movePage(-1));
  next.addEventListener("click", () => movePage(1));
  retry.addEventListener("click", load);
  share.addEventListener("click", copySearch);
  linkField.addEventListener("click", () => linkField.select());
  localize();
  load();
}

initPriorWork();
