// Reuse the same destination selection for cards, the gallery and the quote.
(() => {
  const en = document.documentElement.lang.startsWith("en");
  const text = (es, english) => en ? english : es;
  const counts = [...form.querySelectorAll(".stepper output")];
  const total = document.querySelector("#people");
  const groupError = document.querySelector("#group-error");
  const extras = document.querySelector("#extras");
  const custom = document.querySelector(".custom-place");
  const limit = 6;

  function groupSize() {
    return counts.reduce((sum, field) => sum + Number(field.value), 0);
  }

  function updateGroup() {
    const size = groupSize();
    total.textContent = size;
    if (size > 0) groupError.hidden = true;
    for (const field of counts) {
      field.previousElementSibling.disabled = Number(field.value) === 0;
      field.nextElementSibling.disabled = size >= limit;
    }
  }
  for (const button of form.querySelectorAll("[data-step]")) {
    button.addEventListener("click", () => {
      const field = button.parentElement.querySelector("output");
      field.value = Number(field.value) + Number(button.dataset.step);
      updateGroup();
      editTrip();
    });
  }
  updateGroup();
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
      text("¡Hola, Calixtours! Quisiera cotizar un viaje privado.", "Hi Calixtours! I’d like a quote for a private tour."),
      text("Destinos", "Destinations") + ": " + [...selectedPlaces.values()].join(", "),
      text("Total de viajeros", "Total travelers") + ": " + groupSize(),
      counts.map(field => field.labels[0].textContent + ": " + field.value).join(" · "),
      text("Fecha", "Date") + ": " + (date || text("Por definir", "Not sure yet")),
      form.elements.duration.selectedIndex > 0 && text("Duración", "Duration") + ": " + data.get("duration"),
      pickup && text("Recogida", "Pickup") + ": " + pickupType.selectedOptions[0].textContent + " · " + pickup,
      services && text("Servicios", "Services") + ": " + services,
      notes && text("Comentarios", "Notes") + ": " + notes,
      text("¿Me confirman disponibilidad, precio total, qué incluye y condiciones de cancelación?",
           "Could you check availability and send me the total price, what’s included, and your cancellation policy?")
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
      pickupLocation.setCustomValidity(text("Indica un punto de recogida.", "Where should we pick you up?"));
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
    if (groupSize() < 1) {
      groupError.hidden = false;
      form.querySelector('[data-step="1"]').focus();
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
      window.open("https://wa.me/" + whatsappNumber + "?text=" + body, "_blank", "noopener,noreferrer");
    } else if (action === "email-trip") {
      const subject = encodeURIComponent(text("Cotización de viaje", "Private tour quote request") + " | Calixtours");
      location.href = "mailto:" + bookingEmail + "?subject=" + subject + "&body=" + body;
    } else {
      summary.focus({preventScroll: true});
      result.scrollIntoView({block: "nearest"});
    }
  });
})();
