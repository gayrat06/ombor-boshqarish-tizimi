import config
from ombor import jurnal, tovar


def miqdor_tekshir(qiymat):
    """Foydalanuvchi kiritgan miqdorni tekshiradi va butun songa aylantiradi."""
    matn = str(qiymat).strip()
    if not matn:
        raise ValueError("Miqdor kiritilmadi")
    if not matn.lstrip("-").isdigit():
        raise ValueError("Miqdor butun son bo'lishi kerak")
    miqdor = int(matn)
    if miqdor < 1 or miqdor > config.MAX_MIQDOR:
        raise ValueError(f"Miqdor 1 dan {config.MAX_MIQDOR} gacha bo'lishi kerak")
    return miqdor


def kirim(con, tovar_id, miqdor, foydalanuvchi=None):
    miqdor = miqdor_tekshir(miqdor)
    t = tovar.tovar_ol(con, tovar_id)
    if t is None:
        raise LookupError("Tovar topilmadi")
    con.execute("UPDATE tovarlar SET qoldiq = qoldiq + ? WHERE id = ?", (miqdor, tovar_id))
    con.execute("INSERT INTO harakatlar(tovar_id, turi, miqdor, foydalanuvchi) "
                "VALUES(?, 'kirim', ?, ?)", (tovar_id, miqdor, foydalanuvchi))
    con.commit()
    jurnal.yoz(con, foydalanuvchi, "kirim", f"tovar={tovar_id}, miqdor={miqdor}")
    return t["qoldiq"] + miqdor


def chiqim_holati(qoldiq, miqdor, min_qoldiq):
    """Chiqimdan keyin tovar qanday holatda qolishini aniqlaydi."""
    if miqdor > qoldiq:
        return "YETARLI_EMAS"
    yangi = qoldiq - miqdor
    if yangi == 0:
        return "TUGADI"
    if yangi <= min_qoldiq:
        return "KAM_QOLDI"
    return "OK"


def chiqim(con, tovar_id, miqdor, foydalanuvchi=None):
    miqdor = miqdor_tekshir(miqdor)
    t = tovar.tovar_ol(con, tovar_id)
    if t is None:
        raise LookupError("Tovar topilmadi")
    holat = chiqim_holati(t["qoldiq"], miqdor, t["min_qoldiq"])
    if holat == "YETARLI_EMAS":
        raise ValueError(f"Omborda yetarli tovar yo'q (qoldiq: {t['qoldiq']})")
    con.execute("UPDATE tovarlar SET qoldiq = qoldiq - ? WHERE id = ?", (miqdor, tovar_id))
    con.execute("INSERT INTO harakatlar(tovar_id, turi, miqdor, foydalanuvchi) "
                "VALUES(?, 'chiqim', ?, ?)", (tovar_id, miqdor, foydalanuvchi))
    con.commit()
    jurnal.yoz(con, foydalanuvchi, "chiqim", f"tovar={tovar_id}, miqdor={miqdor}")
    return holat
