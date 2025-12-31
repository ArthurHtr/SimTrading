from typing import List
from simtrading.backtest_engine.strategy.base import BaseStrategy
from simtrading.backtest_engine.strategy.context import StrategyContext
from simtrading.backtest_engine.entities.order_intent import OrderIntent
from simtrading.backtest_engine.entities.enums import Side

class SmaStrategy(BaseStrategy):
    """
    Stratégie simple de croisement de moyennes mobiles (SMA).
    
    Logique :
    - Achat (Long) quand la SMA courte croise au-dessus de la SMA longue.
    - Vente (Close) quand la SMA courte croise en-dessous de la SMA longue.
    """

    def __init__(
        self,
        short_period: int = 10,
        long_period: int = 20,
        quantity: float = 0.1
    ):
        self.short_period = short_period
        self.long_period = long_period
        self.quantity = quantity

    def _calculate_sma(self, data: List[float], period: int) -> float:
        if len(data) < period:
            return None
        return sum(data[-period:]) / period

    def on_bar(self, context: StrategyContext) -> List[OrderIntent]:
        order_intents = []
        
        # On itère sur tous les symboles disponibles (ex: BTC-USD)
        for symbol in context.get_all_symbols():
            # Récupération des prix de clôture historiques
            # On prend un peu plus de données que nécessaire pour être sûr
            lookback = self.long_period + 5
            closes = context.get_series(symbol, "close", limit=lookback)

            if len(closes) < lookback:
                continue

            # Calcul des SMA actuelles (t)
            sma_short = self._calculate_sma(closes, self.short_period)
            sma_long = self._calculate_sma(closes, self.long_period)

            if sma_short is None or sma_long is None:
                continue

            # Calcul des SMA précédentes (t-1) pour détecter le croisement
            closes_prev = closes[:-1]
            sma_short_prev = self._calculate_sma(closes_prev, self.short_period)
            sma_long_prev = self._calculate_sma(closes_prev, self.long_period)

            if sma_short_prev is None or sma_long_prev is None:
                continue

            # --- Logique de Trading ---
            
            # Golden Cross : SMA courte passe au-dessus de SMA longue -> ACHAT
            if sma_short_prev <= sma_long_prev and sma_short > sma_long:
                # On vérifie si on n'a pas déjà une position
                current_position = context.get_position(symbol)
                if not current_position:
                    order_intents.append(OrderIntent(
                        symbol=symbol,
                        side=Side.BUY,
                        quantity=self.quantity,
                        price=None # Market Order
                    ))

            # Death Cross : SMA courte passe en-dessous de SMA longue -> VENTE
            elif sma_short_prev >= sma_long_prev and sma_short < sma_long:
                # On vérifie si on a une position à fermer
                current_position = context.get_position(symbol)
                if current_position and current_position.quantity > 0:
                    order_intents.append(OrderIntent(
                        symbol=symbol,
                        side=Side.SELL,
                        quantity=current_position.quantity, # On ferme tout
                        price=None # Market Order
                    ))

        return order_intents
