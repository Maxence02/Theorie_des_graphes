# Project Théorie des Graphes: Ordonnancement
# Professeur: Noureddine BENTHAMI
# Mars 2025

# Par Bastien Peltier, Nathan Pégé, Sébastien XU, Maxence Durand, Matthieu BACHELERIE

# Import
from verification import *


############## Fontions permettant le calcul des calendriers, marges et chemins critiques ##############

def trouver_le_cout(tab, i, j):
    """Renvoie le coût de la tâche entre les sommets i → j"""
    if tab[i][j] != '.':
        return int(tab[i][j])
    return 0

def trouver_rang_sommet(rang, sommet):
    for i in range(len(rang)):
        for j in rang[i]:
            if j == sommet:
                return i

def calendrier_tot(tab, rang):
    # Initialisation
    tableau_date_au_plus_tot = [0 for _ in range(len(tab))]

    # Remplissage
    for i in range(1, len(rang)):
        for j in rang[i]:
            # max des dates au plus tôt des prédécesseurs + coût
            tableau_date_au_plus_tot[j] = max(
                [tableau_date_au_plus_tot[x] + trouver_le_cout(tab, x, j) for x in predecesseur(tab, j)]
            )

    return tableau_date_au_plus_tot

def calendrier_tard(calendrier_totaux, tab):
    # Initialisation avec copie pour ne pas écraser le calendrier tôt
    calendrier_tards = calendrier_totaux.copy()

    # Remplissage en partant de l'avant-dernier sommet
    for i in range(len(calendrier_tards) - 2, -1, -1):
        calendrier_tards[i] = min(
            [calendrier_tards[x] - trouver_le_cout(tab, i, x) for x in successeur(tab, i)]
        )

    calendrier_tards[0] = 0
    return calendrier_tards

def marge_tot(calendrier_tot, calendrier_tard):
    return [calendrier_tard[i] - calendrier_tot[i] for i in range(len(calendrier_tot))]

def chemins_critiques(marges, calendrier_totaux, tab):
    chemins = []
    n = len(tab)

    def dfs(chemin):
        courant = chemin[-1]
        if courant == n - 1:
            chemins.append(chemin[:])  # On a atteint la fin, on enregistre
            return

        for succ in successeur(tab, courant):
            if (
                    marges[succ] == 0 and
                    calendrier_totaux[succ] == calendrier_totaux[courant] + trouver_le_cout(tab, courant, succ)
            ):
                chemin.append(succ)
                dfs(chemin)
                chemin.pop()  # backtrack

    dfs([0])  # Commencer par le sommet initial
    return chemins
