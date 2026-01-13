import mesa
import time
from agents import VehicleAgent, ManagerAgent

class ParkingSpot:
    def __init__(self, unique_id, spot_type, distance):
        self.unique_id = unique_id
        self.spot_type = spot_type
        self.distance = distance
        self.occupant = None

class ParkingModel(mesa.Model):
    def __init__(self, mecanisme="Auction", num_spots=20):
        super().__init__()
        self.mecanisme = mecanisme
        self.current_id = 0
        self.liste_agents = []
        self.schedule = mesa.time.RandomActivation(self)
        
        # Métriques pour le livrable
        self.total_servis = 0
        self.cumul_distance = 0
        self.cumul_attente = 0

        # Initialisation du Manager
        self.manager = ManagerAgent(self.get_next_id(), self)
        self.schedule.add(self.manager)
        self.liste_agents.append(self.manager)
        
        # Création des 20 places
        self.places = []
        for i in range(num_spots):
            t = "electrique" if i < 5 else "standard"
            spot = ParkingSpot(self.get_next_id(), t, (i + 1) * 2)
            self.manager.places_libres.append(spot)
            self.places.append(spot)
        
        print(f"\n✅ Système Initialisé | Mode: {self.mecanisme}")

    def get_next_id(self):
        self.current_id += 1
        return self.current_id

    def enregistrer_metriques(self, distance, attente):
        self.total_servis += 1
        self.cumul_distance += distance
        self.cumul_attente += attente

    def step(self):
        # 1. Arrivées dynamiques
        if self.random.random() < 0.7: 
            v_type = "electrique" if self.random.random() < 0.2 else "standard"
            v = VehicleAgent(self.get_next_id(), self, v_type)
            self.schedule.add(v)
            self.liste_agents.append(v)
            print(f"🚗 [ENTRÉE] Véhicule {v.unique_id:02d} ({v_type}) Budget: {v.budget:.1f}€")
        
        # 2. Avancement de la simulation
        self.schedule.step()

        # 3. Affichage visuel dans le terminal
        self.afficher_grille_console()

    def afficher_grille_console(self):
        """ Affiche le parking en format texte """
        print("\n" + "═"*55)
        print(f" 🅿️  PARKING LIVE | TOUR: {self.schedule.steps:03d} | MODE: {self.mecanisme}")
        print("═"*55)
        
        lignes = ["", ""]
        for i, spot in enumerate(self.places):
            # Déterminer la rangée (A ou B)
            idx = 0 if i < 10 else 1
            
            # Déterminer le symbole de la place
            if spot.occupant:
                # Affichage de l'ID si occupé
                symbole = f"[{spot.occupant.unique_id:02d}]"
            else:
                # Affichage du type si libre
                if spot.spot_type == "electrique":
                    symbole = "[ E]"
                else:
                    symbole = "[ .]"
            
            lignes[idx] += symbole + " "

        print(f"Rangée A: {lignes[0]}")
        print(f"Rangée B: {lignes[1]}")
        print("─"*55)
        
        if self.total_servis > 0:
            moy = self.cumul_distance / self.total_servis
            print(f"📊 STATS: {self.total_servis} servis | Distance Moy: {moy:.2f}m")
        else:
            print("📊 STATS: En attente de véhicules...")
        
        print("═"*55 + "\n")
        time.sleep(0.8) # Petite pause pour la fluidité visuelle