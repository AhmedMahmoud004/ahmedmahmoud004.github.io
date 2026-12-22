// دالة قراءة على Cloudflare Pages: مصدر محتوى اختياري، والموقع الثابت يفضل هو الأساس.
// لو ما فيه قاعدة بيانات مربوطة، بترجع 404 بنعومة والموقع بيكمل عادي.
export async function onRequestGet(context) {
  var db = context.env && context.env.DB;
  var url = new URL(context.request.url);
  var headers = { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'public, max-age=60' };
  if (!db) {
    return new Response(JSON.stringify({ error: 'no-database' }), { status: 404, headers: headers });
  }
  var lang = (url.searchParams.get('lang') || 'ar').slice(0, 8);
  var path = url.searchParams.get('path');
  var q = url.searchParams.get('q');
  try {
    if (q) {
      var rows = await db
        .prepare(
          'SELECT p.lang, p.path, p.title, p.description FROM pages_fts f JOIN pages p ON p.id = f.rowid ' +
            'WHERE pages_fts MATCH ?1 AND p.lang = ?2 ORDER BY rank LIMIT 20'
        )
        .bind(q, lang)
        .all();
      return new Response(JSON.stringify({ lang: lang, query: q, results: rows.results || [] }), { status: 200, headers: headers });
    }
    if (!path) {
      return new Response(JSON.stringify({ error: 'missing-path' }), { status: 400, headers: headers });
    }
    var row = await db
      .prepare('SELECT lang, path, title, description, body_text, updated_at FROM pages WHERE lang = ?1 AND path = ?2')
      .bind(lang, path)
      .first();
    if (!row) {
      return new Response(JSON.stringify({ error: 'not-found' }), { status: 404, headers: headers });
    }
    return new Response(JSON.stringify(row), { status: 200, headers: headers });
  } catch (err) {
    return new Response(JSON.stringify({ error: 'query-failed' }), { status: 503, headers: headers });
  }
}
