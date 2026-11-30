# Método de Newton

O módulo `newton.py` encontra uma raiz aproximada de uma função real de uma
variável. Ele recebe uma função Python e um chute inicial. A derivada é
aproximada numericamente por diferença central, sem bibliotecas externas.

## Como usar

Na pasta raiz do projeto, execute `python newton/newton.py`. Para experimentar
outra função, abra `newton/newton.py` e troque a linha `f = lambda x: ...` no
final do arquivo. O chute inicial está na linha `newton(f, x0=...)`; altere
`x0` se a função precisar de outro ponto de partida.

Você também pode entrar na pasta com `cd newton` e executar `python newton.py`.

### Como escrever outra função

Na linha `f = lambda x: ...`, escreva a expressão matemática depois dos dois
pontos. Por exemplo, para encontrar uma raiz de `x² - 2`, use:

```python
f = lambda x: x**2 - 2
```

`x` é a variável da função. Use `**` para potência (`x**2` significa `x²`);
em Python, `^` não representa potência. O arquivo já contém `import math`,
então você pode usar diretamente as funções e constantes abaixo:

| Matemática | Em Python |
| --- | --- |
| sen(x) | `math.sin(x)` |
| cos(x) | `math.cos(x)` |
| e elevado a x | `math.exp(x)` |
| Número de Euler (e) | `math.e` |
| ln(x) | `math.log(x)` |
| Raiz quadrada de x | `math.sqrt(x)` |
| Pi | `math.pi` |

`math.sin` e `math.cos` recebem o ângulo em **radianos**.

Exemplos para colocar **um por vez** na linha `f = ...`:

```python
f = lambda x: math.sin(x) - 0.5  # seno; tente x0=0.5
f = lambda x: math.exp(x) - 2    # e elevado a x; tente x0=0.5
f = lambda x: x - math.e         # número de Euler; tente x0=0.5
f = lambda x: math.log(x) - 1   # logaritmo natural; tente x0=2.0
```

Depois de escolher uma linha, execute `python newton/newton.py` novamente.
Para `math.log(x)` e `math.sqrt(x)`, escolha um `x0` dentro do domínio da função;
o método também avalia pontos próximos de `x0` para aproximar a derivada.

Para chamar o método a partir de outro código na pasta `newton`:

```python
from newton import newton

resultado = newton(lambda x: x**2 - 2, x0=1.0)
print(resultado.raiz)           # aproximadamente 1.41421356237
print(resultado.iteracoes)      # quantidade de passos de Newton
print(resultado.erro_relativo)  # erro relativo do último passo
```

A assinatura é `newton(f, x0, tol=1e-10, max_iter=10000)`. O resultado contém
`raiz`, `iteracoes` e `erro_relativo`. O erro relativo é
`abs(x_novo - x_anterior) / abs(x_novo)`; quando `x_novo` é zero, usa-se a
diferença absoluta. Se o chute inicial já é raiz, o erro reportado é zero.
A função para quando `abs(f(x)) <= tol` e o erro relativo também é `<= tol`.
Um chute próximo da raiz
costuma ajudar. O algoritmo informa erros por `ValueError` quando não consegue
avaliar a função ou estimar a derivada, e por `RuntimeError` quando atinge o
limite de iterações.

Ao atingir o limite, `newton()` levanta `NaoConvergiuError`, uma subclasse de
`RuntimeError`, com os atributos `ultimo_x`, `iteracoes` e `erro_relativo`.
Executando o script, esses valores aparecem sob o aviso
`*** NAO CONVERGIU ***`. O último `x` é apenas uma aproximação, não uma raiz
confirmada.

"Qualquer função" aqui significa qualquer função Python de uma variável que
retorne um número real finito nos pontos avaliados, inclusive nos dois pontos
próximos usados para estimar a derivada. A função precisa ser diferenciável
perto da raiz; o método não garante convergência para todo chute inicial.

Para executar os testes na pasta raiz: `python -m unittest discover -s newton -v`.
