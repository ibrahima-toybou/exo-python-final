import random
import time
from app.personnage import Personnage, MagicienBlanc
from app.utils import COULEUR_MAGICIEN, COULEUR_ROI, RESET_COULEUR

def afficher_stats(personnage: Personnage) -> None:
    """Affiche la vie restante et l'expérience d'un personnage."""
    couleur = COULEUR_MAGICIEN if isinstance(personnage, MagicienBlanc) else COULEUR_ROI
    print(f"    {couleur}{personnage.ICON} {personnage.nom}{RESET_COULEUR} | "
          f"Vie Restante: {personnage.vie_restante}/{personnage.vie} | "
          f"Expérience: {personnage.experience}")

def combat(j1: Personnage, j2: Personnage) -> None:
    """Simule le combat entre deux personnages jusqu'à ce qu'un vainqueur soit déterminé."""
    
    print("---  DÉBUT DU COMBAT  ---")
    
    attaquant = j1
    cible = j2
    tour_compteur = 1

    while j1.vie_restante > 0 and j2.vie_restante > 0:
        print(f"\n--- TOUR {tour_compteur} : C'est au tour de {attaquant.nom} ---")
        
        if random.random() < 0.7:
            frappe_choisie = attaquant.frappes[0] 
        else:
            frappe_choisie = attaquant.frappes[1] 
  
        degats_infliges, esquive_reussie = attaquant.frappe(cible, frappe_choisie)
        
        if not esquive_reussie:
            print(f"      {cible.nom} reçoit {degats_infliges} dégâts.")
        
        afficher_stats(attaquant)
        afficher_stats(cible)

        if cible.vie_restante <= 0:
            print(f"\n---  FIN DU COMBAT  ---")
            print(f" {cible.nom} (Vie: {cible.vie_restante}/{cible.vie}) a été vaincu!")
            print(f"Le VAINQUEUR est {attaquant.nom} ! ")
            return
        
        attaquant, cible = cible, attaquant
        Personnage.tour = attaquant.nom 
        time.sleep(0.5) 
        tour_compteur += 1