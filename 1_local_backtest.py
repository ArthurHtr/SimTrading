import os
import csv
from simtrading.runners.custom_runner import run_custom_backtest
from simtrading.backtest_engine.entities.candle import Candle
from example_strategies.sma_strategy import SmaStrategy

# --- Configuration ---
CSV_FILE_PATH = "example_data/BTC-USD.csv"
SYMBOL_NAME = "BTC-USD"

def load_candles_from_csv(file_path, symbol):
    """Charge les bougies depuis un fichier CSV local."""
    candles = []
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Fichier CSV introuvable : {file_path}")
        
    print(f"Chargement des données depuis {file_path}...")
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
    
    # 1. Chargement des données
    try:
        candles = load_candles_from_csv(CSV_FILE_PATH, SYMBOL_NAME)
        print(f"✅ {len(candles)} bougies chargées pour {SYMBOL_NAME}.")
    except Exception as e:
        print(f"❌ Erreur lors du chargement des données : {e}")
        exit(1)

    # 2. Initialisation de la stratégie
    strategy = SmaStrategy(
        short_period=3,  # Périodes courtes pour l'exemple (peu de données)
        long_period=5,
        quantity=0.1
    )

    # 3. Exécution du backtest
    print("Lancement du backtest...")
    results = run_custom_backtest(
        initial_cash=10_000.0,
        strategy=strategy,
        fee_rate=0.001, # 0.1% de frais
        margin_requirement=1.0,
        candles_by_symbol={SYMBOL_NAME: candles},
        save_results_locally=True,
        output_dir="backtest_results_local",
        verbose=True,
        export_to_server=False # Pas d'export en mode local pur
    )

    # 4. Affichage rapide des résultats
    print("\n=== Résultats du Backtest ===")
    print(f"Capital Final : {results.final_equity:.2f} $")
    print(f"Performance   : {results.total_return_percentage:.2f} %")
    print(f"Trades Total  : {results.total_trades}")
    print(f"Win Rate      : {results.win_rate:.2f} %")
    print(f"Max Drawdown  : {results.max_drawdown_percentage:.2f} %")
    print("=============================")
