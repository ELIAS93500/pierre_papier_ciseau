import random
from app.models.game_model import CHOIX_POSSIBLES, REGLES
from app.services.input_service import demander_choix
from app.utils.print_utils import print_slow

def jouer():
    """Boucle principale du jeu"""
    score = {"humain": 0, "ordi": 0}

    print_slow("Bienvenue dans le jeu Pierre-Papier-Ciseau !\n")

    while True:
        choix_humain = demander_choix()

        if choix_humain == "stop":
            print_slow(f"\nFin de partie ! Score final : Vous {score['humain']} - Ordi {score['ordi']}\n")
            print_slow("Merci d'avoir joué, à bientôt ! 👋\n")
            break

        choix_ordi = random.choice(CHOIX_POSSIBLES)[0]
        print(f"L'ordinateur choisit : {choix_ordi}")

        if choix_humain == choix_ordi:
            print("Égalité !")
        elif REGLES[choix_humain] == choix_ordi:
            print("Vous gagnez ce tour !")
            score["humain"] += 1
        else:
            print("L'ordinateur gagne ce tour.")
            score["ordi"] += 1

        print(f"SCORE => Vous : {score['humain']} | Ordi : {score['ordi']}")
