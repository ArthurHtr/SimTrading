from typing import List, Dict
from simtrading.backtest_engine.strategy.base import BaseStrategy
from simtrading.backtest_engine.strategy.context import StrategyContext
from simtrading.backtest_engine.entities.order_intent import OrderIntent
from simtrading.backtest_engine.entities.enums import Side, PositionSide

class SmaStrategy(BaseStrategy):
    """
    Stratégie de croisement de moyennes mobiles simples (SMA).
    
    Signaux :
    - Achat : SMA courte croise SMA longue à la hausse (Golden Cross)
    - Vente : SMA courte croise SMA longue à la baisse (Death Cross)
    """

    def __init__(
        self,
        short_period: int = 20,
        long_period: int = 50,
        quantity: float = 1.0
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
        
        for symbol in context.get_all_symbols():
            # Récupération des données historiques pour le calcul précédent
            lookback = self.long_period + 5
            closes = context.get_series(symbol, "close", limit=lookback)

            if len(closes) < lookback:
                continue

            # SMA actuelles (t)
            sma_short = self._calculate_sma(closes, self.short_period)
            sma_long = self._calculate_sma(closes, self.long_period)

            if sma_short is None or sma_long is None:
                continue

            # Calcul des SMA précédentes (t-1)
            # Note: On doit toujours les calculer manuellement car le décorateur ne stocke que l'instant t
            sma_short_prev = self._calculate_sma(closes[:-1], self.short_period)
            sma_long_prev = self._calculate_sma(closes[:-1], self.long_period)


            if None in (sma_short, sma_long, sma_short_prev, sma_long_prev):
                continue

            # Logique de trading (Croisement)
            position = context.get_position(symbol)
            current_qty = 0.0
            if position:
                if position.side == PositionSide.LONG:
                    current_qty = position.quantity
                elif position.side == PositionSide.SHORT:
                    current_qty = -position.quantity

            # Golden Cross (Achat)
            if sma_short_prev <= sma_long_prev and sma_short > sma_long:
                # On veut être LONG de self.quantity
                qty_to_trade = self.quantity - current_qty
                if qty_to_trade > 0:
                    order_intents.append(OrderIntent(symbol, Side.BUY, abs(qty_to_trade)))
            
            # Death Cross (Vente)
            elif sma_short_prev >= sma_long_prev and sma_short < sma_long:
                # On veut être SHORT de self.quantity (ou FLAT si on ne short pas, ici on short)
                target = -self.quantity
                qty_to_trade = target - current_qty
                if qty_to_trade < 0:
                    order_intents.append(OrderIntent(symbol, Side.SELL, abs(qty_to_trade)))
                    
        return order_intents
