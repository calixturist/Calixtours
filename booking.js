// Reuse the same destination selection for cards, the gallery and the quote.
(() => {
  const en = document.documentElement.lang === "en";
  const text = (es, english) => en ? english : es;
  const people = form.elements.people;
  const less = document.querySelector("#less");
  const more = document.querySelector("#more");
  const extras = document.querySelector("#extras");
  const custom = document.querySelector(".custom-place");

  function updateStepper() {
    less.disabled = people.valueAsNumber <= 1;
    more.disabled = people.valueAsNumber >= 6;
  }
  function step(direction) {
    if (direction > 0) people.stepUp();
    else people.stepDown();
    people.dispatchEvent(new Event("input", {bubbles: true}));
  }
  less.onclick = () => step(-1);
  more.onclick = () => step(1);
  people.addEventListener("input", updateStepper);
  updateStepper();
  form.addEventListener("input", editTrip);
  form.addEventListener("change", editTrip);
  form.addEventListener("invalid", event => {
    if (extras.contains(event.target)) extras.open = true;
  }, true);
  // Enter in a field should never open an external app.
  form.addEventListener("keydown", event => {
    if (event.key === "Enter" && event.target.matches("input") &&
        !event.defaultPrevented && !event.isComposing) {
      event.preventDefault();
      form.requestSubmit(preview);
    }
  });

  function message() {
    const data = new FormData(form);
    const date = dateInput.value && new Intl.DateTimeFormat(en ? "en-US" : "es-SV", {
      dateStyle: "long"
    }).format(new Date(dateInput.value + "T12:00:00"));
    const services = data.getAll("services").join(", ");
    const pickup = pickupLocation.value.trim();
    const notes = data.get("notes").trim();
    return [
      text("¡Hola, Calixtours! Quisiera cotizar un viaje privado.", "Hi Calixtours! I'd like a quote for a private trip."),
      text("Destinos", "Destinations") + ": " + [...selectedPlaces.values()].join(", "),
      text("Viajeros", "Travelers") + ": " + people.value,
      text("Fecha", "Date") + ": " + (date || text("Por definir", "Flexible")),
      form.elements.duration.selectedIndex > 0 && text("Duración", "Duration") + ": " + data.get("duration"),
      pickup && text("Recogida", "Pickup") + ": " + pickupType.selectedOptions[0].textContent + " · " + pickup,
      services && text("Servicios", "Services") + ": " + services,
      notes && text("Comentarios", "Notes") + ": " + notes,
      text("¿Me confirman disponibilidad, precio total, qué incluye y condiciones de cancelación?",
           "Could you confirm availability, the total price, what’s included and the cancellation terms?")
    ].filter(Boolean).join("\n");
  }

  form.addEventListener("submit", event => {
    event.preventDefault();
    const action = event.submitter?.id;
    if (action === "preview-trip" && !result.hidden) {
      editTrip();
      return;
    }
    dateInput.min = localToday();
    if (!pickupLocation.disabled && !pickupLocation.value.trim()) {
      pickupLocation.setCustomValidity(text("Indica un punto de recogida.", "Enter a pickup location."));
    }
    if (!form.reportValidity()) return;
    if (customPlace.value.trim()) {
      custom.open = true;
      if (!addCustomPlace()) return;
      custom.open = false;
    }
    if (!selectedPlaces.size) {
      placesError.textContent = text("Elige al menos un destino para cotizar.", "Choose at least one destination for your quote.");
      placesError.hidden = false;
      document.querySelector(".place-option").focus();
      return;
    }
    summary.value = message();
    result.hidden = false;
    preview.setAttribute("aria-expanded", "true");
    shareButton.hidden = typeof navigator.share !== "function";
    status.textContent = "";
    const {whatsappNumber, bookingEmail} = window.CALIXTOURS_CONFIG;
    const body = encodeURIComponent(summary.value);
    if (action === "whatsapp-trip") {
      document.dispatchEvent(new CustomEvent("calixtours:quote", {detail:"whatsapp"}));
      window.open("https://wa.me/" + whatsappNumber + "?text=" + body, "_blank", "noopener,noreferrer");
    } else if (action === "email-trip") {
      document.dispatchEvent(new CustomEvent("calixtours:quote", {detail:"email"}));
      const subject = encodeURIComponent(text("Cotización de viaje", "Trip quote") + " | Calixtours");
      location.href = "mailto:" + bookingEmail + "?subject=" + subject + "&body=" + body;
    } else {
      summary.focus({preventScroll: true});
      result.scrollIntoView({block: "nearest"});
    }
  });
})();
