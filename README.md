# Cálculo Numérico

Implementações em Python de métodos numéricos para encontrar raízes e resolver
sistemas lineares. Cada método fica em sua própria pasta, com um programa para
experimentar, testes unitários e instruções detalhadas.

## Requisitos

- Python 3.10 ou mais recente.
- Nenhuma biblioteca externa é necessária.

Execute os comandos abaixo na pasta raiz do projeto.

## Métodos

| Método | O que resolve | Como experimentar |
| --- | --- | --- |
| [Newton](newton/README.md) | Raiz de uma função real de uma variável; a derivada é aproximada numericamente. | Troque a linha `f = lambda x: ...` em `newton/newton.py` e execute `python newton/newton.py`. |
| [Gauss-Seidel](gauss_seidel/README.md) | Sistema linear 4×4; usa o erro relativo percentual das quatro variáveis. | Troque a matriz aumentada `sistema` em `gauss_seidel/gauss_seidel.py` e execute `python gauss_seidel/gauss_seidel.py`. |

Os READMEs de cada pasta explicam o formato da entrada, o chute inicial, a
precisão e os casos em que o método pode não convergir.

## Testes

```powershell
python -m unittest discover -s newton -v
python -m unittest discover -s gauss_seidel -v
```
