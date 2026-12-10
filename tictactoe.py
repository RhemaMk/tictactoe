""""
Description   : jeux tictactoe
Auteurs       : Rhema Makuala 
David Lafont
Date          : 2026.12.10

Version       : 0.1.0
"""
def main():
    pass
if __name__ == "__main__":
    main()


print("Bienvenue dans le jeu du morpion !")
print("Le joueur 1 joue avec X")
print("Le joueur 2 joue avec O")
print("Le but est d'aligner 3 symboles.")
print("Choisissez une case entre 1 et 9.")

# Création de la grille
grille = [" ", " ", " ", " ", " ", " ", " ", " ", " "]

joueur = 1
gagne = False

while gagne == False:

    # Afficher la grille
    print()
    print(grille[0], "|", grille[1], "|", grille[2])
    print("--+---+--")
    print(grille[3], "|", grille[4], "|", grille[5])
    print("--+---+--")
    print(grille[6], "|", grille[7], "|", grille[8])
    print()

    # Choisir le symbole
    if joueur == 1:
        symbole = "X"
    else:
        symbole = "O"

    print("Joueur", joueur)

    # Demander une position
    position = input("Choisissez une position de 1 à 9 : ")

    # Vérifier si c'est un chiffre
    if position.isdigit() == False:
        print("Erreur, entrez un chiffre !")
        continue

    position = int(position)

    # Vérifier si le chiffre est entre 1 et 9
    if position < 1 or position > 9:
        print("Erreur, choisissez entre 1 et 9 !")
        continue

    # Vérifier si la case est vide
    if grille[position - 1] != " ":
        print("Cette case est déjà prise !")
        continue

    # Placer le symbole
    grille[position - 1] = symbole

    # Vérifier les possibilités de victoire
    if (grille[0] == grille[1] == grille[2] == symbole or
        grille[3] == grille[4] == grille[5] == symbole or
        grille[6] == grille[7] == grille[8] == symbole or
        grille[0] == grille[3] == grille[6] == symbole or
        grille[1] == grille[4] == grille[7] == symbole or
        grille[2] == grille[5] == grille[8] == symbole or
        grille[0] == grille[4] == grille[8] == symbole or
        grille[2] == grille[4] == grille[6] == symbole):

        gagne = True

        print()
        print(grille[0], "|", grille[1], "|", grille[2])
        print("--+---+--")
        print(grille[3], "|", grille[4], "|", grille[5])
        print("--+---+--")
        print(grille[6], "|", grille[7], "|", grille[8])

        print("Bravo ! Le joueur", joueur, "a gagné !")

    # Vérifier si la grille est pleine
    elif " " not in grille:
        print("Match nul !")
        gagne = True

    # Changer de joueur
    else:
        if joueur == 1:
            joueur = 2
        else:
            joueur = 1

print("Fin de la partie !")
