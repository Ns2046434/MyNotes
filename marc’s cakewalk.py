def marcsCakewalk(calorie):
    calorie = sorted(calorie,reverse=True)
    long = 0
    for j in range(0,len(calorie)):
        long = long + (calorie[j] * 2**j)
    return long
