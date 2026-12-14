/* The markup supplies translated titles, image sources and planner IDs. */
(() => {
  "use strict";
  const $ = (selector) => document.querySelector(selector);
  const all = (selector) => [...document.querySelectorAll(selector)];
  const cards = all(".destination");
  const shots = all(".gallery-shot");
  const themes = {
    mountains: shot => ["espiritu", "santa-ana"].includes(shot.dataset.group),
    pacific: shot => ["cuco", "tunco"].includes(shot.dataset.group),
    dusk: shot => ["espiritu-2", "tunco-1", "centro-2"].includes(shot.dataset.shot)
  };
  function photosFor(key) {
    if (key === "all") return shots;
    return shots.filter(themes[key] || (shot => shot.dataset.group === key));
  }
  const cardFor = key => cards.find(card => card.dataset.category === key);
  const coverFor = card => shots.find(shot => shot.dataset.shot === card.dataset.cover);

  const header = $(".site-header");
  const language = $(".language-switch");
  const whatsapp = $("a.whatsapp");
  const planner = $("#planifica");
  function updateHeader() {
    header.classList.toggle("scrolled", scrollY > 36);
    const rect = planner.getBoundingClientRect();
    whatsapp.hidden = scrollY < hero.offsetHeight - 80 ||
      (rect.top < innerHeight && rect.bottom > 0);
  }
  window.addEventListener("scroll", updateHeader, {passive: true});
  window.addEventListener("resize", updateHeader);
  document.addEventListener("click", event => {
    if (!language.contains(event.target)) language.open = false;
    else closeMenu();
  });
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && language.open) {
      language.open = false;
      language.querySelector("summary").focus();
    }
  });

  function enableSwipe(area, move) {
    let start;
    area.addEventListener("touchstart", event => {
      start = event.touches.length === 1 ? event.touches[0] : null;
    }, {passive: true});
    area.addEventListener("touchend", event => {
      if (!start) return;
      const dx = event.changedTouches[0].clientX - start.clientX;
      const dy = event.changedTouches[0].clientY - start.clientY;
      if (Math.abs(dx) > 48 && Math.abs(dx) > 1.4 * Math.abs(dy)) move(dx < 0 ? 1 : -1);
      start = null;
    }, {passive: true});
  }

  const hero = $(".hero");
  const albumLink = $(".hero-album");
  const heroImage = $(".hero-photo");
  const slides = [cardFor(albumLink.dataset.album), ...cards.filter(card => card.dataset.category !== albumLink.dataset.album)];
  let slide = 0;
  function moveHero(delta) {
    slide = (slide + delta + slides.length) % slides.length;
    const card = slides[slide];
    const cover = coverFor(card);
    const key = card.dataset.category;
    heroImage.src = cover.href;
    heroImage.alt = cover.querySelector("img").alt;
    albumLink.dataset.album = key;
    albumLink.querySelector("[aria-live]").textContent = card.dataset.title;
    $(".previews").replaceChildren(...photosFor(key).filter(item => item !== cover).map(item => {
      const thumb = document.createElement("button");
      thumb.type = "button";
      thumb.append(item.querySelector("img").cloneNode());
      thumb.onclick = () => openAlbum(key, item);
      return thumb;
    }));
    $("#index").textContent = String(slide + 1).padStart(2, "0");
    $(".progress").style.setProperty("--progress", ((slide + 1) / slides.length * 100) + "%");
  }
  const playback = $(".playback");
  let timer;
  function play(enabled) {
    clearInterval(timer);
    timer = enabled ? setInterval(() => moveHero(1), 6500) : null;
    playback.classList.toggle("playing", enabled);
    playback.setAttribute("aria-label", enabled ? playback.dataset.pause : playback.dataset.play);
  }
  function advance(delta) {
    play(false);
    moveHero(delta);
  }
  playback.onclick = () => play(!timer);
  $(".hero-prev").onclick = () => advance(-1);
  $(".hero-next").onclick = () => advance(1);
  document.addEventListener("visibilitychange", () => play(false));
  new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) play(false);
  }).observe(hero);
  enableSwipe(hero, advance);
  moveHero(0);
  updateHeader();

  const filter = $("#album");
  const grid = $(".gallery-grid");
  const expand = $("#show-all");
  function filterGallery() {
    const preview = filter.value === "all";
    const visible = photosFor(filter.value);
    shots.forEach(shot => shot.hidden = !visible.includes(shot));
    grid.classList.toggle("is-preview", preview);
    expand.hidden = !preview;
    expand.setAttribute("aria-expanded", "false");
  }
  filter.addEventListener("change", filterGallery);
  expand.onclick = () => {
    const collapsed = grid.classList.toggle("is-preview");
    expand.setAttribute("aria-expanded", String(!collapsed));
    if (collapsed) {
      filter.focus({preventScroll: true});
      $("#galeria").scrollIntoView();
    } else {
      shots[6].focus({preventScroll: true});
      shots[6].scrollIntoView({block: "nearest"});
    }
  };
  filterGallery();

  const viewer = $("#photo-dialog");
  const photo = $("#expanded-photo");
  const strip = $(".filmstrip");
  const add = viewer.querySelector(".add-destination");
  let album = [];
  let current = 0;
  function show(index) {
    current = (index + album.length) % album.length;
    const shot = album[current];
    const card = cardFor(shot.dataset.group);
    const sourceButton = card.querySelector(".add-destination");
    photo.src = shot.href;
    photo.alt = shot.querySelector("img").alt;
    $("#photo-caption").textContent = photo.alt;
    $(".viewer-title").textContent = card.querySelector("h3").textContent;
    $(".viewer-count").textContent = (current + 1) + " / " + album.length;
    for (const attr of ["aria-pressed", "aria-label"]) add.setAttribute(attr, sourceButton.getAttribute(attr));
    add.textContent = sourceButton.textContent;
    add.onclick = () => {
      sourceButton.click();
      show(current);
    };
    [...strip.children].forEach((button, i) => button.setAttribute("aria-current", String(i === current)));
    const active = strip.children[current];
    strip.scrollLeft = active.offsetLeft - strip.offsetLeft - (strip.clientWidth - active.offsetWidth) / 2;
  }
  function openAlbum(group, selected) {
    play(false);
    album = photosFor(group);
    strip.replaceChildren(...album.map((item, i) => {
      const button = document.createElement("button");
      button.type = "button";
      button.append(item.querySelector("img").cloneNode());
      button.onclick = () => show(i);
      return button;
    }));
    viewer.showModal();
    document.dispatchEvent(new CustomEvent("calixtours:gallery", {detail:selected.dataset.group}));
    show(album.indexOf(selected));
  }
  all("[data-album]").forEach(link => link.onclick = event => {
    event.preventDefault();
    const key = link.dataset.album;
    openAlbum(key, coverFor(cardFor(key)));
  });
  shots.forEach(shot => shot.onclick = event => {
    event.preventDefault();
    openAlbum(filter.value, shot);
  });
  $(".close-photo").onclick = () => viewer.close();
  viewer.querySelector("a").onclick = () => {
    if (!selectedPlaces.size) add.click();
    viewer.close();
    editTrip();
    planner.scrollIntoView();
  };
  $(".photo-prev").onclick = () => show(current - 1);
  $(".photo-next").onclick = () => show(current + 1);
  viewer.addEventListener("keydown", event => {
    if (event.key === "ArrowRight") show(current + 1);
    if (event.key === "ArrowLeft") show(current - 1);
  });
  enableSwipe($(".stage"), delta => show(current + delta));
})();
