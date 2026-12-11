def solution(X, Y):
    answer = 0
    for i in range(X, Y+1):
        arr = list(map(int,list(str(i))))
        cnt = 0
        for j in range(0, 10):
            cnt = max(cnt, arr.count(j))
        if len(arr) - cnt == 1: answer += 1
    return answer

X, Y = map(int, input().split())

answer = solution(X, Y)

print(answer)