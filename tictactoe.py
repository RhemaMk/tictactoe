
"""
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


# Jeu du Tic Tac Toe à 2 joueurs

# Explication du jeu
print("Bienvenue dans le jeu du Tic Tac Toe !")
print("Le joueur 1 joue avec X.")
print("Le joueur 2 joue avec O.")
print("Le but est d'aligner 3 symboles.")
print("Pour jouer, choisissez un numero de case entre 1 et 9.")

# Creation de la grille
grille = [" ", " ", " ", " ", " ", " ", " ", " ", " "]


# Fonction pour afficher la grille
def afficher_grille():
    print()
    print(grille[0], "|", grille[1], "|", grille[2])
    print("--+---+--")
    print(grille[3], "|", grille[4], "|", grille[5])
    print("--+---+--")
    print(grille[6], "|", grille[7], "|", grille[8])
    print()


# Fonction pour demander une position
def demande_position(joueur):
    while True:
        position = input("Joueur " + str(joueur) + " entrez un numero de case de 1 a 9 : ")

        # Enlever les espaces avant et apres
        position = position.lstrip()
        position = position.rstrip()

        # Verifier si l'entree est un chiffre
        if position.isdigit():
            position = int(position)

            if position >= 1 and position <= 9:
                return position

        print("Erreur ! Entrez un chiffre entre 1 et 9.")


# Fonction pour verifier si la grille est pleine
def grille_pleine():
    return " " not in grille

def verifie_victoire():
    if (grille[0] == grille[1] == grille[2] != " " or
            grille[3] == grille[4] == grille[5] != " " or
            grille[6] == grille[7] == grille[8] != " " or
            grille[0] == grille[3] == grille[6] != " " or
            grille[1] == grille[4] == grille[7] != " " or
            grille[2] == grille[5] == grille[8] != " " or
            grille[0] == grille[4] == grille[8] != " " or
            grille[2] == grille[4] == grille[6] != " "):
            return True
    else:
        return False 
            



# Variable pour choisir le joueur
joueur = 1

# Debut du jeu
while True:

    # Afficher la grille
    afficher_grille()

    # Demander une position
    selection = demande_position(joueur)

    # Verifier si la case est vide
    if grille[selection - 1] == " ":

        # Choisir le symbole du joueur
        if joueur == 1:
            symbole = "X"
        else:
            symbole = "O"

        # Placer le symbole
        grille[selection - 1] = symbole

        print("Vous avez selectionne", selection)

    else:
        print("Erreur ! Cette case est deja occupee.")
        continue

    # Verifier si un joueur a gagne
    if verifie_victoire():
        afficher_grille()
        print("Bravo ! Le joueur", joueur, "a gagne !")
        break;

    # Verifier si la grille est pleine
    elif grille_pleine():
        afficher_grille()
        print("Match nul !")
        break

    # Changer de joueur
    if joueur == 1:
        joueur = 2
    else:
        joueur = 1

print("Fin du jeu !")
