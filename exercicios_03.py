# %%
## Faça um programa que receba 4 alturas usando um laço de repetição e realize a soma dessas alturas 

soma = 0 #soma total inicia zerada
qte_entrada = 4 #quantidade de alturas a serem digitadas

while qte_entrada > 0: #início do loop  
    altura = input ("Entre com a altura: ") #usuário digita a altura 
    altura = float (altura) #converte para float
    soma += altura #a altura é adicionada à soma
    qte_entrada -= 1 #diminuiu o numero de entradas 
print(f"A soma total é de: {soma}") #mostra o total somada das alturas 

# %%
## Faça um programa que receba uma quantidade indefinida de valores correspondentes a "saldo em conta", mas quando o usuário apertar "enter" sem digitar valor algum, o porgrama para de receber valores, exite a soma de todos os calores digitados anteriormente

saldo_total = 0 #soma total inica zerada 

while True: #Loop "enquanto for verdadeiro"
    valor = input("Entre com um valor: ") #usuário entra com um valor
    if valor == "": #condição "se pressionar enter, encerre o loop"
        break #encerramento de loop da condição
    saldo_total += float(valor) # soma o saldo final com o valor digitado
    
print(f"Soma total é de: {saldo_total:.2f}!") #exibe o saldo total formatado para mostrar centavos com duas casas     
# %%
