# Project Théorie des Graphes: Ordonnancement
# Professeur: Noureddine BENTHAMI
# Mars 2025

# Par Bastien Peltier, Nathan Pégé, Sébastien XU, Maxence Durand, Matthieu Bachelerie


def tab(nb_of_lignes):  # Construction d'un tableau vide ( valeurs 0 )
    Liste_def = []

    for x in range(nb_of_lignes):
        Liste_def.append([])
        for y in range(nb_of_lignes):
            Liste_def[x].append('.')
    return Liste_def


def afficher_tab(tab):  # Affichage d'un tableau
    for i in range(0, len(tab)):
        if (i == 0):
            print("     a ", end="")
        elif i == (len(tab) - 1):
            print(" o ", end="")
        else:
            if i >= 10:
                print(i, "", end="")
            else:
                print("", i, end=" ")
    print()

    for x in range(len(tab)):
        if (x == 0):
            print("a  ", end="")
        elif x == (len(tab) - 1):
            print("o  ", end="")
        else:
            if x >= 10:
                print(x, "", end="")
            else:
                print(x, " ", end="")
        for y in range(len(tab[x])):
            print(" ", tab[x][y], end='')
        print()


def tab_cout(list):  # Doit être transformé au préalable
    liste_cost = []
    for x in range(len(list)):  # lignes
        liste_cost.append(list[x][1])

    return liste_cost


def afficher_ligne(tab):
    for ligne in tab:
        for x in range(len(ligne)):
            print(ligne[x])
            print(x)
        print(end='')


# La transformation en question
def transform_to_tab(lignes):  # enlève les espaces et met le tableau sous la forme (ligne/cout/list de prédécesseur)
    list = []
    for ligne in lignes:
        list.append(ligne.split())

    return list


# On ajoute les valeurs avec les coûts dans le tableau final
def put_values_in_tab(lignes):
    tabe = transform_to_tab(lignes)
    list_destination = []  # liste qui ont un suivant
    list_predecesseur = []  # ceux qui ont un précédent
    tab_cout_v1 = tab_cout(tabe)
    liste_final = tab(len(lignes) + 2)

    for x in range(len(tabe)):
        for y in range(2, len(tabe[x])):
            liste_final[int(tabe[x][y])][x + 1] = tab_cout_v1[int(tabe[x][y]) - 1]
            if (x + 1) not in list_predecesseur:
                list_predecesseur.append(x + 1)
            if int(tabe[x][y]) not in list_destination:
                list_destination.append(int(tabe[x][y]))

    for z in range(1, len(liste_final[0]) - 1):
        if z not in list_predecesseur:
            liste_final[0][z] = '0'

    for i in range(1, len(liste_final[0]) - 1):
        if i not in list_destination:
            b = len(liste_final) - 1
            liste_final[i][b] = tab_cout_v1[i - 1]

    return liste_final


################## Fonctions pour l'affichage des calculs ##################
def afficher_rangs(rangs):
    print("\nRangs des sommets :")
    for i, rang in enumerate(rangs):
        print(f"Rang {i} : {', '.join(map(str, rang))}")

def afficher_calendrier_tot(calendrier_tot):
    print("\nCalendrier au plus tôt :")
    for i, val in enumerate(calendrier_tot):
        print(f"État {i} : {val}")

def afficher_calendrier_tard(calendrier_tard):
    print("\nCalendrier au plus tard :")
    for i, val in enumerate(calendrier_tard):
        print(f"État {i} : {val}")

def afficher_marges(marges):
    print("\nMarge totale :")
    for i, val in enumerate(marges):
        print(f"État {i} : {val}")

def afficher_chemins_critiques(chemins):
    print("\nChemin(s) critique(s) :")
    if isinstance(chemins[0], list):  # Vérifie si c'est une liste de listes
        for chemin in chemins:
            print(" -> ".join(map(str, chemin)))
    else:  # Si ce n'est qu'une seule liste
        print(" -> ".join(map(str, chemins)))


# Juste pour ajouter un peu de couleurs ...
def print_red(message):
    # Code d'échappement ANSI pour définir la couleur du texte sur rouge vif (91)
    print("\033[1;91m",end="")  # Rouge vif
    print(message, end="")
    print("\033[0m")

def print_blue(message):
    print("\033[1;34m", end="")  # Bleu clair
    print(message, end="")
    print("\033[0m")

def print_yellow(message):
    print("\033[1;93m", end="")  # Jaune vif
    print(message, end="")
    print("\033[0m")

def print_green(message):
    print("\033[1;32m", end="")
    print(message, end="")
    print("\033[0m")

def print_light_green(message):
    print("\033[1;92m", end="")
    print(message, end="")
    print("\033[0m")

# Demande à l'utilisateur de choisir un tableau
def choix_tableau():
    while True:
        try:
            print_light_green("\nVeuillez choisir un tableau de 1 à 14")
            print_yellow("0: Quitter le programme")
            choix = int(input(">>> "))

            if choix == 0:
                return False

            if 1 <= choix <= 14:
                return choix
            else :
                print_red("\n>>> Veuillez saisir un nombre ENTIER valide <<<\n")

        except ValueError:
            print_red("\n>>> Veuillez saisir un nombre ENTIER valide <<<\n")


# Demande à l'utilisateur de choisir une action à afficher
def choix_action(num):
    while True:
        try:
            # Affichage utilisateur
            print_green("\n=====================       Menu Principal       =====================\n")
            print("Numéro :", num, "\n")
            print_light_green("Le graphe est un graphe d’ordonnancement valide.")

            print("1: Afficher les rangs des sommets")
            print("2: Afficher les calendriers au plus tôt")
            print("3: Afficher les calendriers au plus tard")
            print("4: Afficher les marges")
            print("5: Afficher le(s) chemin(s) critique(s)")
            print_yellow("0: Changer de graphe\n")
            print_light_green("\nVeuillez choisir une action de 1 à 5")
            choix = int(input(">>> "))

            if choix == 0:
                return False
            if 1 <= choix <= 5:
                return choix
            else :
                print_red("\n>>> Veuillez saisir un nombre ENTIER valide <<<\n")

        except ValueError:
            print_red("\n>>> Veuillez saisir un nombre ENTIER valide <<<\n")
