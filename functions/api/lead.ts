// Cloudflare Pages Function -> POST /api/lead
// Variables (Pages > Settings > Environment variables, tipo "Secret"):
//   MAKE_WEBHOOK_URL  URL NUEVA del webhook de Make (la actual está expuesta en el repo público: rótala)
//   TURNSTILE_SECRET  (opcional) secreto de Cloudflare Turnstile
interface Env { MAKE_WEBHOOK_URL: string; TURNSTILE_SECRET?: string }
type Contexto = { request: Request; env: Env };
const ORIGENES = new Set(["newsletter", "contacto", "agenda", "recurso", ]);
const json = (b: unknown, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { "content-type": "application/json" } });

export const onRequestPost = async ({ request, env }: Contexto): Promise<Response> => {
  let data: Record<string, unknown>;
  try {
    const ct = request.headers.get("content-type") ?? "";
    data = ct.includes("json") ? await request.json() : Object.fromEntries(await request.formData());
  } catch { return json({ error: "formato" }, 400); }

  if (String(data.web ?? "").trim() !== "") return json({ ok: true }); // honeypot
  const origen = String(data.origen ?? "");
  if (!ORIGENES.has(origen)) return json({ error: "origen" }, 400);
  const correo = String(data.correo ?? "").trim().slice(0, 200);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo)) return json({ error: "correo" }, 400);

  if (env.TURNSTILE_SECRET) {
    const v = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
      method: "POST",
      body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: String(data["cf-turnstile-response"] ?? ""), remoteip: request.headers.get("CF-Connecting-IP") ?? "" }),
    });
    if (!((await v.json()) as { success: boolean }).success) return json({ error: "captcha" }, 403);
  }
  if (!env.MAKE_WEBHOOK_URL) return json({ error: "config" }, 500);

  // Solo reenviamos campos de texto cortos; nada de adjuntos ni claves arbitrarias largas.
  const limpio: Record<string, string> = {};
  for (const [k, v] of Object.entries(data)) {
    if (k === "web" || k.startsWith("cf-")) continue;
    limpio[k.slice(0, 40)] = (Array.isArray(v) ? v.join(", ") : String(v)).slice(0, 1500);
  }
  const r = await fetch(env.MAKE_WEBHOOK_URL, {
    method: "POST", headers: { "content-type": "application/json" },
    body: JSON.stringify({ ...limpio, correo, origen, fecha: new Date().toISOString() }),
  });
  return r.ok ? json({ ok: true }) : json({ error: "upstream" }, 502);
};
