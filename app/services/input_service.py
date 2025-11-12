from app.models.game_model import CHOIX_POSSIBLES

def demander_choix():
    """Demande le choix du joueur avec vérification"""
    while True:
        choix = input("\nTon choix (pierre/papier/ciseau ou stop pour quitter) : ").lower().strip()
        if choix in [c[0] for c in CHOIX_POSSIBLES] or choix == "stop":
            return choix
        else:
            print(" Entrée invalide, réessaie (pierre, papier, ciseau ou stop).")
