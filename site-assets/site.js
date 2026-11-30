const filter = document.querySelector("[data-publication-filter]");

if (filter) {
  const papers = [...document.querySelectorAll("[data-publication-type]")];
  const buttons = [...filter.querySelectorAll("button")];
  const count = document.querySelector("[data-publication-count]");
  filter.hidden = false;

  filter.addEventListener("click", (event) => {
    const selected = event.target.closest("button[data-filter]");
    if (!selected) return;

    const type = selected.dataset.filter;
    for (const button of buttons) {
      button.setAttribute("aria-pressed", String(button === selected));
    }
    for (const paper of papers) {
      paper.hidden = type !== "All" && type !== paper.dataset.publicationType;
    }
    const shown = papers.filter((paper) => !paper.hidden).length;
    count.textContent = shown === 1 ? "1 publication" : shown + " publications";
  });
}

document.querySelector("[data-print]")?.removeAttribute("hidden");
document.querySelector("[data-print]")?.addEventListener("click", () => window.print());
