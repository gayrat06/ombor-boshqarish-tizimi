import bcrypt

HUQUQLAR = {
    "admin": {"tovar_qosh", "kirim", "chiqim", "hisobot", "foydalanuvchi_qosh"},
    "omborchi": {"tovar_qosh", "kirim", "chiqim", "hisobot"},
    "sotuvchi": {"chiqim", "qidiruv"},
}


def parol_kuchlimi(parol):
    if len(parol) < 8 or len(parol) > 64:
        return False
    if not any(c.isdigit() for c in parol):
        return False
    return any(c.isalpha() for c in parol)


def royxatdan_otkaz(con, login, parol, rol="sotuvchi"):
    if rol not in HUQUQLAR:
        raise ValueError("Noma'lum rol")
    if not parol_kuchlimi(parol):
        raise ValueError("Parol kamida 8 belgi, harf va raqamdan iborat bo'lishi kerak")
    xesh = bcrypt.hashpw(parol.encode(), bcrypt.gensalt(rounds=12))
    con.execute("INSERT INTO foydalanuvchilar(login, parol_xesh, rol) VALUES(?, ?, ?)",
                (login, xesh, rol))
    con.commit()


def kirish(con, login, parol):
    """Muvaffaqiyatli bo'lsa rolni, aks holda None qaytaradi."""
    f = con.execute("SELECT * FROM foydalanuvchilar WHERE login = ?", (login,)).fetchone()
    if f is None:
        return None
    if bcrypt.checkpw(parol.encode(), f["parol_xesh"]):
        return f["rol"]
    return None


def ruxsat_bormi(rol, amal):
    return amal in HUQUQLAR.get(rol, set())
