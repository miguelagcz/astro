import { track } from "./track";
import { animate } from "motion/mini"; // ~2-3 KB, usa Web Animations API (acelerada por GPU)

/** inView mínimo con IntersectionObserver (0 KB extra). Dispara una vez; si `onLeave` existe, se vuelve a observar. */
function inView(el: Element, onEnter: () => void | (() => void), opts: { amount?: number } = {}) {
  let leave: void | (() => void);
  const io = new IntersectionObserver(([e]) => {
    if (e.isIntersecting) leave = onEnter();
    else if (typeof leave === "function") { leave(); leave = undefined; }
    if (e.isIntersecting && typeof leave !== "function") io.disconnect();
  }, { threshold: opts.amount ?? 0 });
  io.observe(el);
}

const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

/* 1. Header: se oculta al bajar (umbral 50 px), aparece al subir. Un solo listener pasivo. */
const header = document.querySelector<HTMLElement>("[data-header]");
const burger = document.querySelector<HTMLButtonElement>("[data-burger]");
const menu = document.querySelector<HTMLElement>("[data-menu]");
let last = 0;
addEventListener(
  "scroll",
  () => {
    if (!header || burger?.getAttribute("aria-expanded") === "true") return;
    const y = scrollY;
    header.classList.toggle("oculto", y > last && y > 50);
    last = Math.max(y, 0);
  },
  { passive: true },
);

/* 2. Menú móvil */
burger?.addEventListener("click", () => {
  const open = burger.getAttribute("aria-expanded") !== "true";
  burger.setAttribute("aria-expanded", String(open));
  menu?.classList.toggle("abierto", open);
});

/* 3. Video: se descarga y reproduce solo cuando entra en pantalla (antes: 25 MB al cargar). */
document.querySelectorAll<HTMLVideoElement>("video[data-lazy-video]").forEach((v) => {
  inView(v, () => {
    if (!v.src) v.src = v.dataset.lazyVideo!;
    if (!reduce) v.play().catch(() => {});
    return () => v.pause();
  }, { amount: 0.25 });
});

/* 4. Reveal al hacer scroll con Motion. Reemplaza los 8 observers copiados en los JS viejos. */
if (!reduce) {
  const title = document.querySelector<HTMLElement>("[data-hero-title]");
  if (title) {
    animate(title, { opacity: [0, 1], transform: ["translateY(40px)", "none"] }, { duration: 0.8, ease: "easeOut" });
  }
  document.querySelectorAll<HTMLElement>("[data-reveal]").forEach((el) => {
    inView(el, () => {
      animate(el, { opacity: [0, 1], transform: ["translateY(28px)", "none"] }, { duration: 0.7, ease: "easeOut" });
      el.style.opacity = "1"; el.style.transform = "none";
    }, { amount: 0.15 });
  });
  // Ejemplo de stagger para tarjetas/listas:
  document.querySelectorAll<HTMLElement>(".pasos").forEach((list) => {
    inView(list, () => {
      [...list.children].forEach((li, i) =>
        animate(li, { opacity: [0.4, 1], transform: ["translateX(-20px)", "none"] }, { delay: i * 0.12, duration: 0.6 }));
    });
  });
}

/* 5. Formulario de leads: envía a /api/lead (Cloudflare Pages Function) sin exponer el webhook. */
document.querySelectorAll<HTMLFormElement>("[data-lead-form]").forEach((form) => {
  const estado = form.querySelector<HTMLElement>("[data-estado]");
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (estado) estado.textContent = "Enviando…";
    try {
      const r = await fetch(form.action, { method: "POST", body: new FormData(form) });
      if (!r.ok) throw new Error(String(r.status));
      if (form.dataset.redirect) { location.href = form.dataset.redirect; return; }
      track("generate_lead", { lead_origen: form.querySelector<HTMLInputElement>("[name=origen]")?.value ?? "formulario" });
      form.reset();
      if (estado) estado.textContent = form.dataset.ok ?? "¡Listo! Revisa tu correo.";
    } catch {
      if (estado) estado.textContent = "No pudimos enviarlo. Intenta de nuevo en un momento.";
    }
  });
});

/* 6. Contador: cuenta de 0 a la cifra final al entrar en pantalla (la cifra final ya está en el HTML). */
document.querySelectorAll<HTMLElement>("[data-contador]").forEach((root) => {
  const total = Number(root.dataset.total), cifra = root.querySelector<HTMLElement>("[data-cifra]");
  if (!cifra || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const io = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return; io.disconnect();
    const t0 = performance.now(), dur = 2200;
    const paso = (t: number) => { const p = Math.min((t - t0) / dur, 1); cifra.textContent = `+$${(total * (1 - Math.pow(1 - p, 3))).toFixed(1)} MDP`; if (p < 1) requestAnimationFrame(paso); };
    requestAnimationFrame(paso);
  }, { threshold: 0.5 });
  io.observe(root);
});

/* 7. Medición: clics en botones marcados, teléfono, correo y WhatsApp. */
document.addEventListener("click", (e) => {
  const a = (e.target as HTMLElement).closest<HTMLAnchorElement>("a[data-track], a[href^='tel:'], a[href^='mailto:'], a[href*='wa.me']");
  if (!a) return;
  const h = a.getAttribute("href") ?? "";
  if (a.dataset.track) track("cta_click", { cta: a.dataset.track, destino: h });
  else track("contact_click", { medio: h.startsWith("tel:") ? "telefono" : h.startsWith("mailto:") ? "correo" : "whatsapp" });
});
