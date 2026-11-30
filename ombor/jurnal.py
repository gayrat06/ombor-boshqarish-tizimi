def yoz(con, foydalanuvchi, amal, tafsilot=""):
    """Har bir muhim amal jurnalga yoziladi (keyin tonib bo'lmasligi uchun)."""
    con.execute("INSERT INTO jurnal(foydalanuvchi, amal, tafsilot) VALUES(?, ?, ?)",
                (foydalanuvchi, amal, tafsilot))
    con.commit()


def oxirgilar(con, n=20):
    return con.execute("SELECT vaqt, foydalanuvchi, amal, tafsilot FROM jurnal "
                       "ORDER BY id DESC LIMIT ?", (n,)).fetchall()
