// Aggregate counts only. Never send URLs, form values or a visitor ID.
(() => {
  "use strict";
  const site = "https://calixturist.github.io";
  if (location.origin !== site || !/^\/Calixtours\/((index|en)\.html|(destinos|viajes|en\/destinations|en\/trips)\/([a-z0-9-]+\.html)?)?$/.test(location.pathname)) return;
  if (navigator.globalPrivacyControl || navigator.doNotTrack === "1" || window.doNotTrack === "1") return;
  if (typeof window.fetch !== "function") return;

  const language = document.documentElement.lang.startsWith("en") ? "en" : "es";
  const albums = new Set(["espiritu", "coatepeque", "tunco", "santa-ana", "centro", "cuco"]);
  function count(event) {
    fetch("https://calixtours-contador.khakiitem128.chatgpt.site/v1/event", {
      body: event + "|" + language,
      method: "POST",
      mode: "cors",
      credentials: "omit",
      referrerPolicy: "no-referrer",
      keepalive: true,
      redirect: "error",
      headers: {"Content-Type": "text/plain"}
    }).catch(() => {});
  }
  function onLoad() {
    const type = performance.getEntriesByType?.("navigation")[0]?.type;
    const internal = document.referrer.startsWith(site + "/Calixtours/");
    count(internal || type === "reload" || type === "back_forward" ? "view" : "entry");
  }
  if (document.prerendering) document.addEventListener("prerenderingchange", onLoad, {once:true});
  else onLoad();
  window.addEventListener("pageshow", event => {
    if (event.persisted) count("view");
  });

  let started = false;
  function startQuote() {
    if (started) return;
    started = true;
    count("quote_start");
  }
  document.querySelector("#trip-form")?.addEventListener("input", startQuote);
  document.addEventListener("click", event => {
    const target = event.target;
    if (target.closest(".place-option, .stepper button, [data-destination], .add-destination[aria-pressed=true]")) startQuote();
    if (target.closest('a[href^="https://wa.me/"]')) count("whatsapp");
    if (target.closest('a[href^="mailto:"]')) count("email");
  });
  document.addEventListener("calixtours:gallery", event => {
    if (albums.has(event.detail)) count("gallery_" + event.detail);
  });
  document.addEventListener("calixtours:quote", event => {
    if (event.detail !== "whatsapp" && event.detail !== "email") return;
    startQuote();
    count(event.detail);
  });
})();
