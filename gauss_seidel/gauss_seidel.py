"""Resolva um sistema linear 4x4 pelo método de Gauss-Seidel."""

import math
from collections.abc import Sequence
from typing import NamedTuple


class ResultadoGaussSeidel(NamedTuple):
    valores: tuple[float, float, float, float]
    iteracoes: int
    erros_percentuais: tuple[float, float, float, float]


class NaoConvergiuError(RuntimeError):
    """Guarda os últimos valores quando o limite de iterações é atingido."""

    def __init__(
        self,
        valores: tuple[float, float, float, float],
        iteracoes: int,
        erros_percentuais: tuple[float, float, float, float],
    ):
        self.valores = valores
        self.iteracoes = iteracoes
        self.erros_percentuais = erros_percentuais
        super().__init__(f"Gauss-Seidel não convergiu em {iteracoes} iterações")


def gauss_seidel(
    sistema: Sequence[Sequence[float]],
    x0: Sequence[float] | None = None,
    tol_percentual: float = 0.1,
    max_iter: int = 10000,
) -> ResultadoGaussSeidel:
    """Resolva uma matriz aumentada 4x5 até os quatro erros ficarem abaixo da tolerância."""
    try:
        linhas = [tuple(float(valor) for valor in linha) for linha in sistema]
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("sistema deve ser uma matriz numérica 4x5") from exc
    if len(linhas) != 4 or any(len(linha) != 5 for linha in linhas):
        raise ValueError("sistema deve ter 4 linhas e 5 valores por linha")
    if any(not math.isfinite(valor) for linha in linhas for valor in linha):
        raise ValueError("todos os valores do sistema devem ser finitos")
    if any(linhas[i][i] == 0 for i in range(4)):
        raise ValueError("a diagonal principal não pode conter zero")

    try:
        x = [0.0] * 4 if x0 is None else [float(valor) for valor in x0]
        tolerancia = float(tol_percentual)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("x0 e tol_percentual devem conter números reais") from exc
    if len(x) != 4 or any(not math.isfinite(valor) for valor in x):
        raise ValueError("x0 deve ter 4 valores finitos")
    if not math.isfinite(tolerancia) or tolerancia <= 0:
        raise ValueError("tol_percentual deve ser finita e positiva")
    if isinstance(max_iter, bool) or not isinstance(max_iter, int) or max_iter <= 0:
        raise ValueError("max_iter deve ser um inteiro positivo")

    for iteracao in range(1, max_iter + 1):
        anterior = x.copy()
        erros = []

        for i, linha in enumerate(linhas):
            soma = sum(linha[j] * x[j] for j in range(4) if j != i)
            novo = (linha[4] - soma) / linha[i]
            if not math.isfinite(novo):
                raise ValueError("a iteração produziu um valor não finito")
            x[i] = novo

            if novo == 0:
                erro = 0.0 if anterior[i] == 0 else math.inf
            else:
                erro = 100 * abs((novo - anterior[i]) / novo)
            erros.append(erro)

        if all(erro <= tolerancia for erro in erros):
            return ResultadoGaussSeidel(tuple(x), iteracao, tuple(erros))

    raise NaoConvergiuError(tuple(x), max_iter, tuple(erros))


def mostrar_valores(valores: Sequence[float], erros: Sequence[float]) -> None:
    for i, (valor, erro) in enumerate(zip(valores, erros), start=1):
        print(f"x{i} = {valor} | erro relativo = {erro}%")


if __name__ == "__main__":
    # Para testar outro sistema, troque somente os valores desta matriz.
    # Em cada linha: coeficientes de x1, x2, x3, x4 e resultado da equação.
    sistema = [
        [10, 1, 1, 1, 19],
        [1, 10, 1, 1, 28],
        [0.001, 0.001, 10, 0.001, 30.007],
        [1, 1, 1, 10, 46],
    ]

    try:
        resultado = gauss_seidel(sistema)
        print("*** CONVERGIU ***")
        mostrar_valores(resultado.valores, resultado.erros_percentuais)
        print("Iteracoes:", resultado.iteracoes)
    except NaoConvergiuError as erro:
        print("*** NAO CONVERGIU ***")
        print("Ultimos valores calculados (solucao nao confirmada):")
        mostrar_valores(erro.valores, erro.erros_percentuais)
        print("Iteracoes:", erro.iteracoes)
    except ValueError as erro:
        print("Erro:", erro)
