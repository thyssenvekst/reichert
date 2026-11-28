(function () {
  var kopf = document.querySelector(".kopf");
  var nav = document.getElementById("nav");
  var menueKnopf = document.querySelector(".menue-knopf");
  function kopfHoehe() {
    var h = kopf.getBoundingClientRect().bottom;
    document.documentElement.style.setProperty("--kopf-h", Math.max(h, 0) + "px");
  }
  kopfHoehe();
  window.addEventListener("resize", kopfHoehe);
  if (menueKnopf && nav) {
    menueKnopf.addEventListener("click", function () {
      var offen = nav.classList.toggle("offen");
      menueKnopf.setAttribute("aria-expanded", offen ? "true" : "false");
      menueKnopf.querySelector(".menue-knopf__text").textContent = offen ? "Schließen" : "Menü";
      kopfHoehe();
      document.body.style.overflow = offen ? "hidden" : "";
    });
  }
  var gruppenKnopf = document.querySelector(".nav__knopf");
  var menue = document.getElementById("weitere-menue");
  function schliessen() {
    if (!menue) return;
    menue.classList.remove("offen");
    gruppenKnopf.setAttribute("aria-expanded", "false");
  }
  if (gruppenKnopf && menue) {
    gruppenKnopf.addEventListener("click", function (e) {
      e.stopPropagation();
      var offen = menue.classList.toggle("offen");
      gruppenKnopf.setAttribute("aria-expanded", offen ? "true" : "false");
    });
    document.addEventListener("click", function (e) { if (!menue.contains(e.target)) schliessen(); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menue.classList.contains("offen")) { schliessen(); gruppenKnopf.focus(); }
    });
  }
  // Menü per Escape schließen
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && nav && nav.classList.contains("offen")) { menueKnopf.click(); menueKnopf.focus(); }
  });
})();
