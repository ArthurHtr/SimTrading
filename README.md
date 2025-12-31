# SimTrading - Plateforme de Backtesting & Trading Algorithmique

Bienvenue dans le dépôt officiel de démarrage pour **SimTrading**. Ce projet vous fournit la structure et les exemples nécessaires pour développer, tester et optimiser vos stratégies de trading en utilisant notre moteur Python performant `simtrading-engine` et notre plateforme de visualisation.

## 📚 Documentation & Ressources

- **Plateforme Web** : [https://simtrading.fr](https://simtrading.fr) (URL fictive pour l'exemple)
- **Documentation Engine** : [https://pypi.org/project/simtrading-engine/](https://pypi.org/project/simtrading-engine/)
- **Support** : contact@simtrading.fr

---

## 🚀 Les 3 Modes d'Utilisation

SimTrading est conçu pour s'adapter à votre flux de travail, du prototypage rapide à l'analyse approfondie.

### 1. Mode Local (Prototypage Rapide)
Idéal pour le développement initial. Vous exécutez vos backtests entièrement sur votre machine avec vos propres données (fichiers CSV, DataFrames Pandas).
- **Avantages** : Rapidité, confidentialité totale des données, pas de dépendance internet.
- **Fichier exemple** : `1_local_backtest.py`

### 2. Mode Local + Export (Visualisation Cloud)
Le meilleur des deux mondes. Vous exécutez le moteur localement (puissance de votre CPU) mais envoyez les résultats (trades, métriques, courbes) sur la plateforme SimTrading pour profiter des outils d'analyse visuelle avancés.
- **Avantages** : Puissance locale + Visualisation web, partage de résultats.
- **Fichier exemple** : `2_local_with_export.py`

### 3. Mode Plateforme (Cloud Run)
Vous configurez votre backtest sur l'interface web (période, symboles, capital) et lancez l'exécution. Le script Python récupère la configuration, exécute la stratégie et renvoie les résultats.
- **Avantages** : Centralisation, gestion des données de marché par la plateforme.
- **Fichier exemple** : `3_platform_backtest.py`

---

## 🛠️ Installation & Configuration

### Prérequis
- Python 3.9 ou supérieur
- Un compte sur SimTrading (pour les modes 2 et 3)

### 1. Création de l'environnement virtuel
Il est recommandé d'utiliser un environnement virtuel pour isoler les dépendances.

```bash
# Création de l'environnement (Linux/Mac)
python3 -m venv .venv
source .venv/bin/activate

# Création de l'environnement (Windows)
python -m venv .venv
.venv\Scripts\activate
```

### 2. Installation des dépendances
Installez le moteur de backtest via pip :

```bash
pip install simtrading-engine pandas
```

### 3. Configuration
Copiez le fichier d'exemple de configuration et ajoutez votre clé API (disponible dans vos paramètres sur la plateforme).

```bash
# Dans le fichier config/config.py
API_KEY = "votre_cle_api_ici"
```

---

## 📂 Structure du Projet

```
SimTrading/
├── config/                 # Fichiers de configuration (clés API, URLs)
│   └── config.py
├── example_data/           # Données exemples pour les tests locaux (CSV)
│   └── BTC-USD.csv
├── example_strategies/     # Vos stratégies de trading
│   └── sma_strategy.py
├── 1_local_backtest.py     # Script : Mode Local pur
├── 2_local_with_export.py  # Script : Mode Local avec Export
├── 3_platform_backtest.py  # Script : Mode Plateforme
└── README.md               # Ce fichier
```

## 📝 Exemple de Stratégie

Les stratégies doivent hériter de `BaseStrategy` et implémenter la méthode `on_bar`. Voir `example_strategies/sma_strategy.py` pour un exemple complet d'une stratégie de croisement de moyennes mobiles.

```python
class MyStrategy(BaseStrategy):
    def on_bar(self, context: StrategyContext) -> List[OrderIntent]:
        # Votre logique de trading ici
        return []
```

---
&copy; 2025 SimTrading. Tous droits réservés.
