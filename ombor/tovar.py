import config


def tovar_qosh(con, nom, narx, shtrix_kod=None, kategoriya_id=None,
               min_qoldiq=config.MIN_QOLDIQ_STANDART):
    nom = (nom or "").strip()
    if not nom:
        raise ValueError("Tovar nomi bo'sh bo'lmasligi kerak")
    if narx < 0:
        raise ValueError("Narx manfiy bo'lishi mumkin emas")
    cur = con.execute(
        "INSERT INTO tovarlar(nom, shtrix_kod, kategoriya_id, narx, min_qoldiq) "
        "VALUES(?, ?, ?, ?, ?)",
        (nom, shtrix_kod, kategoriya_id, narx, min_qoldiq))
    con.commit()
    return cur.lastrowid


def tovar_ol(con, tovar_id):
    return con.execute("SELECT * FROM tovarlar WHERE id = ?", (tovar_id,)).fetchone()


def tovarlar_royxati(con):
    return con.execute("SELECT id, nom, narx, qoldiq FROM tovarlar ORDER BY nom").fetchall()


def qidir(con, matn):
    """Tovarni nomi bo'yicha qidiradi (parametrli so'rov)."""
    sql = "SELECT id, nom, narx, qoldiq FROM tovarlar WHERE nom LIKE ?"
    return con.execute(sql, (f"%{matn}%",)).fetchall()
