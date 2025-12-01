def calculate_denominations(balance: float, available_denominations: dict) -> dict:
    """
    Calculate the denominations to return as balance
    """
    denominations = [500, 50, 20, 10, 5, 2, 1]
    result = {}
    remaining_balance = balance
    
    for denom in denominations:
        if denom <= remaining_balance and denom in available_denominations and available_denominations[denom] > 0:
            max_possible = int(remaining_balance // denom)
            count = min(available_denominations[denom], max_possible)
            if count > 0:
                result[denom] = count
                remaining_balance -= count * denom
                remaining_balance = round(remaining_balance, 2)
    
    return result