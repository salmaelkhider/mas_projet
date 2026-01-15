# 🚗 Système Multi-Agents (MAS) : Smart Parking Allocation

Ce projet implémente une simulation de parking intelligent utilisant la bibliothèque **Mesa** en Python. L'objectif est de modéliser et comparer des stratégies d'allocation de ressources (places de parking) via des agents autonomes.

---

## 🏗️ Architecture du Système

Le système est basé sur trois types d'agents qui interagissent dans un environnement dynamique :

* **VehicleAgent (Agents Mobiles)** : Chaque véhicule possède un ID unique, un budget aléatoire (10€-50€) et une préférence de place. Ils naviguent de manière autonome vers leur cible.
* **ParkingSpotAgent (Agents Statiques)** : Représentent les places physiques (Standard, Handicap, VIP) avec des coordonnées $(x, y)$ spécifiques.
* **ParkingManagerAgent (Coordinateur)** : Arbitre l'accès aux places en fonction de la politique choisie (FCFS ou Auction).



---

## 🛠️ Mécanismes d'Allocation

Deux modes de gestion sont implémentés et comparables en temps réel :

1.  **FCFS (First-Come, First-Served)** : Attribution par ordre chronologique d'arrivée.
2.  **AUCTION (Enchères)** : Attribution basée sur la "disponibilité à payer" des agents. Les places les plus prisées (VIP ou proches de l'entrée) sont allouées aux budgets les plus élevés.

---

## 🚀 Installation et Lancement

1.  **Prérequis** :
    ```bash
    pip install mesa
    ```

2.  **Démarrage** :
    ```bash
    python run.py
    ```

3.  **Visualisation** : Accédez à l'interface via votre navigateur à l'adresse `http://127.0.0.1:8521/`.

---

## 📊 Analyse et Résultats

La simulation intègre un **DataCollector** qui suit deux métriques clés en temps réel :
* **Taux d'Occupation** : Progression du remplissage du parking étape par étape.
* **Revenus Totaux** : Somme des transactions effectuées, permettant de comparer la rentabilité du mode Auction par rapport au FCFS.



---

## 💡 Points Forts du Projet
* **Interactivité** : Modification du taux de trafic (`spawn_rate`) et du mode d'allocation via l'interface sans arrêter la simulation.
* **Décentralisation** : Chaque agent véhicule calcule son propre chemin, illustrant la puissance des systèmes multi-agents pour la Smart City.
* **Ordonnancement** : Utilisation de `RandomActivation` pour garantir l'équité des actions à chaque pas de temps (`Step`).