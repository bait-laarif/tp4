import math
import unittest

from exercice1 import Chien, Chat, Vache, Robot
from exercice2 import Forme, Cercle, Rectangle, Carre, Triangle


class TestAnimaux(unittest.TestCase):
    def test_parler(self):
        self.assertEqual(Chien().parler(), "Ouaf !")
        self.assertEqual(Chat().parler(), "Miaou !")
        self.assertEqual(Vache().parler(), "Meuh !")

    def test_duck_typing(self):
        self.assertEqual(Robot().parler(), "Bip boup !")


class TestFormes(unittest.TestCase):
    def test_aires(self):
        self.assertAlmostEqual(Cercle(3).aire(), math.pi * 9)
        self.assertEqual(Rectangle(4, 5).aire(), 20)
        self.assertEqual(Triangle(6, 2).aire(), 6)
        self.assertEqual(Carre(3).aire(), 9)

    def test_classe_abstraite(self):
        with self.assertRaises(TypeError):
            Forme()

    def test_str(self):
        self.assertEqual(str(Rectangle(4, 5)), "Rectangle – aire : 20.00")


if __name__ == "__main__":
    unittest.main()
    