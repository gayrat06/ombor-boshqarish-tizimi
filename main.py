"""Ombor tizimining konsol interfeysi."""
import getpass

from ombor import auth, db, harakat, hisobot, tovar

MENYU = """
1. Tovarlar ro'yxati      5. Kam qolgan tovarlar
2. Tovar qidirish         6. Ombor qiymati
3. Kirim                  7. Yangi tovar qo'shish
4. Chiqim                 0. Chiqish
"""

AMALLAR = {"3": "kirim", "4": "chiqim", "5": "hisobot", "6": "hisobot", "7": "tovar_qosh"}


def jadval(qatorlar):
    for q in qatorlar:
        print("  ", " | ".join(str(x) for x in tuple(q)))


def main():
    con = db.ulanish()
    login = input("Login: ")
    try:
        rol = auth.kirish(con, login, getpass.getpass("Parol: "))
    except PermissionError as e:
        print(e)
        return
    if rol is None:
        print("Login yoki parol noto'g'ri")
        return
    print(f"Xush kelibsiz, {login} ({rol})")
    while True:
        print(MENYU)
        tanlov = input("> ").strip()
        if tanlov == "0":
            break
        if tanlov in AMALLAR and not auth.ruxsat_bormi(rol, AMALLAR[tanlov]):
            print("Bu amal uchun huquqingiz yo'q")
            continue
        try:
            if tanlov == "1":
                jadval(tovar.tovarlar_royxati(con))
            elif tanlov == "2":
                jadval(tovar.qidir(con, input("Nomi: ")))
            elif tanlov == "3":
                qoldiq = harakat.kirim(con, int(input("Tovar ID: ")), input("Miqdor: "), login)
                print("Qabul qilindi. Yangi qoldiq:", qoldiq)
            elif tanlov == "4":
                holat = harakat.chiqim(con, int(input("Tovar ID: ")), input("Miqdor: "), login)
                print("Chiqim bajarildi:", holat)
            elif tanlov == "5":
                jadval(hisobot.kam_qolganlar(con))
            elif tanlov == "6":
                print(f"Ombor qiymati: {hisobot.ombor_qiymati(con):,.0f} so'm")
            elif tanlov == "7":
                tid = tovar.tovar_qosh(con, input("Nomi: "), float(input("Narxi: ")))
                print("Tovar qo'shildi, ID =", tid)
        except (ValueError, LookupError) as e:
            print("Xato:", e)


if __name__ == "__main__":
    main()
