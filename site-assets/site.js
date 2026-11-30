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

const paperCarousel = document.querySelector("[data-paper-carousel]");

if (paperCarousel) {
  const deck = paperCarousel.querySelector("[data-paper-deck]");
  const slides = [...deck.querySelectorAll("[data-paper-slide]")];
  const controls = paperCarousel.querySelector("[data-paper-controls]");
  const toggle = controls.querySelector("[data-paper-toggle]");
  const count = controls.querySelector("[data-paper-count]");
  const status = paperCarousel.querySelector("[data-paper-status]");
  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  let current = 0;
  let rotating = !motion.matches;
  let hovering = false;
  let rotationTimer;

  function scheduleRotation() {
    clearTimeout(rotationTimer);
    if (rotating && !hovering && !document.hidden) {
      rotationTimer = setTimeout(() => move(1, false), 6000);
    }
  }

  function setRotation(active) {
    rotating = active;
    toggle.textContent = active ? "Pause" : "Play";
    toggle.setAttribute("aria-label", active ? "Pause rotation" : "Start rotation");
    scheduleRotation();
  }

  function move(step, manual) {
    const previous = slides[current];
    previous.removeAttribute("data-current");
    previous.inert = true;
    previous.setAttribute("aria-hidden", "true");
    current = (current + step + slides.length) % slides.length;
    const next = slides[current];
    deck.dataset.direction = step < 0 ? "back" : "forward";
    next.setAttribute("data-current", "");
    next.inert = false;
    next.removeAttribute("aria-hidden");
    count.textContent = `${current + 1} / ${slides.length}`;
    if (manual) {
      const name = next.querySelector(".paper-slide-caption p:last-child").textContent;
      status.textContent = `Paper ${current + 1} of ${slides.length}. ${name}`;
      setRotation(false);
    } else {
      scheduleRotation();
    }
  }

  for (const slide of slides.slice(1)) {
    slide.setAttribute("aria-hidden", "true");
    slide.hidden = false;
  }
  controls.hidden = false;
  toggle.addEventListener("click", () => setRotation(!rotating));
  controls.querySelector("[data-paper-prev]").addEventListener("click", () => move(-1, true));
  controls.querySelector("[data-paper-next]").addEventListener("click", () => move(1, true));
  deck.addEventListener("mouseenter", () => {
    hovering = true;
    scheduleRotation();
  });
  deck.addEventListener("mouseleave", () => {
    hovering = false;
    scheduleRotation();
  });
  deck.addEventListener("focusin", () => setRotation(false));
  motion.addEventListener("change", () => {
    if (motion.matches) setRotation(false);
  });
  document.addEventListener("visibilitychange", scheduleRotation);
  setRotation(rotating);
}
