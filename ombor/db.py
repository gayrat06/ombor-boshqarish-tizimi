import sqlite3

import config

SXEMA = """
CREATE TABLE IF NOT EXISTS kategoriyalar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS tovarlar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    shtrix_kod TEXT UNIQUE,
    kategoriya_id INTEGER REFERENCES kategoriyalar(id),
    narx REAL NOT NULL CHECK(narx >= 0),
    qoldiq INTEGER NOT NULL DEFAULT 0 CHECK(qoldiq >= 0),
    min_qoldiq INTEGER NOT NULL DEFAULT 10
);
CREATE TABLE IF NOT EXISTS harakatlar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tovar_id INTEGER NOT NULL REFERENCES tovarlar(id),
    turi TEXT NOT NULL CHECK(turi IN ('kirim', 'chiqim')),
    miqdor INTEGER NOT NULL,
    sana TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    foydalanuvchi TEXT
);
CREATE TABLE IF NOT EXISTS foydalanuvchilar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL UNIQUE,
    parol_xesh BLOB NOT NULL,
    rol TEXT NOT NULL CHECK(rol IN ('admin', 'omborchi', 'sotuvchi')),
    xato_urinish INTEGER NOT NULL DEFAULT 0,
    blok_gacha TEXT
);
CREATE TABLE IF NOT EXISTS jurnal(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vaqt TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    foydalanuvchi TEXT,
    amal TEXT NOT NULL,
    tafsilot TEXT
);
"""


def ulanish(fayl=None):
    """Bazaga ulanadi va jadvallar bo'lmasa yaratadi."""
    con = sqlite3.connect(fayl or config.DB_FAYL)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SXEMA)
    return con
