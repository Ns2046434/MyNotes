def unboundedKnapsack(k, arr):
    dp = [False] * (k + 1)
    dp[0] = True
    
    for coin in arr: 
        for amount in range(coin, k + 1):
            if dp[amount - coin]:
                dp[amount] = True
    
    for i in range(k, -1, -1):
        if dp[i]:
            return i
    return 0 