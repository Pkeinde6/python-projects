# # #avec while
# print('avec while')
# i = 0
# while i <= 10:
#     print("7 x ",i," = ", 7*i)
#     i += 1


# #avec boucle for
# print('avec for imbriquer')
# sequence = [0,1,2,3,4,5,6,7,8,9,10]
# i = 0
# j = 0
# for i in sequence:
#     for j in sequence:
#         print(i," x ",j," = ", j*i)
#         print("-----")
#     print("##########")

# #avec boucle for
# print('avec for')
# i = 0
# for i in range(0,11):
#     print("7 x ",i," = ", 7*i)

# print()
# #donne comment iterer sur les sequence avec un debut et une fin
# print('sans for')
# print('7 x 0 = ',7*0)
# print('7 x 1 = ',7*1)
# print('7 x 2 = ',7*2)
# print('7 x 3 = ',7*3)
# print('7 x 4 = ',7*4)
# print('7 x 5 = ',7*5)
# print('7 x 6 = ',7*6)
# print('7 x 7 = ',7*7)
# print('7 x 8 = ',7*8)
# print('7 x 9 = ',7*9)
# print('7 x 10 = ',7*10)

# rectangle avec des etoiles

# print("Affichage d'un rectangle avec des étoiles")
# longueur= int(input("Entrez la longueur du rectangle : "))
# largeur= int(input("Entrez la largeur du rectangle : "))
# for i in range(largeur):
#     for j in range(longueur):
#         print("*", end="")  # Affiche une étoile sans passer à la ligne
#     print()  # Pour passer à la ligne suivante après chaque ligne du rectangle

# # rectangle avec des etoiles avec une seul boucle for
# print("Affichage d'un rectangle avec des étoiles (une seule boucle)")
# longueur= int(input("Entrez la longueur du rectangle : "))
# largeur= int(input("Entrez la largeur du rectangle : "))
# for i in range(largeur):
#     print("*" * longueur)  # Affiche une ligne d'étoiles de la longueur spécifiée


# # explique la boucles while et do while
print("Exemple de table de multiplication boucle while")
print() 
table = int(input("Entrez la table de multiplication souhaitée : "))
cpt = 0
while table <=10 and cpt <= 10:
    print(table ," x ", cpt, " = ", table*cpt)
    cpt += 1
print("Fin de la boucle while")
