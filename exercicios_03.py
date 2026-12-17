# %%
## Faça um programa que conte quantas vezes a letra "a" aparece em uma palavra

palavra = "banana"
count = 0
indice = 0

while indice < len(palavra):
    if palavra [indice] == 'a':
     count += 1
    indice += 1
print(f"A letra 'a' aparece {count} vez(es).")     

# %%
## Faça um programa que receba 4 alturas usnado um laço de repetição e realize a soma dessas alturas 

soma = 0
qte_entrada = 4

while qte_entrada > 0:
    altura = input ("Entre com a altura")
    altura = float (altura)
    soma += altura
    qte_entrada -= 1
print(f"A soma total é de: {soma}")
# %%
## Faça um programa que receba uma quantidade indefinida de valores correspondentes a "saldo em conta", mas quando o usuário apertar "enter" sem digitar valor algum, o porgrama para de receber valores, exite a soma de todos os calores digitados anteriormente

soma = 0

while True:
    valor = input("Entre com um valor: ")
    if valor == "":
        break
    soma += float(valor)
    
print(f"Soma total é de: {soma}!")    
# %%
