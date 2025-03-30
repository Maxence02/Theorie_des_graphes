# Project Théorie des Graphes: Ordonnancement
# Professeur: Noureddine BENTHAMI
# Mars 2025

# Par Bastien Peltier, Nathan Pégé, Sébastien XU, Maxence Durand, Matthieu BACHELERIE

# Import
from sommet import *
from verification import *
from manip_graphes import *
from fonction import *
import copy


def main():

    start = True
    while start != False:

        print_blue("\n===== Analyse de Graphe d'Ordonnancement =====")

        # Affichage utilisateur
        num = choix_tableau()

        if num == False:
            start = False
            print_blue("\nMerci de votre utilisation, à bientôt !")

        else:
            # Lecture des fichiers txt
            f = open(f'data/table {num}.txt', 'r')
            lignes = f.readlines()  # Retourne une liste
            tab = put_values_in_tab(lignes)
            #Affichage du tableau
            afficher_tab(tab)

            # Vérifie si c'est un graphe d'ordonnancement valide
            if not verif_circuit(tab) and not verif_circuit(tab):

                # Affichage utilisateur
                choix_action(num)

                # Les calculs
                rang = rang_sommet(copy.deepcopy(tab))
                calendrier_tots = calendrier_tot(tab, rang)
                calendrier_tards = calendrier_tard(calendrier_tots, tab)
                marge_tots = marge_tot(calendrier_tots, calendrier_tards)
                chemin_critiques = chemins_critiques(marge_tots, calendrier_tots, tab)

                # Demande à l'utilisateur de choisir ce qu'il veut afficher (dans le cas où le graphe est valide)
                choice = 99231
                while choice != 0:

                    #Affichage selon les choix
                    if choice == 1:
                        afficher_rangs(rang)
                    if choice == 2:
                        afficher_calendrier_tot(calendrier_tots)
                    if choice == 3:
                        afficher_calendrier_tard(calendrier_tards)
                    if choice == 4:
                        afficher_marges(marge_tots)
                    if choice == 5:
                        afficher_chemins_critiques(chemin_critiques)

            else:
                print_red("\nLe graphe ne respecte pas les propriétés nécessaires.")
                print_light_green("Veuillez choisir un autre tableau de contraintes.")

# Lancement du programme
main()
