// Test der Ländersperre (functions/_middleware.js) lokal: node scripts/test_middleware.mjs
import { onRequest } from "../functions/_middleware.js";

const next = async () => new Response("ok", { status: 200 });
const call = (country) => onRequest({ request: { cf: country === undefined ? undefined : { country } }, next });

const cases = [
  ["DE", 200], ["CH", 200], ["US", 200], ["CA", 200], ["FR", 200], ["AT", 200], ["SE", 200],
  ["GB", 403], ["RU", 403], ["CN", 403], ["NO", 403], ["XX", 403], ["T1", 403], [undefined, 403], ["", 403],
];
let failed = 0;
for (const [country, want] of cases) {
  const res = await call(country);
  const ok = res.status === want;
  if (!ok) failed++;
  console.log(`${ok ? "OK  " : "FAIL"} ${String(country).padEnd(9)} -> ${res.status} (erwartet ${want})`);
}
const blocked = await call("RU");
for (const h of ["Content-Security-Policy", "X-Content-Type-Options", "Cache-Control", "Strict-Transport-Security", "X-Robots-Tag"]) {
  if (!blocked.headers.get(h)) { failed++; console.log(`FAIL Header fehlt: ${h}`); }
}
if (failed) { console.error(`${failed} Fehler`); process.exit(1); }
console.log("Ländersperre: alle Tests bestanden");
