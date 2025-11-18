def insertionSort(li):
    for ind in range(1,len(li)):
        if li[ind] < li[0]:
            removeInd = li.index(li[ind])
            remItem = li.pop(removeInd)
            li.insert(0, remItem)
        else:
            for i in range(ind):
                if (li[ind] > li[i] and li[ind] < li[i+1]):
                    removeIndex = li.index(li[ind])
                    item = li.pop(removeIndex)
                    li.insert(i+1, item)
    return li

print(insertionSort([7,12,9,11,3]))
print(insertionSort([5,4,3,2,1,9]))
print(insertionSort([9,0,4,3,2,1,-1,-2,-3,-4]))