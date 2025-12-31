import os
import csv
from simtrading import run_custom_backtest
from simtrading import Candle
from example_strategies.sma_strategy import SmaStrategy
from config.config import API_KEY, SIMTRADING_URL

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
    print("=== Mode 2 : Backtest Local + Export Cloud ===")
    
    if API_KEY == "votre_cle_api_ici":
        print("⚠️  ATTENTION : Vous n'avez pas configuré votre clé API dans config/config.py")
        print("L'export vers le serveur échouera probablement.")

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
    strategy = SmaStrategy(
        short_period=3,
        long_period=5,
        quantity=0.1
    )

    # 3. Exécution du backtest AVEC export
    print("Lancement du backtest et envoi des résultats...")
    results = run_custom_backtest(
        initial_cash=100_000.0,
        strategy=strategy,
        fee_rate=0.001,
        margin_requirement=1.0,
        candles_by_symbol=candles_by_symbol,
        save_results_locally=True,
        output_dir="backtest_results_export",
        verbose=True,
        
        # --- Configuration de l'export ---
        export_to_server=True,
        api_key=API_KEY,
        base_url=SIMTRADING_URL
    )

    # 4. Affichage des résultats    
    # Résultats exportés vers la plateforme SimTrading et dans le dossier local 'backtest_results_export'.
    # Connectez-vous à votre dashboard pour voir les graphiques.
