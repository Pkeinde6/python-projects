###donne un cours python sur les listes avec des exemples simples
#une liste est une collection ordonnée et modifiable d'éléments
#les listes sont définies par des crochets [] et les éléments sont séparés par des
#virgules
#exemple de création d'une liste
fruits = ["pomme", "banane", "orange"]
print("Liste initiale des fruits :", fruits)
#ajout d'un élément à la liste
fruits.append("mangue")
print("Après ajout d'un fruit :", fruits)
#accès à un élément de la liste par son index
print("Premier fruit de la liste :", fruits[0])
#modification d'un élément de la liste
fruits[1] = "kiwi"
print("Après modification d'un fruit :", fruits)
#suppression d'un élément de la liste
fruits.remove("orange")
print("Après suppression d'un fruit :", fruits)
#itération sur les éléments de la liste
for fruit in fruits:
    print("Fruit :", fruit)
#longueur de la liste
print("Nombre de fruits dans la liste :", len(fruits))
#trier la liste
fruits.sort()
print("Liste triée des fruits :", fruits)
#inverser la liste
fruits.reverse()
print("Liste inversée des fruits :", fruits)
#exemple d'une liste de nombres
nombres = [5, 2, 9, 1, 5, 6]


#donne comment iterer sur les sequence avec un debut et une fin
for i in range(1, 5):
    print("Nombre à l'index", i, ":", nombres[i])

#exemple d'une liste imbriquée
matrice = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Élément à la position (1,2) dans la matrice :", matrice[1][2])

#explique les listes , les dictionnaires et les tuples
#une liste est une collection ordonnée et modifiable d'éléments
#un dictionnaire est une collection non ordonnée et modifiable d'éléments
#un tuple est une collection ordonnée et immuable d'éléments
#exemple de dictionnaire
personne = {"nom": "Alice", "âge": 30, "ville": "Paris"}
print("Dictionnaire personne :", personne)
#exemple de tuple
coordonnees = (10.0, 20.0)
print("Tuple coordonnées :", coordonnees)
#itération sur les éléments du dictionnaire
for cle, valeur in personne.items():
    print(f"{cle} : {valeur}")
#accès à un élément du tuple par son index
print("Première coordonnée :", coordonnees[0])
#longueur du dictionnaire
print("Nombre d'éléments dans le dictionnaire personne :", len(personne))
#longueur du tuple
print("Nombre d'éléments dans le tuple coordonnées :", len(coordonnees))

#donne un exemple d'utilisation des listes dans un programme simple
#programme qui gère une liste d'amis
ami =['pck', 'pck1', 'pck2']
nouvel_ami = input("Entrez le nom de votre nouvel ami : ")
ami.append(nouvel_ami)
print("Votre liste d'amis : ", ami[0:4])

#double imbriquation de boucle pour afficher une table de multiplication
print("Table de multiplication de 1 à 10")
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print("----------")

    
#donne tous les fonctions d'affichage de python
print("Exemples d'affichage en Python")
print("Affichage simple")
print("Bonjour, monde !")
print("Affichage avec des variables")
nom = "Alice"
age = 30
print("Nom :", nom)


# 