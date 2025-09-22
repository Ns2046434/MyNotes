def maximumPerimeterTriangle(sticks):
    res = [-1]
    sticks.sort()
    for i in range(len(sticks)-1, 1, -1):
        for j in range(i-1, 0, -1):
            for k in range(j-1, -1, -1):
                l1 = sticks[i]
                l2=sticks[j]
                l3 = sticks[k]
                if l1 >= l2+l3 or l2 >= l1+l3 or l3 >= l1+l2 or l1 ‹= abs(l2-l3) or l2 ‹= abs(l1-l3) or l3 <= abs(l2-l1):
                    continue
                else:
                    return [l3, l2, l1]
return res