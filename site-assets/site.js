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

const newsFilter = document.querySelector("[data-news-filter]");

if (newsFilter) {
  const topic = newsFilter.querySelector("select");
  const years = [...document.querySelectorAll("[data-news-year]")];
  const count = newsFilter.querySelector("[data-news-count]");

  function filterNews() {
    let total = 0;
    for (const year of years) {
      let visible = 0;
      for (const entry of year.querySelectorAll("[data-news-topic]")) {
        entry.hidden = topic.value !== "" && entry.dataset.newsTopic !== topic.value;
        if (!entry.hidden) visible++;
      }
      year.hidden = visible === 0;
      const jump = document.querySelector(`.news-jump a[href="#${year.id}"]`);
      jump.closest("li").hidden = year.hidden;
      total += visible;
    }
    count.textContent = total === 1 ? "1 entry" : `${total} entries`;
  }

  newsFilter.hidden = false;
  filterNews();
  topic.addEventListener("change", filterNews);
}
