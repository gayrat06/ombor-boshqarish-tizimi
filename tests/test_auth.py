import datetime as dt
import unittest

from ombor import auth, db


class AuthTest(unittest.TestCase):

    def setUp(self):
        self.con = db.ulanish(":memory:")
        auth.royxatdan_otkaz(self.con, "omborchi1", "Ombor2026x", "omborchi")

    def test_parol_ochiq_saqlanmaydi(self):
        xesh = self.con.execute("SELECT parol_xesh FROM foydalanuvchilar").fetchone()[0]
        self.assertNotIn(b"Ombor2026x", xesh)
        self.assertTrue(xesh.startswith(b"$2b$12$"))

    def test_togri_kirish(self):
        self.assertEqual(auth.kirish(self.con, "omborchi1", "Ombor2026x"), "omborchi")

    def test_notogri_parol(self):
        self.assertIsNone(auth.kirish(self.con, "omborchi1", "notogri123"))

    def test_besh_xatodan_keyin_blok(self):
        t = dt.datetime(2026, 12, 1, 10, 0)
        for _ in range(5):
            auth.kirish(self.con, "omborchi1", "xato12345", hozir=t)
        with self.assertRaises(PermissionError):
            auth.kirish(self.con, "omborchi1", "Ombor2026x", hozir=t + dt.timedelta(minutes=14))
        rol = auth.kirish(self.con, "omborchi1", "Ombor2026x", hozir=t + dt.timedelta(minutes=16))
        self.assertEqual(rol, "omborchi")

    def test_zaif_parol_qabul_qilinmaydi(self):
        with self.assertRaises(ValueError):
            auth.royxatdan_otkaz(self.con, "x", "12345678")

    def test_rollar(self):
        self.assertTrue(auth.ruxsat_bormi("omborchi", "kirim"))
        self.assertFalse(auth.ruxsat_bormi("sotuvchi", "kirim"))
        self.assertFalse(auth.ruxsat_bormi("mehmon", "hisobot"))


if __name__ == "__main__":
    unittest.main()
