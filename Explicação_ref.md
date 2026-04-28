# Explicação Linha por Linha - Refatoração.py

Este script calcula estatísticas básicas de uma lista de números: total, média, valor máximo e valor mínimo.

## Definição da Função

```python
def c(l):
```
- Define uma função chamada `c` que recebe um parâmetro `l` (uma lista de números).
- **Nota**: O nome `c` não é descritivo; seria melhor chamar de `calculate_stats` ou similar.

## Inicialização da Variável de Total

```python
    t=0
```
- Inicializa a variável `t` com 0. Esta variável será usada para acumular a soma de todos os elementos da lista.

## Primeiro Loop - Calcular o Total

```python
    for i in range(len(l)):
```
- Inicia um loop que itera por cada índice da lista `l`, de 0 até `len(l)-1`.
- `len(l)` retorna o número de elementos na lista.

```python
        t=t+l[i]
```
- Em cada iteração, adiciona o elemento atual `l[i]` ao total acumulado `t`.
- Após o loop, `t` contém a soma de todos os elementos.

## Cálculo da Média

```python
    m=t/len(l)
```
- Calcula a média dividindo o total `t` pela quantidade de elementos `len(l)`.
- O resultado é armazenado na variável `m`.

## Inicialização de Máximo e Mínimo

```python
    mx=l[0]
    mn=l[0]
```
- Inicializa `mx` (máximo) com o primeiro elemento da lista `l[0]`.
- Inicializa `mn` (mínimo) com o primeiro elemento da lista `l[0]`.

## Segundo Loop - Encontrar Máximo e Mínimo

```python
    for i in range(len(l)):
```
- Inicia outro loop para iterar por cada elemento da lista.

```python
        if l[i]>mx:
            mx=l[i]
```
- Se o elemento atual `l[i]` for maior que o máximo atual `mx`, atualiza `mx` com este novo valor.

```python
        if l[i]<mn:
            mn=l[i]
```
- Se o elemento atual `l[i]` for menor que o mínimo atual `mn`, atualiza `mn` com este novo valor.

## Retorno da Função

```python
    return t,m,mx,mn
```
- Retorna uma tupla contendo: total, média, máximo e mínimo.

## Criação da Lista de Teste

```python
x=[23,7,45,2,67,12,89,34,56,11]
```
- Cria uma lista `x` com 10 números para testar a função.

## Chamada da Função e Atribuição de Valores

```python
a,b,c2,d=c(x)
```
- Chama a função `c` passando a lista `x` como argumento.
- Desempacota a tupla retornada nas variáveis:
  - `a`: total
  - `b`: média
  - `c2`: máximo (usa `c2` porque `c` já é o nome da função)
  - `d`: mínimo

## Impressão dos Resultados

```python
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```
- Imprime cada resultado na tela com um rótulo descritivo.
- `a` mostra o total (soma de todos os elementos).
- `b` mostra a média.
- `c2` mostra o valor máximo.
- `d` mostra o valor mínimo.

---

## Saída Esperada

Para a lista `[23,7,45,2,67,12,89,34,56,11]`:
- **total**: 346
- **media**: 34.6
- **maior**: 89
- **menor**: 2