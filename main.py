# Project Théorie des Graphes: Ordonnancement
# Professeur: Noureddine BENTHAMI
# Mars 2025

# Par Bastien Peltier, Nathan Pégé, Sébastien XU, Maxence Durand, Matthieu BACHELERIE


from sommet import *
from verification import *
from manip_graphes import *
from fonction import *
import copy



def main():

    start = True
    while start != False:

        print_blue("\n===== Analyse de Graphe d'Ordonnancement =====")

        num = choix_tableau()

        if num == False:
            choice = 0
            start = False
            print_blue("\nMerci de votre utilisation, à bientôt !")

        else:

            # Lecture des fichiers txt
            f = open(f'data/table {num}.txt', 'r')
            lignes = f.readlines()  # Retourne une liste
            tab = put_values_in_tab(lignes)
            afficher_tab(tab)

            if not verif_circuit(tab) and not verif_circuit(tab):
                print_light_green("\nLe graphe est un graphe d’ordonnancement valide.")

                print("\nRang :")
                rang = rang_sommet(copy.deepcopy(tab))
                afficher_rangs(rang)

                calendrier_tots = calendrier_tot(tab, rang)
                afficher_calendrier_tot(calendrier_tots)

                calendrier_tards = calendrier_tard(calendrier_tots, tab)
                afficher_calendrier_tard(calendrier_tards)

                marge_tots = marge_tot(calendrier_tots, calendrier_tards)
                afficher_marges(marge_tots)

                chemin_critiques = chemins_critiques(marge_tots, calendrier_tots,tab)
                afficher_chemins_critiques(chemin_critiques)

            else:
                print_red("\nLe graphe ne respecte pas les propriétés nécessaires.")
                print_light_green("Veuillez choisir un autre tableau de contraintes.")

main()

