import unittest
from imc import calcular_imc, classificar
from server import processar


class TestIMC(unittest.TestCase):
    def test_calculo(self):
        self.assertAlmostEqual(calcular_imc(70, 1.75), 22.857, places=3)

    def test_faixas(self):
        casos = {18.4: "Magreza", 18.5: "Normal", 24.9: "Normal",
                 25.0: "Sobrepeso", 30: "Sobrepeso", 30.1: "Obesidade"}
        for v, esperado in casos.items():
            self.assertEqual(classificar(v), esperado, v)

    def test_processar(self):
        self.assertEqual(processar("70", "1,75")["classificacao"], "Normal")
        self.assertEqual(processar(70, 175)["imc"], 22.86)

    def test_invalidos(self):
        for p, a in [(0, 1.7), (70, -1), ("x", 1.7), (None, None)]:
            with self.assertRaises(ValueError):
                processar(p, a)


if __name__ == "__main__":
    unittest.main()
