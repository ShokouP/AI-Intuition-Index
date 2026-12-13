"use strict";
(() => {
  function visit() {
    const section = document.getElementById(location.hash.slice(1));
    if (section && section.matches("details.area-detail")) {
      section.open = true;
      section.scrollIntoView({block:"start"});
    }
  }
  document.querySelectorAll(".nav-areas a").forEach(a => a.addEventListener("click", () => {
    document.getElementById(a.hash.slice(1)).open = true;
    if (location.hash === a.hash) visit();
  }));
  window.addEventListener("hashchange", visit);
  visit();
})();
