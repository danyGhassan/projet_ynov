# Ynov Basket – Projet Compensatoire B2

Application web locale en **Python (Flask)** permettant de consulter les données NBA via l’API [balldontlie.io](https://www.balldontlie.io/).  
Le projet comprend un système d’authentification (login + création de compte) et trois vues principales : **Joueurs**, **Équipes**, **Matchs**.

---

## Installation

### 1. Prérequis
- Python **3.10+**
- pip (gestionnaire de paquets Python)

### 2. installer
```bash
pip install -r requirements.txt
```

### 3.Variables d’environnement

Créer un fichier .env à la racine du projet avec :

```
FLASK_SECRET_KEY=remplacez_par_une_valeur_unique
BALLDONTLIE_API_KEY=votre_cle_api
```

### 4. Lancer le projet : 

```
python run.py
```

Le site est accessible sur http://127.0.0.1:5000


