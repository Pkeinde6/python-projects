#programe qui verifie l etat de l'eau
while True:
    temperature = float(input("Entrez la température de l'eau en degrés Celsius : "))
    if temperature < 0:
        print("À",temperature,"degrés Celsius, l'eau est à l'état solide (glace).")
    elif temperature > 100:
        print("À",temperature,"degrés Celsius, l'eau est à l'état gazeux (vapeur).")
    else:
        print("À",temperature,"degrés Celsius, l'eau est à l'état liquide.")