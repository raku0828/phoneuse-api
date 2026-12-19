// Minimal PhoneUse Public API sample (Node.js 18+ / browser)
// PHONEUSE_API_KEY=puk_... PHONEUSE_DEVICE_ID=dev_... node example.js
const BASE = process.env.PHONEUSE_BASE || "https://phoneuse-relay.pages.dev";
const KEY = process.env.PHONEUSE_API_KEY;
const DEVICE = process.env.PHONEUSE_DEVICE_ID;
if (!KEY || !DEVICE) { console.error("Set the environment variables"); process.exit(1); }

async function call(method, path, body) {
  const res = await fetch(BASE + path, {
    method,
    headers: { authorization: `Bearer ${KEY}`, "content-type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json();
  if (!res.ok && res.status !== 202) throw new Error(`${res.status}: ${JSON.stringify(data)}`);
  return data;
}

console.log(await call("GET", "/api/v1/me"));
console.log(await call("POST", `/api/v1/devices/${DEVICE}/execute`,
  { method: "GET", path: "/health" }));
