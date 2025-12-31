from simtrading import run_platform_backtest
from example_strategies.sma_strategy import SmaStrategy
from config.config import API_KEY, SIMTRADING_URL

# ID du backtest créé sur l'interface web
# Remplacez ceci par l'ID que vous obtenez dans l'URL de votre backtest sur la plateforme
BACKTEST_ID = "remplacez_par_votre_id_backtest"

if __name__ == "__main__":
    print("=== Mode 3 : Platform Backtest (Cloud Run) ===")
    
    if API_KEY == "votre_cle_api_ici":
        print("⚠️  Erreur : Clé API manquante dans config/config.py")
        exit(1)

    if BACKTEST_ID == "remplacez_par_votre_id_backtest":
        print("⚠️  Erreur : Veuillez renseigner un BACKTEST_ID valide.")
        print("Créez un backtest sur la plateforme et copiez son ID.")
        exit(1)

    # 1. Initialisation de la stratégie
    # Note : Les paramètres de période peuvent être surchargés par la plateforme si configuré
    strategy = SmaStrategy(
        short_period=10,
        long_period=60,
        quantity=1.0
    )

    # 2. Lancement via le runner plateforme
    # Ce runner va :
    # - Récupérer la config du backtest (dates, symboles, capital) depuis l'API
    # - Télécharger les données de marché nécessaires
    # - Exécuter la stratégie
    # - Renvoyer les résultats au serveur
    print(f"Récupération de la configuration pour le backtest {BACKTEST_ID}...")
    
    try:
        final_results = run_platform_backtest(
            backtest_id=BACKTEST_ID,
            api_key=API_KEY,
            base_url=SIMTRADING_URL,
            strategy=strategy,
            save_results_locally=True,
            output_dir="backtest_results_cloud",
            verbose=True,
            export_to_server=True
        )
        
        print("\n=== Succès ===")
        print(f"Backtest {BACKTEST_ID} terminé.")
        print(f"Performance : {final_results.total_return_percentage:.2f} %")
        
    except Exception as e:
        print(f"\n❌ Une erreur est survenue : {e}")
