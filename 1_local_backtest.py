import os
import csv
from simtrading import run_custom_backtest
from simtrading import Candle
from example_strategies.sma_strategy import SmaStrategy

# --- Configuration ---
# Liste des symboles à backtester avec leurs fichiers CSV correspondants
SYMBOLS_CONFIG = [
    {"symbol": "BTC-USD", "file": "example_data/BTC-USD.csv"},
    {"symbol": "ETH-USD", "file": "example_data/ETH-USD.csv"},
    {"symbol": "AAPL", "file": "example_data/AAPL.csv"},
    {"symbol": "TSLA", "file": "example_data/TSLA.csv"}
]

def load_candles_from_csv(file_path, symbol):
    """Charge les bougies depuis un fichier CSV local."""
    candles = []
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Fichier CSV introuvable : {file_path}")
        
    print(f"Chargement des données pour {symbol} depuis {file_path}...")
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Adaptation selon le format de votre CSV
            candles.append(Candle(
                symbol=symbol,
                timestamp=int(row['timestamp']),
                date=row['date'],
                open=float(row['open']),
                high=float(row['high']),
                low=float(row['low']),
                close=float(row['close']),
                volume=float(row['volume'])
            ))
    return candles

if __name__ == "__main__":
    print("=== Mode 1 : Backtest Local (Prototypage) ===")
    
    # 1. Chargement des données pour tous les symboles
    candles_by_symbol = {}
    
    try:
        for item in SYMBOLS_CONFIG:
            symbol = item["symbol"]
            file_path = item["file"]
            candles = load_candles_from_csv(file_path, symbol)
            candles_by_symbol[symbol] = candles
            print(f"✅ {len(candles)} bougies chargées pour {symbol}.")
            
    except Exception as e:
        print(f"❌ Erreur lors du chargement des données : {e}")
        exit(1)

    # 2. Initialisation de la stratégie
    # La stratégie SMA va s'appliquer indépendamment sur chaque symbole
    strategy = SmaStrategy(
        short_period=3,  # Périodes courtes pour l'exemple (peu de données)
        long_period=5,
        quantity=0.1 # Quantité fixe par trade (attention, 0.1 AAPL n'est pas possible en réalité, mais ok pour simu)
    )

    # 3. Exécution du backtest
    print("Lancement du backtest multi-symboles...")
    results = run_custom_backtest(
        initial_cash=100_000.0, # Capital plus élevé pour traiter plusieurs actifs
        strategy=strategy,
        fee_rate=0.001, # 0.1% de frais
        margin_requirement=1.0,
        candles_by_symbol=candles_by_symbol, # On passe le dictionnaire complet
        save_results_locally=True,
        output_dir="backtest_results_local",
        verbose=True,
        export_to_server=False # Pas d'export en mode local pur
    )

    # 4. Affichage des résultats
    # Vous trouverez les résultats détaillés dans le dossier backtest_results_local
