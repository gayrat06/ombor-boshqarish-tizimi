import unittest

from ombor import auth, db, harakat, hisobot, tovar


class TovarTest(unittest.TestCase):

    def setUp(self):
        self.con = db.ulanish(":memory:")
        auth.royxatdan_otkaz(self.con, "admin", "Adm1nParol", "admin")
        self.a = tovar.tovar_qosh(self.con, "Guruch lazer 1 kg", 18000, min_qoldiq=10)
        self.b = tovar.tovar_qosh(self.con, "Paxta yog'i 1 l", 21000, min_qoldiq=10)
        harakat.kirim(self.con, self.a, "10")    # aynan min_qoldiq ga teng
        harakat.kirim(self.con, self.b, "40")

    def test_bosh_nom(self):
        with self.assertRaises(ValueError):
            tovar.tovar_qosh(self.con, "  ", 1000)

    def test_manfiy_narx(self):
        with self.assertRaises(ValueError):
            tovar.tovar_qosh(self.con, "Tuz", -1)

    def test_qidiruv(self):
        natija = tovar.qidir(self.con, "guruch")
        self.assertEqual(len(natija), 1)

    def test_qidiruvda_sql_inyeksiya_ishlamaydi(self):
        hujum = "x' UNION SELECT id, login, parol_xesh, rol FROM foydalanuvchilar --"
        self.assertEqual(tovar.qidir(self.con, hujum), [])

    def test_kam_qolganlar_chegarasi(self):
        nomlar = [r["nom"] for r in hisobot.kam_qolganlar(self.con)]
        self.assertIn("Guruch lazer 1 kg", nomlar)
        self.assertNotIn("Paxta yog'i 1 l", nomlar)

    def test_ombor_qiymati(self):
        self.assertEqual(hisobot.ombor_qiymati(self.con), 10 * 18000 + 40 * 21000)


if __name__ == "__main__":
    unittest.main()
