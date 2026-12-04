
def coin_change(coins, amount):

    coins.sort(reverse=True)

    selected_coins = []

    for coin in coins:
        while amount >= coin:
            amount -= coin
            selected_coins.append(coin)

    if amount != 0:
        return None

    return selected_coins


coins = [1, 2, 5, 10, 20, 50, 100]
amount = 87

result = coin_change(coins, amount)

if result is not None:
    print("Selected Coins:", result)
    print("Minimum Coins:", len(result))
else:
    print("Exact amount cannot be formed")
