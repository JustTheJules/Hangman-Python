import random

                                                                                                                                    # Chargement des mots depuis le fichier "liste_mots"
with open("liste_mots", "r") as file:
    mots = [mot.strip().upper() for mot in file.readlines()]

                                                                                                                                    # Fonction pour afficher le dessin du pendu en fonction du nombre d'erreurs
def dessin_pendu(nb):
    tab=[
    """
       +-------+
       |
       |
       |
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |
       |
       |
    ==============
    """
        ,
    """
       +-------+
       |       |
       |       O
       |       |
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|-
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|-
       |      |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|-
       |      | |
       |
    ==============
    """
    ]
    return tab[nb]



                                                                                                                                        # Fonction pour choisir un mot aléatoire dans la liste "mots"
def choisir_mot():
    return random.choice(mots)

                                                                                                                                        # Fonction pour demander une lettre à l'utilisateur et vérifier si elle est valide
def demander_lettre(lettres_essayees, nb_erreurs):
    while True:
        lettre = input("Entrez une lettre : ").strip().upper()                                                                          # Demander une lettre
        if lettre.isalpha() and len(lettre) == 1:                                                                                       # Vérifier si la lettre est contenue dans le mot
            if lettre in lettres_essayees:
                nb_erreurs +=1
                return lettre, nb_erreurs
            else:
                return lettre, nb_erreurs
        else:
            print("Entrez une seule lettre à la fois.")

                                                                                                                                        # Fonction principale pour jouer au jeu du pendu
def jouer():
    mot = choisir_mot()                                                                                                                 #
    lettres_trouvees = set()                                                                                                            #
    lettres_essayees = set()                                                                                                            # Initialisation des variables nécessaires
    nb_erreurs_max =6                                                                                                                   #
    nb_erreurs = 0                                                                                                                      #

    print("Zé partie, jouons au Pendu!")
    print(dessin_pendu(nb_erreurs))
    while nb_erreurs < nb_erreurs_max and len(lettres_trouvees) < len(set(mot)):

        print("\nMot à deviner : " + " ".join([lettre if lettre in lettres_trouvees else "_" for lettre in mot]))
        print(f"Lettres déjà essayées : {', '.join(sorted(lettres_essayees))}")                                                         # "Interface" du jeu avec lettres déjà essayées, longueur du mot et lettres correctes
        lettre, nb_erreurs = demander_lettre(lettres_essayees, nb_erreurs)

        if lettre in mot and lettre not in lettres_essayees:
            lettres_trouvees.add(lettre)                                                                                                # En cas de lettre correcte
            print("Bravo, la lettre est dans le mot!")
            print(dessin_pendu(nb_erreurs))
        else:
            if not lettre in mot:
                nb_erreurs += 1
                print("Dommage, la lettre n'est pas dans le mot...")                                                                        # En cas d'erreur
                print(dessin_pendu(nb_erreurs))
            elif lettre in lettres_essayees:
                print("Vous avez déjà essayé cette lettre!")
                print(dessin_pendu(nb_erreurs))

        lettres_essayees.add(lettre)
    if nb_erreurs == nb_erreurs_max:
        print("\nPerdu! Le mot était :", mot)
        restart()                                                                                                                       # Défaite
    else:
        print("\nBravo, vous avez trouvé le mot :", mot)
        restart()                                                                                                                       # Victoire


                                                                                                                                        # Lancement du jeu

def restart():
    rep=input("Voulez-vous rejouer ? y/n")
    if rep =='y':
        jouer()
    else:
        print("Dommage.....")
jouer()
