def minimumAbsoluteDifference(arr):
    dif = abs(arr[0]-arr[1])
    for i in range(0, len(arr)-1):
        for j in range(i+1, len(arr)):
            temp = abs(arr[i]-arr[j])
            if temp<dif:
                dif = temp
    return dif

''' quello del prof (nessuno dei due funziona su tutti i casi)
def minimumAbsoluteDifference(arr):
   min_value = 1000
   for i in range(0, len(arr)):
       for j in range (i, len(arr)):
           if i == j: continue
           if abs(arr[i] - arr[j]) < min_value:
               min_value = abs(arr[i] - arr[j])
   return min_value
'''