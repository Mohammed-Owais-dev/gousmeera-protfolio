/* Project data. Add a new object here and the cards on Home + Projects update automatically.
   image: put a file in assets/images/projects/ and reference it, e.g. "assets/images/projects/wc-cover.jpg" */
window.PROJECTS = [
  {
    id: "working-capital",
    title: "Working Capital Management",
    meta: "MBA Project · Reliance Retail Ltd, Vijayawada",
    summary:
      "An in-depth study of cash flow and working capital practices at Reliance Retail Ltd, Vijayawada, looking at how the business funds day-to-day operations.",
    tags: ["Cash Flow Analysis", "Working Capital", "Financial Analysis"],
    image: "",
    art: "WC",
    soon: false
  },
  {
    id: "samples",
    title: "Accounting Work Samples",
    meta: "In progress",
    summary:
      "Anonymised Excel templates for GST / TDS tracking, bank reconciliation and trial balance. Being prepared for this page.",
    tags: ["Excel", "GST & TDS", "Reconciliation"],
    image: "",
    art: "Σ",
    soon: true
  }
];

/* Renderer: fills any <div data-projects="all|featured"> */
(function () {
  "use strict";
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function card(p, i) {
    var media = p.image
      ? '<img src="' + esc(p.image) + '" alt="' + esc(p.title) + '" loading="lazy">'
      : '<span class="project__art" aria-hidden="true">' + esc(p.art || "") + "</span>";
    var tags = p.tags.map(function (t) { return '<span class="tag">' + esc(t) + "</span>"; }).join("");
    return (
      '<article class="card project reveal' + (p.soon ? " project--soon" : "") + '" style="--d:' + i * 0.1 + 's">' +
      '<div class="project__media">' + media + "</div>" +
      '<div class="project__body">' +
      '<span class="project__meta">' + esc(p.meta) + "</span>" +
      "<h3>" + esc(p.title) + "</h3>" +
      "<p>" + esc(p.summary) + "</p>" +
      '<div class="chips">' + tags + "</div>" +
      "</div></article>"
    );
  }

  function render() {
    document.querySelectorAll("[data-projects]").forEach(function (box) {
      var list = window.PROJECTS.slice();
      if (box.getAttribute("data-projects") === "featured") list = list.slice(0, 2);
      box.innerHTML = list.map(card).join("");
    });
  }

  // Scripts are deferred, so the DOM is ready; render before main.js collects .reveal elements.
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();