const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".main-nav");

if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    toggle.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", String(open));
  });

  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      nav.classList.remove("is-open");
      toggle.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    });
  });
}

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const items = document.querySelectorAll(".reveal");

if (reduceMotion || !("IntersectionObserver" in window)) {
  items.forEach((item) => item.classList.add("is-visible"));
} else {
  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        obs.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  items.forEach((item) => observer.observe(item));
}

const compare = document.querySelector("[data-compare]");
if (compare) {
  const range = compare.querySelector("[data-compare-range]");
  const before = compare.querySelector("[data-compare-before]");
  const line = compare.querySelector("[data-compare-line]");

  const updateCompare = (value) => {
    const numericValue = Math.min(100, Math.max(0, Number(value)));
    const pct = `${numericValue}%`;
    before.style.clipPath = `inset(0 ${100 - numericValue}% 0 0)`;
    line.style.left = pct;
    range.setAttribute("aria-valuetext", `${Math.round(numericValue)}% antes`);
  };

  updateCompare(range.value);
  range.addEventListener("input", (event) => updateCompare(event.target.value));
}

const header = document.querySelector(".site-header");
if (header) {
  const updateHeader = () => header.classList.toggle("is-scrolled", window.scrollY > 24);
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}

const limitedFields = document.querySelectorAll("[data-char-limit]");
limitedFields.forEach((field) => {
  const wrapper = field.closest(".field");
  const counter = wrapper ? wrapper.querySelector("[data-char-count]") : null;
  const limit = Number(field.dataset.charLimit || field.maxLength || 0);

  if (!counter || !limit) return;

  const updateCounter = () => {
    const length = field.value.length;
    counter.textContent = `${length.toLocaleString("es-CL")} / ${limit.toLocaleString("es-CL")}`;
  };

  updateCounter();
  field.addEventListener("input", updateCounter);
});
