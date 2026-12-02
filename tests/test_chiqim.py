"""Oq quti testlari: chiqim_holati() funksiyasining har bir tarmog'i."""
import unittest

from ombor import db, harakat, tovar


class ChiqimHolatiOqQuti(unittest.TestCase):

    def test_yol1_yetarli_emas(self):   # miqdor > qoldiq
        self.assertEqual(harakat.chiqim_holati(5, 6, 2), "YETARLI_EMAS")

    def test_yol2_tugadi(self):         # qoldiq - miqdor == 0
        self.assertEqual(harakat.chiqim_holati(5, 5, 2), "TUGADI")

    def test_yol3_kam_qoldi(self):      # 0 < yangi <= min_qoldiq
        self.assertEqual(harakat.chiqim_holati(10, 8, 2), "KAM_QOLDI")

    def test_yol4_ok(self):             # yangi > min_qoldiq
        self.assertEqual(harakat.chiqim_holati(50, 8, 10), "OK")


class ChiqimBazada(unittest.TestCase):

    def setUp(self):
        self.con = db.ulanish(":memory:")
        self.tid = tovar.tovar_qosh(self.con, "Shakar 1 kg", 14000, min_qoldiq=5)
        harakat.kirim(self.con, self.tid, "20", "omborchi1")

    def test_qoldiq_kamayadi(self):
        harakat.chiqim(self.con, self.tid, "7", "sotuvchi1")
        self.assertEqual(tovar.tovar_ol(self.con, self.tid)["qoldiq"], 13)

    def test_yetarli_bolmasa_rad_etiladi(self):
        with self.assertRaises(ValueError):
            harakat.chiqim(self.con, self.tid, "21")
        self.assertEqual(tovar.tovar_ol(self.con, self.tid)["qoldiq"], 20)

    def test_mavjud_bolmagan_tovar(self):
        with self.assertRaises(LookupError):
            harakat.kirim(self.con, 999, "3")
        with self.assertRaises(LookupError):
            harakat.chiqim(self.con, 999, "3")

    def test_jurnalga_yoziladi(self):
        harakat.chiqim(self.con, self.tid, "2", "sotuvchi1")
        n = self.con.execute("SELECT COUNT(*) FROM jurnal").fetchone()[0]
        self.assertEqual(n, 2)          # bitta kirim + bitta chiqim


if __name__ == "__main__":
    unittest.main()
