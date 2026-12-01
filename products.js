export async function onRequestGet({ env }) {
  try {
    const { results } = await env.DB.prepare('SELECT data FROM products ORDER BY created DESC').all();
    const products = (results || []).map(row => { try { return JSON.parse(row.data); } catch { return null; } }).filter(Boolean);
    return Response.json({ products }, { headers: { 'Cache-Control': 'no-store' } });
  } catch (error) {
    return Response.json({ error: 'دریافت محصولات ناموفق بود.' }, { status: 500 });
  }
}
