def verifier_saisie(message, type_valeur):
    while True:
        try:
            valeur = type_valeur(input(message))
            if valeur >= 0:
                return valeur
            else:
                print("Erreur : la valeur doit être supérieure ou égale à 0.")
        except ValueError:
            print("Erreur : veuillez saisir un ",type_valeur,".")


# def not_null_or_empty(message: str) -> str:
#     """Demande une saisie non vide à l'utilisateur."""
#     while True:
#         valeur = input(message).strip()
#         if valeur:
#             return valeur
#         print("Erreur : la saisie ne doit pas être vide.")
