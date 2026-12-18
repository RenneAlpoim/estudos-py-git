# %%
count = 1
while count <= 10:
    print(count)
    count = count + 1
#------------------------------------------------------    
# %%
numero = 2
count = 1

while count <= 100:
    print(f"{numero}X{count} = ", numero*count)
    count += 1
print ("Acabou")    
#------------------------------------------------------
# %%
## Quais são os números divisíveis por 4 em um intervalo de 4 à 100?

count = 4
while count <= 100:
    resto = count % 4
    if resto == 0:
        print(count)
    count += 4   
    
print ("Prontinho")   
#------------------------------------------------------