# emilie blanchard
# 2026-11-20
# v 1.0
# Travail pratique 3: Quiz intelligent

#ouvre le fichier questions.json en mode lecture et copie son contenu dans la variable var_file_qst
import json
import random

with open("questions.json", "r", encoding="utf-8") as qst_file:
    var_file_qst = json.load(qst_file)


#declaration de fonctions

#affichage menu orincipal
def menu_principal():
    while True:
        print("=== MENU PRINCIPAL ===")
        print("1. Jouer au Quiz")
        print("2. Voir les scores (triés par niveau)")
        print("3. Quitter")
        choix_menu= input("Entrez votre choix (1-3):")
        try:
            choix_menu_prin = int(choix_menu)
            if choix_menu_prin < 1:
                print("Veuillez entrer 1, 2 ou 3")
            elif choix_menu_prin > 3:
                print("Veuillez entrer 1, 2 ou 3")
            return choix_menu_prin
        except ValueError:
            print("Veuillez entrer un nombre entier")
            print()

def select_dif():
    while True:
        print("--- CHOISISSEZ UN NIVEAU DE DIFFICULTÉ ---")
        print("1. facile")
        print("2. moyen")
        print("3. difficile")
        choix_menu = input("Entrez votre choix (1-3):")
        try:
            choix_menu_dif = int(choix_menu)
            if choix_menu_dif < 1:
                print("Veuillez entrer 1, 2 ou 3")
            elif choix_menu_dif > 3:
                print("Veuillez entrer 1, 2 ou 3")
            return choix_menu_dif
        except ValueError:
            print("Veuillez entrer un nombre entier")
            print()
def select_qst(dif):
    if dif == 1:
        selection = random.sample(var_file_qst["facile"], k=2)
    elif dif == 2:
        selection = random.sample(var_file_qst["moyen"], k=2)
    else :
        selection = random.sample(var_file_qst["difficile"], k=2)
    return selection

#variables
quitter = False

#main
while quitter == False:
    choix_mp= menu_principal()
    if choix_mp == 1:
        dif= select_dif()
        questions= select_qst(dif)
        print(questions)
        print("**** jeu en construction ****")
    elif choix_mp == 2:
        print(var_file_qst)
        #var_filtre = list(filter(lambda x:x["niveau"] == "facile", var_file_qst))
        print("**** leaderboard en contruction ****")
    if choix_mp == 3:
        quitter = True
print("À la prochaine")