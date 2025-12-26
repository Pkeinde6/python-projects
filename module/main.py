import fonctions as f  

a = int(input('Veuillez entrer un nombre a : '))
b = int(input('Veuillez entrer un nombre b : '))
f.signe(a,b)
print('le minimum entre ',a,'et',b,'est', f.minimum(a,b))
print('le maximum entre ',a,'et',b,'est', f.maximum(a,b))
f.division(a,b)