from mesa import Agent

class ParkingSpotAgent(Agent):
    """ 🅿️ Agent Place de Parking """
    def __init__(self, unique_id, model, spot_type="Standard", pos=(0,0)):
        super().__init__(unique_id, model)
        self.spot_type = spot_type
        self.is_occupied = False
        self.pos = pos
        self.distance_to_exit = abs(pos[0]) + abs(pos[1]) 
        # Prix de base selon le type
        self.base_price = 5 if spot_type == "Standard" else 10 

class ParkingManagerAgent(Agent):
    """ 👨‍💼 Le Manager (Commissaire-priseur) """
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model)
        self.bids = {} 

    def step(self):
        # --- PHASE DE RÉSOLUTION DES ENCHÈRES ---
        for spot_id, bid_list in self.bids.items():
            spot = self.model.grid_agents[spot_id]
            if spot.is_occupied: continue
            
            # Trier les offres : La plus haute gagne
            if bid_list:
                bid_list.sort(key=lambda x: x[1], reverse=True)
                winner, highest_bid = bid_list[0]
                
                # Règle de Vickrey : On paie le prix du 2ème !
                price_to_pay = bid_list[1][1] if len(bid_list) > 1 else spot.base_price
                
                print(f"   ⚖️  RÉSULTAT: {winner.unique_id} gagne la place {spot_id}!")
                print(f"   💸  Prix payé: {price_to_pay}€ (au lieu de {highest_bid}€)")
                
                winner.allocate_spot(spot, price_to_pay)
                
        self.bids = {} 

    def receive_bid(self, vehicle, spot, amount):
        if spot.unique_id not in self.bids:
            self.bids[spot.unique_id] = []
        self.bids[spot.unique_id].append((vehicle, amount))

class VehicleAgent(Agent):
    """ 🚗 La Voiture """
    def __init__(self, unique_id, model, budget, preferred_type):
        super().__init__(unique_id, model)
        self.budget = budget
        self.preferred_type = preferred_type
        self.state = "SEARCHING" 
        self.target_spot = None

    def step(self):
        if self.state == "PARKED":
            return
        
        if self.state == "MOVING":
            self.move_towards_target()
        
        if self.state == "SEARCHING":
            if self.model.mode == "FCFS":
                self.behavior_fcfs()
            elif self.model.mode == "AUCTION":
                self.behavior_auction()

    def behavior_fcfs(self):
        """ Mode Premier Arrivé, Premier Servi """
        # Chercher toutes les places libres
        avail_spots = [a for a in self.model.schedule.agents if isinstance(a, ParkingSpotAgent) and not a.is_occupied]
        
        # Filtrer (Standard accepte tout, VIP veut VIP)
        valid_spots = [s for s in avail_spots if s.spot_type == self.preferred_type or self.preferred_type == "Standard"]
        
        if valid_spots:
            # Choisir la plus proche
            valid_spots.sort(key=lambda s: abs(self.pos[0]-s.pos[0]) + abs(self.pos[1]-s.pos[1]))
            best_spot = valid_spots[0]
            print(f"🏃 {self.unique_id} (FCFS) fonce vers la place {best_spot.unique_id}")
            self.allocate_spot(best_spot, price=0)

    def behavior_auction(self):
        """ Mode Enchères """
        avail_spots = [a for a in self.model.schedule.agents if isinstance(a, ParkingSpotAgent) and not a.is_occupied]
        
        for spot in avail_spots:
            # Calcul : Est-ce que ça vaut le coup ?
            utility = self.budget - spot.base_price - spot.distance_to_exit
            
            if utility > 0:
                print(f"🙋 {self.unique_id} propose {self.budget}€ pour {spot.unique_id}")
                self.model.manager.receive_bid(self, spot, self.budget)

    def allocate_spot(self, spot, price):
        self.target_spot = spot
        spot.is_occupied = True
        self.state = "MOVING"
        self.model.total_revenue += price

    def move_towards_target(self):
        x, y = self.pos
        tx, ty = self.target_spot.pos
        
        # Logique de déplacement simple
        if x < tx: x += 1
        elif x > tx: x -= 1
        elif y < ty: y += 1
        elif y > ty: y -= 1
        
        self.model.grid.move_agent(self, (x, y))
        
        if (x, y) == (tx, ty):
            self.state = "PARKED"
            self.model.total_walking_distance += self.target_spot.distance_to_exit
            print(f"✅ 🅿️  {self.unique_id} EST GARÉ à la position {self.pos} !")