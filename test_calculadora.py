import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from calculadora import calcular, main


class PruebasCalcular(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(calcular("1", 2, 3), 5)

    def test_resta_con_resultado_negativo(self):
        self.assertEqual(calcular("2", 2, 5), -3)

    def test_multiplicacion(self):
        self.assertEqual(calcular("3", -4, 2.5), -10)

    def test_division(self):
        self.assertEqual(calcular("4", 7, 2), 3.5)

    def test_decimales(self):
        self.assertAlmostEqual(calcular("1", 0.1, 0.2), 0.3)

    def test_division_por_cero(self):
        with self.assertRaises(ZeroDivisionError):
            calcular("4", 1, 0)

    def test_operacion_desconocida(self):
        with self.assertRaises(ValueError):
            calcular("9", 1, 2)


class PruebasMenu(unittest.TestCase):
    def ejecutar(self, *respuestas):
        """Simula lo que escribe una persona y devuelve lo que ve."""
        salida = io.StringIO()
        with patch("builtins.input", side_effect=respuestas):
            with redirect_stdout(salida):
                main()
        return salida.getvalue()

    def test_muestra_el_resultado(self):
        self.assertIn("Resultado: 5\n", self.ejecutar("1", "2", "3", "5"))

    def test_muestra_completos_los_numeros_grandes(self):
        salida = self.ejecutar("1", "1234567", "1", "5")
        self.assertIn("Resultado: 1234568\n", salida)

    def test_muestra_los_decimales_sin_ruido(self):
        self.assertIn("Resultado: 0.3\n", self.ejecutar("1", "0.1", "0.2", "5"))

    def test_salir(self):
        self.assertIn("Hasta luego.", self.ejecutar("5"))

    def test_opcion_invalida_vuelve_al_menu(self):
        salida = self.ejecutar("8", "5")
        self.assertIn("Elige una opción del 1 al 5.", salida)
        self.assertIn("Hasta luego.", salida)

    def test_texto_en_lugar_de_numero_no_cierra_el_programa(self):
        salida = self.ejecutar("1", "hola", "5")
        self.assertIn("Entrada no válida", salida)
        self.assertIn("Hasta luego.", salida)

    def test_division_por_cero_no_cierra_el_programa(self):
        salida = self.ejecutar("4", "1", "0", "5")
        self.assertIn("No se puede dividir entre cero.", salida)
        self.assertIn("Hasta luego.", salida)


if __name__ == "__main__":
    unittest.main()
