-- مخطط D1: مصدر محتوى للقراءة فقط، نسخة مطابقة للبناء الثابت.
CREATE TABLE IF NOT EXISTS pages (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  lang        TEXT NOT NULL,
  path        TEXT NOT NULL,
  title       TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  body_text   TEXT NOT NULL DEFAULT '',
  updated_at  TEXT NOT NULL,
  UNIQUE (lang, path)
);

CREATE VIRTUAL TABLE IF NOT EXISTS pages_fts USING fts5(
  title, description, body_text, content='pages', content_rowid='id', tokenize='unicode61'
);

CREATE TRIGGER IF NOT EXISTS pages_ai AFTER INSERT ON pages BEGIN
  INSERT INTO pages_fts(rowid, title, description, body_text)
  VALUES (new.id, new.title, new.description, new.body_text);
END;

CREATE TRIGGER IF NOT EXISTS pages_ad AFTER DELETE ON pages BEGIN
  INSERT INTO pages_fts(pages_fts, rowid, title, description, body_text)
  VALUES ('delete', old.id, old.title, old.description, old.body_text);
END;

CREATE TRIGGER IF NOT EXISTS pages_au AFTER UPDATE ON pages BEGIN
  INSERT INTO pages_fts(pages_fts, rowid, title, description, body_text)
  VALUES ('delete', old.id, old.title, old.description, old.body_text);
  INSERT INTO pages_fts(rowid, title, description, body_text)
  VALUES (new.id, new.title, new.description, new.body_text);
END;

CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
