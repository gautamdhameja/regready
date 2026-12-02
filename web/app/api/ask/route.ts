// Forwards questions to the Python API (src/regready/api.py), so the
// browser only talks to this app.

const API_URL = process.env.REGREADY_API_URL ?? "http://127.0.0.1:8000";

export async function POST(request: Request) {
  // Only JSON. Another site can send a plain-text POST here without the
  // browser asking first, but not a JSON one.
  if (request.headers.get("content-type")?.split(";")[0].trim() !== "application/json") {
    return Response.json({ detail: "Send the question as JSON." }, { status: 415 });
  }
  let response: Response;
  try {
    response = await fetch(`${API_URL}/api/ask`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: await request.text(),
    });
  } catch {
    return Response.json({ detail: "Could not reach the API." }, { status: 502 });
  }
  return new Response(response.body, { status: response.status, headers: { "Content-Type": "application/json" } });
}
