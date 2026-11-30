# Método de Gauss-Seidel

Este programa resolve um sistema linear de quatro equações e quatro incógnitas,
sem bibliotecas externas. Ele atualiza `x1`, depois `x2`, `x3` e `x4`, usando
imediatamente os valores novos já calculados na mesma iteração.

## Como usar

Na raiz do projeto, execute `python gauss_seidel/gauss_seidel.py`. Para testar
outro sistema, abra esse arquivo e troque apenas a matriz `sistema` no final.
Cada linha tem cinco valores: os coeficientes de `x1`, `x2`, `x3`, `x4` e o
resultado da equação. Por exemplo, `[10, 1, 1, 1, 19]` representa
`10*x1 + x2 + x3 + x4 = 19`.

```python
sistema = [
    [10, 1, 1, 1, 19],
    [1, 10, 1, 1, 28],
    [0.001, 0.001, 10, 0.001, 30.007],
    [1, 1, 1, 10, 46],
]
```

A solução aproximada desse exemplo é `(1, 2, 3, 4)`. Na segunda iteração, `x3`
já atinge a precisão exigida; o programa continua até as outras três variáveis
também atingirem essa precisão.

O chute inicial padrão é `[0, 0, 0, 0]`. Para mudar o chute, a tolerância ou o
limite de iterações, altere a chamada no final do arquivo, por exemplo:

```python
resultado = gauss_seidel(sistema, x0=[0, 0, 0, 0], tol_percentual=0.1, max_iter=10000)
```

Em cada iteração, o erro de cada variável é
`100 * abs((valor_novo - valor_anterior) / valor_novo)`. Se ambos os valores são
zero, o erro é `0%`; se apenas o novo valor é zero, o erro é considerado
infinito naquela iteração. O programa só declara convergência quando **todos os
quatro erros** são no máximo `0,1%` (ou a tolerância escolhida).

Se atingir o limite de iterações, a saída destaca `NAO CONVERGIU` e mostra os
últimos valores e erros percentuais. Sistemas com diagonal dominante tendem a
convergir; outros sistemas podem não convergir. A diagonal principal não pode
ter zero nesta implementação.

Para executar os testes na raiz do projeto:
`python -m unittest discover -s gauss_seidel -v`.
