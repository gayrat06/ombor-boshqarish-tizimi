# O'zgarishlar tarixi

## [1.0.0] - 2026-12-07
### Tuzatildi
- Tovar qidirishda SQL-in'eksiya zaifligi: so'rov parametrli qilindi (#1).
- Kirim/chiqimda miqdor 0 bo'lsa ham qabul qilinardi, endi 1..10000 oralig'i tekshiriladi.
- Kam qolgan tovarlar hisobotiga qoldig'i aynan minimal darajaga teng tovarlar chiqmasdi.
### Qo'shildi
- 32 ta unit test (qora va oq quti), coverage hisoboti.

## [0.3.0] - 2026-11-30
### Qo'shildi
- Konsol interfeysi (main.py).
- Harakatlar jurnali (jurnal jadvali).

## [0.2.0] - 2026-11-26
### Qo'shildi
- Ro'yxatdan o'tish va kirish, parollarni bcrypt bilan xeshlash.
- 5 ta xato urinishdan keyin hisobni bloklash, rollar bo'yicha huquqlar.
- Kam qolgan tovarlar va ombor qiymati hisobotlari.

## [0.1.0] - 2026-11-21
### Qo'shildi
- Ma'lumotlar bazasi sxemasi, tovarlar bilan ishlash, kirim va chiqim.
