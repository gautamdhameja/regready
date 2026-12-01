// Forwards questions to the Python API (src/regready/api.py), so the
// browser only talks to this app.

const API_URL = process.env.REGREADY_API_URL ?? "http://127.0.0.1:8000";

export async function POST(request: Request) {
  const response = await fetch(`${API_URL}/api/ask`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: await request.text(),
  });
  return new Response(response.body, { status: response.status, headers: { "Content-Type": "application/json" } });
}
