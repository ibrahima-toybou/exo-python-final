import sys
from app.personnage import MagicienBlanc, RoiSorcier 
from app.combat import combat 

def main():
    """Fonction principale pour initialiser les objets et lancer la simulation."""
    print("Démarrage de la simulation de combat... (Digital Campus - POO Python)")

    try:
        magicien = MagicienBlanc(nom="Gandalf")
        roi_sorcier = RoiSorcier(nom="Nazgûl")
       
        combat(magicien, roi_sorcier)
        
    except ValueError as e:
        print(f"\n Erreur de configuration: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n Erreur inattendue durant l'exécution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()