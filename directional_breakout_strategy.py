import pandas as pd
import numpy as np
from strike_optimizer import optimize_strike

def directional_breakout_strategy(df, index_name=None):
    df['PrevHigh'] = df['High'].rolling(window=5).max().shift(1)
    df['PnL'] = 0.0

    for i in range(len(df) - 1):
        if pd.notnull(df['PrevHigh'].iloc[i]) and df['Close'].iloc[i] > df['PrevHigh'].iloc[i]:
            entry = df['Close'].iloc[i]
            exit = df['Close'].iloc[i + 1]

            if pd.notnull(entry) and pd.notnull(exit):
                expected_move = abs(exit - entry)
                strike_range = range(
                    int(round(entry - 200, -2)),
                    int(round(entry + 300, -2)) + 1,
                    50
                )
                premiums = {strike: 40.0 for strike in strike_range}

                best_strike, payoff = optimize_strike(
                    entry_price=entry,
                    expected_move=expected_move,
                    premiums=premiums,
                    direction="call"
                )

                df.at[i, 'PnL'] = payoff
                df.at[i, 'Signal'] = 1
                df.at[i, 'Action'] = 'Buy Call'
                df.at[i, 'Call_Strike'] = best_strike
                df.at[i, 'Put_Strike'] = None

                # Optional: tag horizon by delta
                horizon = 'Intraday' if best_strike - entry <= 100 else 'Swing/Weekly'
                df.at[i, 'Trade_Horizon'] = horizon

    df = df[df['PnL'] != 0.0].reset_index(drop=True)
    return df
