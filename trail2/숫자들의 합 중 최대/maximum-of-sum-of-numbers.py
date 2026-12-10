import sys
def solution(X, Y):
    answer = -sys.maxsize

    for i in range(X, Y+1):
        s =  sum(list(map(int, list(str(i)))))
        answer = max(answer, s)

    return answer

X, Y = map(int, input().split())

answer = solution(X,Y)

print(answer)