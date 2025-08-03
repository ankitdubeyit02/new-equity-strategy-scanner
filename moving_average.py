import pandas as pd
import numpy as np
from strike_optimizer import optimize_strike

def ma_crossover_strategy(df, index_name=None):
    df['MA_5'] = df['Close'].rolling(window=5).mean()
    df['MA_20'] = df['Close'].rolling(window=20).mean()
    df['PnL'] = 0.0

    for i in range(len(df) - 1):
        if pd.notnull(df['MA_5'].iloc[i]) and pd.notnull(df['MA_20'].iloc[i]):
            if df['MA_5'].iloc[i] > df['MA_20'].iloc[i]:
                entry = df['Close'].iloc[i]
                exit = df['Close'].iloc[i + 1]

                if pd.notnull(entry) and pd.notnull(exit):
                    # Simulate expected move and premiums
                    expected_move = abs(exit - entry)
                    strike_range = range(
                        int(round(entry - 200, -2)),
                        int(round(entry + 200, -2)) + 1,
                        50
                    )
                    premiums = {strike: 40.0 for strike in strike_range}

                    # Get best strike from optimizer
                    best_strike, optimized_pnl = optimize_strike(
                        entry_price=entry,
                        expected_move=expected_move,
                        premiums=premiums,
                        direction="call"
                    )

                    df.at[i, 'PnL'] = optimized_pnl
                    df.at[i, 'Signal'] = 1
                    df.at[i, 'Action'] = 'Buy Call'
                    df.at[i, 'Call_Strike'] = best_strike
                    df.at[i, 'Put_Strike'] = None

    df = df[df['PnL'] != 0.0].reset_index(drop=True)
    return df
