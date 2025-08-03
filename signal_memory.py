import pandas as pd
import numpy as np

class SignalMemory:
    def __init__(self):
        self.memory = []

    def record_signal(self, strategy, entry_price, strike_price, pnl):
        self.memory.append({
            "Strategy": strategy,
            "Entry": entry_price,
            "Strike": strike_price,
            "PnL": pnl
        })

    def evaluate_signal(self, strategy, strike_price):
        past = [s for s in self.memory if s['Strategy'] == strategy]
        if not past:
            return "Unknown", 0.0

        strike_diffs = [abs(s['Strike'] - strike_price) for s in past]
        scores = [s['PnL'] for s in past]
        weighted_pnl = np.average(scores, weights=[max(1, 100 - diff) for diff in strike_diffs])

        if weighted_pnl >= 50:
            return "High Probability", weighted_pnl
        elif weighted_pnl >= 20:
            return "Medium Probability", weighted_pnl
        else:
            return "Low Probability", weighted_pnl
    