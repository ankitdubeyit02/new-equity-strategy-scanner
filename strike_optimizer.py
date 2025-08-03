import numpy as np

def optimize_strike(entry_price, expected_move, premiums, direction="call", offsets=None):
    if offsets is None:
        offsets = [0, 50, 100, 150, 200]

    best_strike = None
    best_payoff = -np.inf

    for offset in offsets:
        strike = round(entry_price + offset if direction == "call" else entry_price - offset, -2)
        premium = premiums.get(strike, 40.0)  # fallback premium
        simulated_price = entry_price + expected_move if direction == "call" else entry_price - expected_move
        payoff = max(simulated_price - strike, 0) - premium if direction == "call" else max(strike - simulated_price, 0) - premium

        if payoff > best_payoff:
            best_payoff = payoff
            best_strike = strike

    return best_strike, round(best_payoff, 2)
