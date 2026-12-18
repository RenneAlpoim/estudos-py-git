#%%
#Faça um programa que venda uma garrafa de água:
#A. Se o cliente escolher água mineral, cobre R$1,50
#B. Se escolher água com gás, cobre R$2,50


agua = input("Por favor, informe o tipo de água: Digite 'Normal' ou 'com gás'")
qtd = int(input("Quantas?"))
gas = 2.50
normal = 1.50

if agua == "normal":
    print("Aqui está! Total de: ", normal*qtd)
elif agua == "com gás":
    print("Aqui está! Total de: ", gas*qtd)
else:
    print("Opcão invalida, tente novemente!")    

# %%
# Faça um programa de uma sorveteria, onde o usuário pode escolher:
# Tipo: Casquinha 1.00| Cascão 2.50| Cestinha 4.00
# Sabor: Morango| Creme| Chocolate
# Cobertura: Caramelo 1.50| Morango 1.50| Chocolate 1.50| Sem cobertura 0.00
# E apresente o valor a ser pago

# Sabor
texto = """
Bom dia! Tudo bem?
Qual sabor de sorvete você vai querer hoje?
(1) Chocolate
(2) Creme
(3) Morango
"""    
sabor = input(texto)

if sabor == "1":
    print("Legal! Meu preferido daqui!")
    
elif sabor == "2":
    print("Perfeito!")

elif sabor == "3":
    print("Tudo bem!")    

else:
    print ("Opção inválida!")
    
# Tipo 
texto2 = """
Que tipo de sorvete você quer hoje?
(1) Casquinha: R$1.00
(2) Cascão:    R$2.50
(3) Cestinha:  R$4.00
"""
tipo = input(texto2)
c_tipo = 0

if tipo == "1":
    c_tipo = 1.00
  
elif tipo == "2":   
    c_tipo = 2.50
       
elif tipo == "3":    
    c_tipo = 4.00
else:
    print ("Opção inválida!")
print ("Perfeito!")    

# Cobertura
texto3 = """
Agora, qual cobertura vocÊ deseja?
(1) Caramelo:     R$1.50
(2) Morango:      R$1.00
(3) Chocolate:    R$1.00
(4) Sem Cobertura
"""
cobertura = input (texto3)
c_cobertura = 0

if cobertura == "1":  
    c_cobertura = 1.50  
    
elif cobertura == "2":      
    c_cobertura = 1.00
    
elif cobertura == "3": 
    c_cobertura = 1.00    
    
elif cobertura == "4":
    c_cobertura = 0
else:
    print("Opção inválida!")
    
#conta TOTAL  
c_total = (c_tipo + c_cobertura)

print (f"Prontinho! Aqui está!")
print (f"O total é de R${c_total:.2f}! Débito ou crédito?")        
# %%
