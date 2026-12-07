# Ombor - savdo korxonasi omborini boshqarish tizimi

Kichik savdo korxonasi (do'kon, ulgurji savdo nuqtasi) omboridagi tovarlarni hisobga olish uchun konsol dasturi.

## Imkoniyatlar
- tovarlarni qo'shish, ro'yxatini ko'rish va nomi bo'yicha qidirish;
- kirim (tovar qabul qilish) va chiqim (sotuvga berish);
- kam qolgan tovarlar hisoboti va ombor qiymatini hisoblash;
- foydalanuvchilar va rollar: admin, omborchi, sotuvchi;
- parollar bcrypt bilan xeshlanadi, 5 ta xato urinishdan keyin hisob 15 daqiqaga bloklanadi;
- barcha kirim/chiqim amallari jurnalga yoziladi.

## O'rnatish va ishga tushirish
```
python -m venv .venv
.venv\Scripts\activate        # Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Testlar
```
python -m unittest -v
coverage run --source=ombor -m unittest && coverage report -m
```

## Tuzilma
```
ombor/      asosiy modullar (db, tovar, harakat, hisobot, auth, jurnal)
tests/      unit testlar
config.py   sozlamalar
main.py     konsol interfeysi
```
