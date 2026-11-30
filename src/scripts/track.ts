// Todo evento hacia GTM pasa por aquí. GTM decide qué hacer con él (GA4, Meta, Google Ads).
export function track(event: string, params: Record<string, unknown> = {}) {
  const w = window as any;
  (w.dataLayer = w.dataLayer || []).push({ event, ...params });
}
