# CÓDIGO CORRIGIDO
# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
# Multiplica quantidade por preço unitário para obter cada subtotal parcial
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

# Soma de todos os valores de itens antes de impostos e descontos
subtotal = total_item1 + total_item2 + total_item3
# Aplica taxa fixa de 10% sobre o subtotal
imposto = subtotal * 0.10

# DESCONTO
# Lê o percentual informado pelo usuário e calcula o valor do desconto
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)

# TOTAL FINAL
# Subtotal + imposto menos desconto aplicado ao total
total = subtotal + imposto - desconto

# EXIBIÇÃO
# Define bordas para melhorar a legibilidade da saída no terminal
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

# Exibe o desconto apenas quando o usuário informou um cupom válido
if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
