# %%
nome = "renne"

#"letra" é uma variável temporária, que é dentro do próprio for, que percorre outra variável 
for letra in nome: 
    print(letra)

# %%
# Faça um programa que ache e conte as letras "a" em uma palavra

texto1 = """Ache a letra "a"!
Digite um nome: """

nome = input(texto1).lower()
contador = 0

for letra in nome:
    if letra == "a":
        contador += 1  
if contador == 0:
    print(f"A palavra {nome} não tem letra A!")    
else:          
    print (contador)             
# %%
