import sys

def solution():
    arr.sort(reverse=True)

    max_sum = -sys.maxsize
    min_sum = sys.maxsize
    
    for i in range(3):
        s = arr[i] + arr[(6-1-i)]

        max_sum = max(max_sum, s)
        min_sum = min(min_sum, s)

    return max_sum - min_sum

arr = list(map(int, input().split()))[:6]

answer = solution()

print(answer)