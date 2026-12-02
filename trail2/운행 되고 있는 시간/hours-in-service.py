import sys
def solution(N):


    answer = 0
    for i in range(N):
        work = [0] * 1001
        for j in range(N):
            if i == j: continue
            s, e = w[j][0], w[j][1]
            for k in range(s, e):
                work[k] += 1
        cnt = 0
        for v in work:
            if v >= 1:cnt+=1
        if cnt > answer:
            answer = cnt

    return answer


N = int(input())

w = []

for _ in range(N):
    w.append(tuple(map(int, input().split())))

answer = solution(N)

print(answer)