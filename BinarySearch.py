def binarySearch(a,targetValue):

    first = 0
    last = len(a) - 1
    if targetValue in a:

        while first <= last:
            mid = (first + last) // 2
            if a[mid] == targetValue:
                return mid
            if targetValue < a[mid]:
                last = mid-1
            else:
                first = mid+1
    else:
        return -1

print(binarySearch([2, 3, 7, 7, 11, 15, 25],-5))




