"""Encontre zeros de funções reais com o método de Newton."""

import math
import sys
from collections.abc import Callable
from typing import NamedTuple


class ResultadoNewton(NamedTuple):
    raiz: float
    iteracoes: int
    erro_relativo: float


class NaoConvergiuError(RuntimeError):
    """Guarda a última aproximação quando o limite de iterações é atingido."""

    def __init__(self, ultimo_x: float, iteracoes: int, erro_relativo: float):
        self.ultimo_x = ultimo_x
        self.iteracoes = iteracoes
        self.erro_relativo = erro_relativo
        super().__init__(f"Newton não convergiu em {iteracoes} iterações")


def newton(
    f: Callable[[float], float],
    x0: float,
    tol: float = 1e-10,
    max_iter: int = 10000,
) -> ResultadoNewton:
    """Retorne a raiz, o número de iterações e o último erro relativo.

    A derivada é aproximada por diferença central. A convergência exige
    ``abs(f(x)) <= tol`` e erro relativo ``<= tol``. Levanta ValueError se os
    parâmetros ou as avaliações forem inválidos, e NaoConvergiuError se não
    houver convergência em ``max_iter`` passos.
    """
    if not callable(f):
        raise ValueError("f deve ser uma função de uma variável")
    try:
        x = float(x0)
        tolerance = float(tol)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("x0 e tol devem ser números reais") from exc
    if not math.isfinite(x):
        raise ValueError("x0 deve ser finito")
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tol deve ser finita e positiva")
    if isinstance(max_iter, bool) or not isinstance(max_iter, int) or max_iter <= 0:
        raise ValueError("max_iter deve ser um inteiro positivo")

    def avaliar(ponto: float) -> float:
        try:
            valor = float(f(ponto))
        except (ArithmeticError, TypeError, ValueError) as exc:
            raise ValueError(f"não foi possível avaliar f em x={ponto!r}") from exc
        if not math.isfinite(valor):
            raise ValueError(f"f retornou um valor não finito em x={ponto!r}")
        return valor

    erro_relativo = math.inf
    for passo in range(max_iter + 1):
        fx = avaliar(x)
        if abs(fx) <= tolerance and (passo == 0 or erro_relativo <= tolerance):
            return ResultadoNewton(x, passo, 0.0 if passo == 0 else erro_relativo)
        if passo == max_iter:
            break

        # Para diferença central, h ~ eps^(1/3) equilibra arredondamento
        # e erro de truncamento em aritmética de ponto flutuante.
        h = sys.float_info.epsilon ** (1 / 3) * max(1.0, abs(x))
        f_mais = avaliar(x + h)
        f_menos = avaliar(x - h)
        derivada = (f_mais - f_menos) / (2 * h)
        ruido = 8 * sys.float_info.epsilon * max(
            abs(f_mais), abs(f_menos), abs(fx)
        ) / (2 * h)
        if not math.isfinite(derivada) or abs(derivada) <= ruido:
            raise ValueError(f"derivada nula ou imprecisa perto de x={x!r}")

        novo_x = x - fx / derivada
        if not math.isfinite(novo_x):
            raise ValueError("o próximo passo de Newton não é finito")
        if novo_x == x:
            if abs(fx) <= tolerance:
                return ResultadoNewton(x, passo + 1, 0.0)
            raise RuntimeError("Newton estagnou antes de atingir a tolerância")
        erro_relativo = abs(novo_x - x) / abs(novo_x) if novo_x != 0 else abs(novo_x - x)
        x = novo_x

    raise NaoConvergiuError(x, max_iter, erro_relativo)


if __name__ == "__main__":
    f = lambda x: math.atan(x) - x**2  # Troque apenas esta linha para testar outra função.

    try:
        resultado = newton(f, x0=1.0)
        print("Raiz:", resultado.raiz)
        print("Iteracoes:", resultado.iteracoes)
        print("Erro relativo:", resultado.erro_relativo)
    except NaoConvergiuError as erro:
        print("*** NAO CONVERGIU ***")
        print("Ultimo x calculado (nao e raiz confirmada):", erro.ultimo_x)
        print("Iteracoes:", erro.iteracoes)
        print("Erro relativo do ultimo passo:", erro.erro_relativo)
    except (ValueError, RuntimeError) as erro:
        print("Erro:", erro)
