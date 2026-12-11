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
# Faça um programa de uma sorveteria, onde o usuário pdoe escolher:
# Tipo: Casquinha 1.00| Cascão 2.50| Cestinha 4.00
# Sabor: Morango| Creme| Chocolate
# Cobertura: Caramelo 1.50| Morango 1.50| Chocolate 1.50| Sem 0.00

 