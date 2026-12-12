"use strict";
const el = id => document.getElementById(id);
const p = el("p");
const wait = el("wait");
const lang = el("language");
const translatedLinks = Array.from(document.querySelectorAll("a[data-en-href]"), link => ({
  link,
  chinese: link.href,
  english: link.dataset.enHref
}));
function draw() {
  const h = Number(p.value);
  const acc = 50 + h / 2;
  const delta = acc - 75;
  const en = document.documentElement.lang === "en";
  el("pv").textContent = h + "%";
  el("acc").textContent = acc + "%";
  el("bar").style.width = acc + "%";
  p.style.setProperty("--fill", (h - 50) * 2 + "%");
  el("late").hidden = !wait.checked;
  const sentences = wait.checked
    ? (h === 100
        ? ["提示完全可靠，提前选与等到明天同样准确。", "With a perfect hint, early selection and waiting tie."]
        : ["明天再选可全对。今天提前选的理由，取决于明天还剩什么机会。", "Waiting wins. An early choice needs a real deadline to matter."])
    : (h === 50
        ? ["提示和抛硬币一样。按它选盒，与固定选盒打平。", "At chance reliability, following the hint ties a fixed choice."]
        : ["比固定多答对 " + delta + " 个百分点。任何能读同一提示的简单规则都可以照做。", "Gain over fixed: " + delta + " percentage points. A simple rule with the same hint can match it."]);
  el("insight").textContent = sentences[en ? 1 : 0];
}
p.addEventListener("input", draw);
wait.addEventListener("change", draw);
el("reset").addEventListener("click", () => {p.value = "75"; wait.checked = false; draw();});
function setLanguage(toEnglish) {
  document.documentElement.lang = toEnglish ? "en" : "zh-CN";
  lang.textContent = toEnglish ? "中文" : "English";
  lang.setAttribute("aria-label", toEnglish ? "切换到中文" : "Switch to English");
  for (const {link, chinese, english} of translatedLinks) {
    link.href = toEnglish ? english : chinese;
  }
  draw();
}
lang.addEventListener("click", () => setLanguage(document.documentElement.lang !== "en"));
setLanguage(new URLSearchParams(location.search).get("lang") === "en");
