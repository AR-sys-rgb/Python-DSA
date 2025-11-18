def arraySort(arr):
    lowest_value = arr[0]
    for i in range(1,len(arr)):
        if arr[i] < arr[0]:
            lowest_value=arr[i]
    return lowest_value

print(arraySort([7,2,3,4,0,-9]))
print(arraySort([0,2,3,-8,-5,-2-1]))
