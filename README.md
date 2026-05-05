# Reconhecimento-imagem_Ryan

Projeto de scripts Python com exemplos de cálculo, refatoração e análise matemática.

## Visão Geral

Este projeto contém código em Python para:

- calcular totais de compras, impostos e descontos (`debug.py`)
- calcular estatísticas básicas sobre uma lista de números (`Refatoração.py`)
- verificar se um número é primo (`test-assistent-code/num_primos.py`)

Também há arquivos de explicação em Markdown destinados a documentar a lógica usada.

## Arquivos Principais

- `debug.py`
  - Script interativo que solicita informações sobre três itens, calcula o subtotal, aplica imposto de 10% e aplica desconto percentual se fornecido.
  - Exibe um resumo formatado do cliente, valores dos itens, subtotal, imposto, desconto e total final.

- `Refatoração.py`
  - Contém a função `calculate_statistics(numbers)` que calcula total, média, maior e menor valor de uma lista numérica.
  - Demonstra uso de funções para organizar cálculo e saída de resultados.

- `test-assistent-code/num_primos.py`
  - Função `is_prime(n)` que determina se um número inteiro é primo.
  - Implementa verificação eficiente usando raiz quadrada de `n`.

## Documentação e Explicações

- `Explicação_ref.md`
- `explicação-debug.md`
- `test-assistent-code/explicacao_num_primo.md`

Esses arquivos oferecem explicações adicionais sobre o raciocínio e as decisões adotadas nos scripts.

## Como Executar

Execute os scripts usando Python 3:

```powershell
python debug.py
python Refatoração.py
python test-assistent-code\num_primos.py
```

### Observações

- O `debug.py` é interativo e solicita entradas via terminal.
- O `Refatoração.py` já contém dados de exemplo em código e imprime resultados diretamente.
- `test-assistent-code/num_primos.py` define apenas a função `is_prime`; use-a importando-a de outro script ou adicionando um bloco de teste.

## Recomendações

- Separe a lógica de entrada/saída da lógica de cálculo para facilitar testes e manutenção.
- Adicione tratamento de erros para entradas inválidas de usuário em `debug.py`.
- Crie testes automatizados para a função `is_prime` e para `calculate_statistics`.
