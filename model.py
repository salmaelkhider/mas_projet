from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector
from agents import VehicleAgent, ParkingSpotAgent, ParkingManagerAgent
import random

class SmartParkingModel(Model):
    def __init__(self, width=10, height=10, spawn_rate=0.2, mode="FCFS"):
        print(f"\n--- 🏗️  INITIALISATION DU PARKING (Mode: {mode}) ---\n")
        self.width = width
        self.height = height
        self.spawn_rate = spawn_rate
        self.mode = mode 
        
        self.schedule = RandomActivation(self)
        self.grid = MultiGrid(width, height, torus=False)
        
        # Scores
        self.total_revenue = 0
        self.total_walking_distance = 0
        self.vehicle_count = 0
        self.grid_agents = {} 

        # 1. Création des Places
        spot_id = 0
        for x in range(1, width-1):
            for y in range(1, height-1):
                p_type = random.choice(["Standard", "Standard", "Handicap", "VIP"]) 
                spot = ParkingSpotAgent(f"Place_{spot_id}", self, p_type, (x,y))
                self.grid.place_agent(spot, (x,y))
                self.schedule.add(spot)
                self.grid_agents[f"Place_{spot_id}"] = spot
                spot_id += 1

        # 2. Manager
        self.manager = ParkingManagerAgent("Manager", self)
        if mode == "AUCTION":
            self.schedule.add(self.manager)

        # 3. Collecte de données pour les graphiques
        self.datacollector = DataCollector(
            model_reporters={
                "Occupancy": self.get_occupancy_rate,
                "Revenue": lambda m: m.total_revenue
            }
        )

    def step(self):
        # Création aléatoire de voitures
        if random.random() < self.spawn_rate:
            vid = f"Voiture_{self.vehicle_count}"
            budget = random.randint(10, 50)
            print(f"\n🆕 🚗 {vid} entre dans le parking (Budget: {budget}€)")
            
            v = VehicleAgent(vid, self, budget=budget, preferred_type="Standard")
            start_pos = (0, 0) 
            self.grid.place_agent(v, start_pos)
            self.schedule.add(v)
            self.vehicle_count += 1

        self.datacollector.collect(self)
        self.schedule.step()

    def get_occupancy_rate(self):
        spots = [a for a in self.schedule.agents if isinstance(a, ParkingSpotAgent)]
        occupied = sum([1 for s in spots if s.is_occupied])
        return (occupied / len(spots)) * 100 if spots else 0