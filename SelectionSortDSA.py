def selectionSort(li):
    for i in range(0,len(li)):

        lowest = li[i]
        for j in range(i+1,len(li)):
            if li[j] < lowest:
                lowest = li[j]
        lowestIndex = li.index(lowest)
        removeItem = li.pop(lowestIndex)
        li.insert(i,removeItem)
    return li

print(selectionSort([ 13, 12, 9, 11, 3,4,5,8,2]))
print(selectionSort([10,100,-2,-5,0,-6,-9,99,34]))
print(selectionSort([3,2,1]))





