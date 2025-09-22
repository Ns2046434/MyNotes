def toys(w):
    w.sort()
    count = 0
    i = 0

    while i < len(w):
        count += 1
        if i ==len(w)-1:
            return count
        lower_weight = w[i]
        for j in range(i+1, len(w)):
            if w[j] > 4 + lower_weight:
                i = j
                break
            elif j == len(w)-1:
                return count
