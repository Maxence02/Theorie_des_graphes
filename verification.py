# Project Théorie des Graphes: Ordonnancement
# Professeur: Noureddine BENTHAMI
# Mars 2025

# Par Bastien Peltier, Nathan Pégé, Sébastien XU, Maxence Durand, Matthieu BACHELERIE

############### Fonctions permettant les vérifications ##############

def predecesseur(tab,sommet):
    liste = []
    for i in range(len(tab)):
        if (tab[i][sommet] != '.') and (i!=sommet):
            liste.append(i)
    return liste

def successeur(tab,sommet):
    liste = []
    for i in range(len(tab)):
        if (tab[sommet][i] != '.') and (i!=sommet):
            liste.append(i)
    return liste

def verif_circuit(tab):

    # On fait la fermeture transitive sur graphe
    fermeture_transitive = tab
    for i in range(len(tab)):
        for j in predecesseur(tab,i):
            for k in successeur(tab,i):
                fermeture_transitive[j][k] = '1'

    #On regarde la diagonale
    for i in range(len(fermeture_transitive)):
        if fermeture_transitive[i][i]!='.':
            return True

    return False

def verif_arc_neg(tab):
    for i in tab:
        for j in i:
            if j!='.' and int(j)<0:
                return True
    return False
