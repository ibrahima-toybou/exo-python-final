import random
from abc import ABC, abstractmethod
from app.utils import ICON_MAGICIEN, ICON_ROI


class Personnage(ABC):
    """
    Classe de base Abstraite. Ne peut pas être instanciée.
    Définit le contrat (méthodes abstraites) et l'état (attributs) de base.
    """
    
    tour = 'MagicienBlanc' 
    
    def __init__(self, nom: str, frappes: list):
        self.__nom = nom
        self.__vie = 100
        self.__frappes = self._valider_frappes(frappes)
        self.__experience = 0
        self.__degats = 0

    #GETTERS et SETTERS 

    @property
    def nom(self):
        """Getter pour __nom."""
        return self.__nom

    @property
    def experience(self):
        """Getter pour __experience."""
        return self.__experience

    @experience.setter
    def experience(self, nouvelle_experience):
        """Setter pour __experience avec validation d'entrée."""
        if nouvelle_experience < 0:
            raise ValueError("L'expérience ne peut pas être négative.")
        self.__experience = nouvelle_experience

    @property
    def degats(self):
        return self.__degats

    @degats.setter
    def degats(self, nouveaux_degats):
        if nouveaux_degats < 0:
            raise ValueError("Les dégâts cumulés ne peuvent pas être négatifs.")
        self.__degats = nouveaux_degats
        
    @property
    def vie_restante(self) -> int:
        return self.__vie - self.__degats
    
    @property
    def vie(self) -> int:
        return self.__vie
    
    @property
    def frappes(self) -> list:
        return self.__frappes

    def _valider_frappes(self, frappes: list) -> list:
        """Méthode de validation interne (conventionnellement protégée)."""
        if not isinstance(frappes, list) or len(frappes) < 2:
            raise ValueError("Chaque personnage doit avoir au moins 2 types de frappes.")
        return frappes

    @abstractmethod
    def esquive(self) -> bool:
        """Méthode abstraite, doit être implémentée par les enfants."""
        pass 

    def reçoit_degat(self, adversaire: 'Personnage', force_frappe_recue: int) -> int:
        """Calcule et applique les dégâts reçus."""
    
        degats_pris = force_frappe_recue + adversaire.experience
        self.degats += degats_pris
        return degats_pris

    def frappe(self, cible: 'Personnage', frappe_choisie: dict) -> tuple[int, bool]:
        """Effectue une frappe sur la cible."""
        
        force = frappe_choisie["force"]
        exp_inc = frappe_choisie["exp_inc"]
        
        esquive_reussie = cible.esquive()

        if esquive_reussie:
            print(f"     L'attaque '{frappe_choisie['nom']}' du {self.nom} est esquivée par le {cible.nom}!")
            return 0, True
        else:
            degats_infliges = cible.reçoit_degat(self, force)
            self.experience += exp_inc
            
            print(f"     Le {self.nom} frappe le {cible.nom} avec '{frappe_choisie['nom']}' (Force: {force}, XP gagnée: +{exp_inc}).")
            return degats_infliges, False

class MagicienBlanc(Personnage):
    """Hérite et implémente 'esquive' (Polymorphisme)."""
    
    ICON = ICON_MAGICIEN 
    FRA_BASE = {"nom": "Boule de Lumière", "force": 15, "exp_inc": 2}
    FRA_SPEC = {"nom": "Sortilège d'Istar", "force": 25, "exp_inc": 5}
    
    def __init__(self, nom: str = "Magicien Blanc"):
        super().__init__(nom, [self.FRA_BASE, self.FRA_SPEC])
        
    def esquive(self) -> bool:
        """Chance d'esquive spécifique au Magicien (20%)."""
        return random.random() < 0.20 

class RoiSorcier(Personnage):
    """Hérite et implémente 'esquive' (Polymorphisme)."""
    
    ICON = ICON_ROI 
    FRA_BASE = {"nom": "Coup de Masse", "force": 18, "exp_inc": 1}
    FRA_SPEC = {"nom": "Souffle de Morgul", "force": 22, "exp_inc": 3}

    def __init__(self, nom: str = "Roi Sorcier"):
        super().__init__(nom, [self.FRA_BASE, self.FRA_SPEC])

    def esquive(self) -> bool:
        """Chance d'esquive spécifique au Roi Sorcier (10%)."""
        return random.random() < 0.10