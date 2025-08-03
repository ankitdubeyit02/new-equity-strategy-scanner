import pandas as pd
import numpy as np
from strike_optimizer import optimize_strike

def straddle_strategy(df, index_name=None):
    df['PnL'] = 0.0

    for i in range(len(df) - 1):
        entry = df['Close'].iloc[i]
        exit = df['Close'].iloc[i + 1]

        if pd.notnull(entry) and pd.notnull(exit):
            expected_move = abs(exit - entry)
            strike_range = range(
                int(round(entry - 200, -2)),
                int(round(entry + 200, -2)) + 1,
                50
            )
            premiums = {strike: 40.0 for strike in strike_range}

            # Optimize strike for both legs
            strike, payoff = optimize_strike(entry, expected_move, premiums, direction="call")
            df.at[i, 'PnL'] = payoff
            df.at[i, 'Signal'] = 1
            df.at[i, 'Action'] = 'Straddle'
            df.at[i, 'Call_Strike'] = strike
            df.at[i, 'Put_Strike'] = strike

    df = df[df['PnL'] != 0.0].reset_index(drop=True)
    return df
