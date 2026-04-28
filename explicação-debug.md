# DEPURAÇÃO DE CÓDIGO PYTHON

## Erros Encontrados e Corrigidos

### **ERRO 1: Aspas Faltantes no input() - Linha 7**

**Código com Erro:**
```python
item1 = float(input(Preço do item 1? ))
```

**Problema:** A string `"Preço do item 1?"` não está entre aspas, causando um erro de sintaxe.

**Mensagem de Erro:** `SyntaxError: invalid syntax`

**Correção:**
```python
item1 = float(input("Preço do item 1? "))
```

---

### **ERRO 2: F-string Ausente - Linha 38**

**Código com Erro:**
```python
print(" Item 2:        R$ {total_item2:.2f}")
```

**Problema:** Falta o prefixo `f` antes da string para que o Python interprete as chaves como placeholder de f-string. Sem o `f`, a string é impressa literalmente com as chaves.

**Resultado Incorreto:** Imprime `" Item 2:        R$ {total_item2:.2f}"` em vez do valor.

**Correção:**
```python
print(f" Item 2:        R$ {total_item2:.2f}")
```

---

### **ERRO 3: Indentação Faltante - Linha 51**

**Código com Erro:**
```python
if desconto_cupom > 0: 
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

**Problema:** O comando `print` após o `if` não está indentado corretamente. O corpo do bloco `if` deve estar indentado.

**Mensagem de Erro:** `IndentationError: expected an indented block`

**Correção:**
```python
if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

---

### **ERRO 4: Conversão de Tipo Ausente - Linha 50**

**Código com Erro:**
```python
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)
```

**Problema:** A função `input()` retorna uma string, e a variável `desconto_cupom` precisa ser convertida para `float` antes de ser usada em operações matemáticas.

**Mensagem de Erro:** `TypeError: unsupported operand type(s) for /: 'str' and 'int'`

**Correção:**
```python
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

---

## Resumo dos Erros

| # | Tipo de Erro | Linha | Severidade | Solução |
|---|---|---|---|---|
| 1 | SyntaxError - Aspas Faltantes | 7 | Crítica | Adicionar aspas à string |
| 2 | F-string Ausente | 38 | Alta | Adicionar prefixo `f` à string |
| 3 | IndentationError | 51 | Crítica | Indentar o bloco `if` |
| 4 | TypeError - Conversão de Tipo | 50 | Crítica | Converter string para float |

---

## Código Corrigido

O arquivo `debug.py` contém o código complet corrigido com todos os erros resolvidos.