import pandas as pd
import numpy as np
from strike_optimizer import optimize_strike

def protective_put_strategy(df, index_name=None):
    df['PnL'] = 0.0

    for i in range(len(df) - 1):
        entry = df['Close'].iloc[i]
        exit = df['Close'].iloc[i + 1]

        if pd.notnull(entry) and pd.notnull(exit):
            expected_move = entry - exit
            strike_range = range(
                int(round(entry - 300, -2)),
                int(round(entry + 100, -2)) + 1,
                50
            )
            premiums = {strike: 40.0 for strike in strike_range}

            put_strike, payoff = optimize_strike(entry, expected_move, premiums, direction="put")

            df.at[i, 'PnL'] = payoff
            df.at[i, 'Signal'] = 1
            df.at[i, 'Action'] = 'Protective Put'
            df.at[i, 'Put_Strike'] = put_strike
            df.at[i, 'Call_Strike'] = None

    df = df[df['PnL'] != 0.0].reset_index(drop=True)
    return df
