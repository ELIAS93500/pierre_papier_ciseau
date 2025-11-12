import time

def print_slow(texte):
    """Affiche le texte lettre par lettre"""
    for lettre in texte:
        print(lettre, end="", flush=True)
        time.sleep(0.03)
