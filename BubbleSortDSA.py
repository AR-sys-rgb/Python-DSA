def bubbleSort(arr):

    for j in range(len(arr)-1):
        for i in range(len(arr)-1):
            if arr[i+1] < arr[i]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]

    return arr

print(bubbleSort([-9,0,-10,-11,-1,30,11,100,45,-8,8,4,-99]))
print(bubbleSort([10,9,8,7,6,5,0,1,2,3,4]))












