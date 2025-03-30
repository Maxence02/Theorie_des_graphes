# Project Théorie des Graphes: Ordonnancement
# Professeur: Noureddine BENTHAMI
# Mars 2025

# Par Bastien Peltier, Nathan Pégé, Sébastien XU, Maxence Durand, Matthieu BACHELERIE


###################### Fonctions pour les traces ######################

def vider_fichier(table):
    """Vide le fichier."""
    nom_fichier = f"trace/table_{table}.txt"
    with open(nom_fichier, "w", encoding="utf-8") as f:
        pass 

def ecrire_fichier(message, table, mode="a"):
    """Écrit un message dans un fichier texte."""
    nom_fichier = f"trace/table_{table}.txt"
    with open(nom_fichier, mode, encoding="utf-8") as f:
        f.write(message + "\n")

def ecrire_tab(tab, table):
    """Affiche le tableau et l'écrit dans le fichier."""
    vider_fichier(table)
    
    ecrire_fichier("afficher tableau :", table)

    # Création de l'en-tête des colonnes
    entete = ["   a"] + [f"{i:2}" for i in range(1, len(tab) - 1)] + [" o"]
    ecrire_fichier("  ".join(entete), table)

    # Affichage des lignes avec les indices bien alignés
    for i, ligne in enumerate(tab):
        if i == 0:
            ligne_affichage = " a "
        elif i == len(tab) - 1:
            ligne_affichage = " o "
        else:
            ligne_affichage = f"{i:2} "

        ligne_affichage += "  ".join(f"{val:2}" if val != "." else " ." for val in ligne)
        ecrire_fichier(ligne_affichage, table)
    

def ecrire_rangs(rangs, table):
    ecrire_fichier(" ", table)
    ecrire_fichier("afficher rangs :", table)
    for i, rang in enumerate(rangs):
        ecrire_fichier(f"Rang {i} : {', '.join(map(str, rang))}", table)

def ecrire_calendrier_tot(calendrier_tot, table):
    ecrire_fichier("\nafficher calendrier au plus tôt :", table)
    for i, val in enumerate(calendrier_tot):
        ecrire_fichier(f"État {i} : {val}", table)

def ecrire_calendrier_tard(calendrier_tard, table):
    ecrire_fichier("\nafficher calendrier au plus tard :", table)
    for i, val in enumerate(calendrier_tard):
        ecrire_fichier(f"État {i} : {val}", table)

def ecrire_marges(marges, table):
    ecrire_fichier("\nafficher marges :", table)
    for i, val in enumerate(marges):
        ecrire_fichier(f"État {i} : {val}", table)

def ecrire_chemins_critiques(chemins, table):
    ecrire_fichier("\nafficher chemins critiques :", table)
    if isinstance(chemins[0], list):
        for chemin in chemins:
            ecrire_fichier(" -> ".join(map(str, chemin)), table)
    else:
        ecrire_fichier(" -> ".join(map(str, chemins)), table)