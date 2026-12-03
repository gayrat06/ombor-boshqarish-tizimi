def kam_qolganlar(con):
    """Qoldig'i minimal darajaga yetgan yoki undan kam tovarlar."""
    sql = ("SELECT id, nom, qoldiq, min_qoldiq FROM tovarlar "
           "WHERE qoldiq <= min_qoldiq ORDER BY qoldiq")
    return con.execute(sql).fetchall()


def ombor_qiymati(con):
    """Ombordagi barcha tovarlarning umumiy qiymati (so'm)."""
    r = con.execute("SELECT COALESCE(SUM(narx * qoldiq), 0) FROM tovarlar").fetchone()
    return r[0]


def harakatlar_tarixi(con, tovar_id):
    return con.execute(
        "SELECT turi, miqdor, sana, foydalanuvchi FROM harakatlar "
        "WHERE tovar_id = ? ORDER BY id", (tovar_id,)).fetchall()
