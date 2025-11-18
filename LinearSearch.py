arr = [12,8,9,11,5,11]
targetValue = 1
def linear(arr,target):

    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1

res = linear(arr,targetValue)
print(res)