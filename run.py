from model import ParkingModel

# Créer le modèle en mode Auction
model = ParkingModel(mecanisme="Auction")

# Lancer 50 tours de simulation
for i in range(50):
    model.step()