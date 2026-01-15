from mesa.visualization.modules import CanvasGrid, ChartModule
from mesa.visualization.ModularVisualization import ModularServer
from mesa.visualization import Slider, Choice 

from model import SmartParkingModel
from agents import VehicleAgent, ParkingSpotAgent

def agent_portrayal(agent):
    # --- VISUEL DES PLACES DE PARKING ---
    if isinstance(agent, ParkingSpotAgent):
        portrayal = {"Shape": "rect", "w": 0.8, "h": 0.8, "Filled": "true", "Layer": 0}
        if agent.is_occupied:
            portrayal["Color"] = "#FF4C4C" # Rouge (Occupé)
        else:
            # Couleurs selon le type
            if agent.spot_type == "VIP": portrayal["Color"] = "#FFD700" # Or
            elif agent.spot_type == "Handicap": portrayal["Color"] = "#3498DB" # Bleu
            else: portrayal["Color"] = "#2ECC71" # Vert (Standard)
        return portrayal

    # --- VISUEL DES VOITURES ---
    if isinstance(agent, VehicleAgent):
        # Une voiture est un cercle noir
        return {"Shape": "circle", "r": 0.6, "Filled": "true", "Color": "black", "Layer": 1, 
                "text": "🚗", "text_color": "white"}
        
    return {}

# Configuration de la Grille et des Graphiques
grid = CanvasGrid(agent_portrayal, 10, 10, 500, 500)
chart_occupancy = ChartModule([{"Label": "Occupancy", "Color": "Black"}], data_collector_name='datacollector')
chart_revenue = ChartModule([{"Label": "Revenue", "Color": "Green"}], data_collector_name='datacollector')

# Paramètres de l'interface (Slider et Menu)
model_params = {
    "spawn_rate": Slider("Trafic Rate", 0.2, 0.05, 0.9, 0.05),
    "mode": Choice("Mode", value="FCFS", choices=["FCFS", "AUCTION"], description="Mode de coordination"),
    "width": 10,
    "height": 10
}

server = ModularServer(SmartParkingModel,
                       [grid, chart_occupancy, chart_revenue],
                       "Smart Parking Simulation",
                       model_params)

server.port = 8521
server.launch()