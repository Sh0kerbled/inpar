// v-reveal: fades an element up the first time it scrolls into view.
// v-reveal="i" staggers siblings by i * 90ms (capped so long lists don't lag).
const reduced = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

let io;
const observer = () =>
  (io ??= new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        e.target.classList.add("is-in");
        io.unobserve(e.target);
      }),
    { rootMargin: "0px 0px -8% 0px", threshold: 0.12 },
  ));

export default {
  mounted(el, { value }) {
    if (reduced() || !("IntersectionObserver" in window)) return;
    el.dataset.reveal = "";
    if (value) el.style.setProperty("--reveal-delay", `${Math.min(value, 6) * 90}ms`);
    observer().observe(el);
  },
  unmounted(el) {
    io?.unobserve(el);
  },
};
