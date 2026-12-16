def solution(X, Y):
    answer = 0

    for i in range(X, Y+1):
        arr = list(map(int, list(str(i))))
        count = len(arr)//2
        flag = True
        for j in range(count):
            if arr[j] != arr[(len(arr)-1-j)]:
                flag = False
                break
        if flag: answer += 1
    return answer

X, Y = map(int, input().split())

answer = solution(X, Y)

print(answer)