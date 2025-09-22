def maximumToys(prices, k):
    prices.sort()
    s = 0
    count = 0
    for price in prices:
        if s + price > k:
            return count
        else:
            count = count + 1
            s = s + price
