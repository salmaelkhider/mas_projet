import mesa
import random

class VehicleAgent(mesa.Agent):
    def __init__(self, unique_id, model, pref_type="standard"):
        # CORRECTION : On passe l'ID et le modèle à la classe parente
        super().__init__(unique_id, model)
        self.pref_type = pref_type
        self.spot_attribue = None
        self.temps_attente = 0
        
        # Attributs pour l'enchère
        self.budget = random.uniform(10, 50) # Utilisé pour l'affichage console
        self.willingness_to_pay = self.budget
        self.temps_restant = random.randint(3, 8)

    def step(self):
        if not self.spot_attribue:
            self.temps_attente += 1
            # Demande de place au Manager
            self.spot_attribue = self.model.manager.traiter_demande(self)
            
            if self.spot_attribue:
                # Marquer la place comme occupée pour le visuel
                self.spot_attribue.occupant = self
                print(f"✅ [SUCCÈS] Véhicule {self.unique_id} -> Place {self.spot_attribue.unique_id}")
                self.model.enregistrer_metriques(self.spot_attribue.distance, self.temps_attente)
        else:
            # Le véhicule est garé, il attend son heure de départ
            self.temps_restant -= 1
            if self.temps_restant <= 0:
                print(f"💨 [DÉPART] Véhicule {self.unique_id} libère la Place {self.spot_attribue.unique_id}")
                self.model.manager.liberer_place(self.spot_attribue)
                # On retire l'agent de la simulation
                self.model.schedule.remove(self)
                if self in self.model.liste_agents:
                    self.model.liste_agents.remove(self)

class ManagerAgent(mesa.Agent):
    def __init__(self, unique_id, model):
        # CORRECTION : On passe l'ID et le modèle
        super().__init__(unique_id, model)
        self.places_libres = []

    def traiter_demande(self, vehicule):
        if not self.places_libres: 
            return None

        # MECANISME : Auction (Enchères)
        if self.model.mecanisme == "Auction":
            # Le véhicule ne gagne la place que s'il a un budget suffisant
            if vehicule.willingness_to_pay > 25: 
                # On lui donne la place la plus proche (tri par distance)
                self.places_libres.sort(key=lambda x: x.distance)
                return self.places_libres.pop(0)
            return None
        
        # MECANISME : FCFS (Premier arrivé, premier servi)
        else:
            return self.places_libres.pop(0)

    def liberer_place(self, place):
        place.occupant = None # Libérer la place pour le visuel
        self.places_libres.append(place)

    def step(self):
        pass