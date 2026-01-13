from mesa.visualization.modules import CanvasGrid, ChartModule
from mesa.visualization.ModularVisualization import ModularServer
from model import ParkingModel, ParkingSpot
from agents import VehicleAgent

def portrayal(agent):
    if agent is None:
        return

    # Représentation des places (ParkingSpot)
    if isinstance(agent, ParkingSpot):
        portrayal_data = {"Shape": "rect", "w": 0.9, "h": 0.9, "Filled": "true", "Layer": 0}
        # Vérification de l'attribut d'occupation (adaptez 'is_occupied' si nécessaire)
        if hasattr(agent, "is_occupied") and agent.is_occupied:
            portrayal_data["Color"] = "red"  # Place prise
        else:
            # Couleur selon le type de place
            spot_type = getattr(agent, "spot_type", "standard")
            portrayal_data["Color"] = "green" if spot_type == "electrique" else "lightgrey"
        return portrayal_data

    # Représentation des véhicules (VehicleAgent)
    elif isinstance(agent, VehicleAgent):
        return {"Shape": "circle", "r": 0.7, "Filled": "true", "Layer": 1, "Color": "blue"}

# Configuration de la grille visuelle (20x20)
# Assurez-vous que votre MultiGrid dans model.py fait aussi 20x20
grid = CanvasGrid(portrayal, 20, 20, 500, 500)

# Graphique pour la distance de marche moyenne
chart = ChartModule([{"Label": "Average Walking Distance", "Color": "Black"}])

# --- CORRECTION ICI ---
# On enlève "width" et "height" car votre modèle ne les attend pas en argument
model_params = {
    "mecanisme": "Auction" 
}
# ----------------------

server = ModularServer(
    ParkingModel, 
    [grid, chart], 
    "Smart Parking MAS - Mode Auction", 
    model_params
)

if __name__ == "__main__":
    server.port = 8521
    server.launch()