n = []
cpt = 0
while len(n) <= 8 :
    n.append(int(input("Entrez un nombre entier : ")))

for i in range(len(n)):
    if n[i] < 0 :
        break
    else :
        cpt= cpt + n[i]
        continue

print("La somme des nombres entiers est : ", cpt)