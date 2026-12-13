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
      paper.hidden = type === "Lead"
        ? paper.dataset.lead !== "true"
        : type !== "All" && type !== paper.dataset.publicationType;
    }
    for (const year of document.querySelectorAll(".pub-year")) {
      year.hidden = !year.querySelector(".publication:not([hidden])");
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
      total += visible;
      if (!year.id) continue;
      const jump = document.querySelector(`.news-jump a[href="#${year.id}"]`);
      jump.closest("li").hidden = year.hidden;
    }
    const hasAdditional = years.some(year => year.id && !year.hidden);
    document.querySelector("#additional-news").hidden = !hasAdditional;
    document.querySelector(".news-jump").hidden = !hasAdditional;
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
  const toggle = paperCarousel.querySelector("[data-paper-toggle]");
  let current = 0;
  let rotating = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let slideFocused = false;
  let rotationTimer;

  function scheduleRotation() {
    clearTimeout(rotationTimer);
    if (rotating && !slideFocused && !document.hidden) {
      rotationTimer = setTimeout(() => showPaper((current + 1) % slides.length), 5000);
    }
  }

  function setRotation(active) {
    rotating = active;
    toggle.textContent = active ? "Pause rotation" : "Resume rotation";
    scheduleRotation();
  }

  function showPaper(index) {
    const previous = slides[current];
    previous.removeAttribute("data-current");
    previous.inert = true;
    previous.setAttribute("aria-hidden", "true");
    dots[current].setAttribute("aria-pressed", "false");
    current = index;
    dots[current].setAttribute("aria-pressed", "true");
    const next = slides[current];
    deck.setAttribute("data-rotated", "");
    next.setAttribute("data-current", "");
    next.inert = false;
    next.removeAttribute("aria-hidden");
    scheduleRotation();
  }

  for (const slide of slides.slice(1)) {
    slide.setAttribute("aria-hidden", "true");
    slide.hidden = false;
  }
  const controls = paperCarousel.querySelector(".paper-dots");
  const dots = controls.querySelectorAll("button");
  dots.forEach((dot, index) => dot.addEventListener("click", () => showPaper(index)));
  controls.hidden = false;
  toggle.hidden = false;
  toggle.addEventListener("click", () => setRotation(!rotating));
  deck.addEventListener("focusin", () => {
    slideFocused = true;
    scheduleRotation();
  });
  deck.addEventListener("focusout", (event) => {
    slideFocused = deck.contains(event.relatedTarget);
    scheduleRotation();
  });
  document.addEventListener("visibilitychange", scheduleRotation);
  setRotation(rotating);
}

const viewer = document.querySelector('dialog');
if (viewer) {
  const figure = viewer.querySelector('img');
  const magnify = viewer.querySelector('.magnify');
  const viewport = viewer.querySelector('.viewport');
  function scaleFigure(large) {
    viewport.classList.toggle('large', large);
    magnify.setAttribute('aria-pressed',String(large));
    magnify.textContent = large ? 'Fit figure' : 'Zoom in';
    viewport.scrollTo(0,0);
  }
  magnify.onclick = () => scaleFigure(!viewport.classList.contains('large'));
  figure.onclick = magnify.onclick;
  viewer.querySelector('.dismiss').onclick = () => viewer.close();
  viewer.addEventListener('click', e => { if (e.target===viewer) viewer.close(); });
  for (const button of document.querySelectorAll('.zoom')) {
    button.onclick = () => {
      const source = button.querySelector('img');
      figure.src = source.currentSrc || source.src;
      figure.alt = source.alt;
      viewer.querySelector('p').textContent = source.alt;
      scaleFigure(false);
      viewer.showModal();
    };
  }
}
const hero = document.querySelector('.molecule-view');
if (hero) {
  const art = hero.querySelector('button img');
  for (const mask of hero.querySelectorAll('.surface')) {
    const target = document.createElement('span');
    target.className='highlight';
    target.setAttribute('aria-hidden','true');
    target.style.maskImage = 'url("'+mask.src+'")';
    target.style.webkitMaskImage = target.style.maskImage;
    target.style.backgroundImage = 'url("'+art.src+'")';
    mask.replaceWith(target);
  }
}
