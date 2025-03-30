from verification import *

def trouver_le_cout(tab,sommet):

    for i in tab[sommet]:
        if i!='.':
            return int(i)
    return 0

def trouver_rang_sommet(rang,sommet):
    for i in range(len(rang)):
        for j in rang[i]:
            if j==sommet:
                return i


def calendrier_tot(tab,rang):

    #initialisation
    tableau_date_au_plus_tot = [0 for i in rang for j in i]

    #Remplissage
    for i in range(2,len(rang)):
        for j in rang[i]:
            tableau_date_au_plus_tot[j] = max([tableau_date_au_plus_tot[x]+trouver_le_cout(tab,x) for x in predecesseur(tab,j)])

    return tableau_date_au_plus_tot


def calendrier_tard(calendrier_tot,tab):

    #initialisation
    calendrier_tards = calendrier_tot

    #remplissage
    for i in range(len(calendrier_tot) - 2, -1, -1):
        calendrier_tards[i] = min([calendrier_tards[x]-trouver_le_cout(tab,i) for x in successeur(tab,i)])

    return calendrier_tards



def marge_tot(calendrier_tot,calendrier_tard):

    return [calendrier_tard[x]-calendrier_tot[x] for x in range(len(calendrier_tot))]

def chemin_critique(marge_tot,rang,tab):

    chemin_critiques = [0]
    signal = 1
    while signal == 1:
        successeurs = successeur(tab,chemin_critiques[-1])
        for i in successeurs:
            if marge_tot[i]==0:
                chemin_critiques.append(i)
        if chemin_critiques[-1] == len(tab)-1:
            signal = 0

    return chemin_critiques


