import math
import unittest

from gauss_seidel import NaoConvergiuError, gauss_seidel


SISTEMA = [
    [10, 1, 1, 1, 19],
    [1, 10, 1, 1, 28],
    [0.001, 0.001, 10, 0.001, 30.007],
    [1, 1, 1, 10, 46],
]


class GaussSeidelTests(unittest.TestCase):
    def test_converge_quando_todas_as_variaveis_atingem_a_precisao(self):
        resultado = gauss_seidel(SISTEMA)
        self.assertEqual(resultado.iteracoes, 5)
        for valor, esperado in zip(resultado.valores, (1, 2, 3, 4)):
            self.assertAlmostEqual(valor, esperado, places=4)
        self.assertTrue(all(erro <= 0.1 for erro in resultado.erros_percentuais))

    def test_x3_atinge_a_precisao_antes_das_outras(self):
        with self.assertRaises(NaoConvergiuError) as contexto:
            gauss_seidel(SISTEMA, max_iter=2)
        erro = contexto.exception
        self.assertEqual(erro.iteracoes, 2)
        self.assertLessEqual(erro.erros_percentuais[2], 0.1)
        self.assertGreater(erro.erros_percentuais[0], 0.1)
        self.assertGreater(erro.erros_percentuais[1], 0.1)
        self.assertGreater(erro.erros_percentuais[3], 0.1)
        self.assertAlmostEqual(erro.valores[2], 3, places=4)

    def test_zero_no_novo_valor_nao_divide_por_zero(self):
        sistema = [
            [1, 0, 0, 0, 0],
            [0, 1, 0, 0, 2],
            [0, 0, 1, 0, 3],
            [0, 0, 0, 1, 4],
        ]
        resultado = gauss_seidel(sistema, x0=[1, 0, 0, 0])
        self.assertEqual(resultado.valores, (0, 2, 3, 4))
        self.assertEqual(resultado.erros_percentuais, (0, 0, 0, 0))
        self.assertEqual(resultado.iteracoes, 2)

    def test_rejeita_formato_e_valores_invalidos(self):
        with self.assertRaisesRegex(ValueError, "4 linhas"):
            gauss_seidel([[1, 2]])
        with self.assertRaisesRegex(ValueError, "finitos"):
            gauss_seidel([[math.inf, *linha[1:]] if i == 0 else linha for i, linha in enumerate(SISTEMA)])
        with self.assertRaisesRegex(ValueError, "4 valores"):
            gauss_seidel(SISTEMA, x0=[0, 0, 0])

    def test_rejeita_diagonal_zero(self):
        sistema = [linha.copy() for linha in SISTEMA]
        sistema[0][0] = 0
        with self.assertRaisesRegex(ValueError, "diagonal principal"):
            gauss_seidel(sistema)


if __name__ == "__main__":
    unittest.main()
