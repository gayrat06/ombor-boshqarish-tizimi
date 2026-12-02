"""Qora quti testlari: kirim/chiqim oynasidagi "Miqdor" maydoni.

Ekvivalent sinflar: [1..10000] - to'g'ri, <1 va >10000 - noto'g'ri,
son bo'lmagan matn, kasr son, bo'sh qiymat - noto'g'ri.
"""
import unittest

from ombor.harakat import miqdor_tekshir


class MiqdorQoraQuti(unittest.TestCase):

    def xato_bolsin(self, qiymat):
        with self.assertRaises(ValueError):
            miqdor_tekshir(qiymat)

    def test_tc01_nol(self):            # chegara: min - 1
        self.xato_bolsin("0")

    def test_tc02_bir(self):            # chegara: min
        self.assertEqual(miqdor_tekshir("1"), 1)

    def test_tc03_ikki(self):           # chegara: min + 1
        self.assertEqual(miqdor_tekshir("2"), 2)

    def test_tc04_orta_qiymat(self):    # to'g'ri sinf
        self.assertEqual(miqdor_tekshir("250"), 250)

    def test_tc05_max_minus_bir(self):  # chegara: max - 1
        self.assertEqual(miqdor_tekshir("9999"), 9999)

    def test_tc06_max(self):            # chegara: max
        self.assertEqual(miqdor_tekshir("10000"), 10000)

    def test_tc07_max_plus_bir(self):   # chegara: max + 1
        self.xato_bolsin("10001")

    def test_tc08_manfiy(self):         # noto'g'ri sinf: < 1
        self.xato_bolsin("-5")

    def test_tc09_harf(self):           # noto'g'ri sinf: son emas
        self.xato_bolsin("abc")

    def test_tc10_kasr(self):           # noto'g'ri sinf: kasr son
        self.xato_bolsin("2.5")

    def test_tc11_bosh(self):           # noto'g'ri sinf: bo'sh
        self.xato_bolsin("   ")

    def test_tc12_boshliq_bilan(self):  # to'g'ri sinf, atrofida bo'shliq
        self.assertEqual(miqdor_tekshir(" 40 "), 40)


if __name__ == "__main__":
    unittest.main()
