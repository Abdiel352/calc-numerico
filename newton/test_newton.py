import math
import unittest

from newton import NaoConvergiuError, newton


class NewtonTests(unittest.TestCase):
    def test_polinomio(self):
        resultado = newton(lambda x: x**2 - 2, 1.0)
        self.assertAlmostEqual(resultado.raiz, math.sqrt(2), places=9)
        self.assertGreater(resultado.iteracoes, 0)
        self.assertLessEqual(resultado.erro_relativo, 1e-10)

    def test_funcao_nao_polinomial(self):
        resultado = newton(lambda x: math.cos(x) - x, 1.0)
        self.assertLessEqual(abs(math.cos(resultado.raiz) - resultado.raiz), 1e-10)

    def test_erro_relativo_tambem_controla_parada(self):
        resultado = newton(lambda x: x**2 - 2, 1.0, tol=0.3)
        self.assertEqual(resultado.iteracoes, 2)
        self.assertAlmostEqual(resultado.erro_relativo, abs(resultado.raiz - 1.5) / abs(resultado.raiz))

    def test_chute_ja_e_raiz(self):
        resultado = newton(lambda x: x, 0.0)
        self.assertEqual(resultado.iteracoes, 0)
        self.assertEqual(resultado.erro_relativo, 0.0)

    def test_derivada_nula(self):
        with self.assertRaisesRegex(ValueError, "derivada nula ou imprecisa"):
            newton(lambda x: x**2 - 1, 0.0)

    def test_fora_do_dominio(self):
        with self.assertRaisesRegex(ValueError, "avaliar f"):
            newton(math.log, 0.0)

    def test_limite_de_iteracoes(self):
        with self.assertRaises(NaoConvergiuError) as contexto:
            newton(lambda x: x**2 - 2, 1.0, max_iter=1)
        erro = contexto.exception
        self.assertEqual(erro.iteracoes, 1)
        self.assertAlmostEqual(erro.ultimo_x, 1.5)
        self.assertAlmostEqual(erro.erro_relativo, 1 / 3)
        self.assertIn("não convergiu", str(erro))


if __name__ == "__main__":
    unittest.main()
