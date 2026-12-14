// Set the public GA4 web stream ID here only after disabling enhanced
// measurement in the stream. Never put OAuth secrets or access tokens here.
(() => {
  "use strict";
  const id = "";
  const choiceKey = "calixtours.analytics.v1";
  if (!/^G-[A-Z0-9]{6,18}$/.test(id) ||
      location.origin !== "https://calixturist.github.io" ||
      !/^\/Calixtours\/(index\.html|en\.html)?$/.test(location.pathname)) return;

  const banner = document.querySelector("#analytics-choice");
  const settings = document.querySelector("#analytics-settings");
  const en = document.documentElement.lang.startsWith("en");
  const privacySignal = navigator.globalPrivacyControl === true || navigator.doNotTrack === "1";
  const destinations = new Set(["coatepeque", "tunco", "santa-ana", "espiritu", "centro", "cuco"]);
  let enabled = false;
  let started = false;
  let pageSeen = false;
  const tag = (...args) => window.gtag(...args);
  function event(name) {
    if (enabled) tag("event", name, {send_to:id});
  }
  function activate() {
    if (enabled || privacySignal) return;
    enabled = true;
    window["ga-disable-" + id] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function() { window.dataLayer.push(arguments); };
    tag("consent", "default", {
      analytics_storage:"granted", ad_storage:"denied", ad_user_data:"denied", ad_personalization:"denied"
    });
    tag("js", new Date());
    tag("config", id, {
      send_page_view:false, cookie_prefix:"calixtours", cookie_domain:"none",
      cookie_expires:7776000, allow_google_signals:false, allow_ad_personalization_signals:false,
      page_location:location.origin + location.pathname, page_referrer:"", page_title:en?"Calixtours EN":"Calixtours ES"
    });
    if (!document.getElementById("ctx-ga")) {
      const script = document.createElement("script");
      script.id = "ctx-ga";
      script.async = true;
      script.referrerPolicy = "no-referrer";
      script.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
      document.head.append(script);
    }
    if (!pageSeen) {
      event("page_view");
      pageSeen = true;
    }
  }
  function decline() {
    enabled = false;
    window["ga-disable-" + id] = true;
    if (window.gtag) tag("consent", "update", {analytics_storage:"denied"});
    for (const item of document.cookie.split(";")) {
      const key = item.split("=")[0].trim();
      if (/^calixtours_+ga(?:_|$)/.test(key)) document.cookie = key+"=; Max-Age=0; Path=/; Secure; SameSite=Lax";
    }
  }
  function choose(allow) {
    try {localStorage.setItem(choiceKey, allow?"yes":"no");} catch {}
    banner.hidden = true;
    if (allow) activate(); else decline();
  }
  if (privacySignal) {decline();return}
  settings.hidden = false;
  settings.onclick = () => {banner.hidden=false;banner.querySelector("button").focus()};
  banner.querySelector("[data-allow]").onclick = () => choose(true);
  banner.querySelector("[data-deny]").onclick = () => choose(false);
  let saved;
  try {saved = localStorage.getItem(choiceKey)} catch {}
  if (saved === "yes") activate();
  else if (saved !== "no") banner.hidden = false;
  window.addEventListener("storage", e => {
    if (e.key === choiceKey) {
      banner.hidden = true;
      if (e.newValue === "yes") activate(); else decline();
    }
  });
  function startQuote() {
    if (enabled && !started) { started = true; event("ctx_quote_start"); }
  }
  document.querySelector("#trip-form").addEventListener("input",startQuote);
  document.addEventListener("click", e => {
    if (!enabled) return;
    if (e.target.closest(".place-option, .stepper button, [data-destination], .add-destination[aria-pressed=true]")) startQuote();
    if (e.target.closest('a[href^="https://wa.me/"]')) event("ctx_whatsapp");
    if (e.target.closest('a[href^="mailto:"]')) event("ctx_email");
  });
  document.addEventListener("calixtours:gallery", e => {
    if (destinations.has(e.detail)) event("ctx_gallery_"+e.detail.replaceAll("-","_"));
  });
  document.addEventListener("calixtours:quote", e => {
    if (e.detail !== "whatsapp" && e.detail !== "email") return;
    startQuote();
    event(e.detail === "whatsapp" ? "ctx_whatsapp" : "ctx_email");
  });
})();
