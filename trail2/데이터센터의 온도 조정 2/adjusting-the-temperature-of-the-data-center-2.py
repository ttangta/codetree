import sys
def solution(N):
    max_v = -sys.maxsize

    answer = 0

    for i in range(N):
        if max_v < arr[i][1] : max_v = arr[i][1]
    
    for i in range(-1, max_v+2): # 온도
        # 각 장비의 온도 선호 온도와 비교
        s = 0
        for j in range(N):
            ta, tb = arr[j]
            if i < ta:
                s += C
            elif i >= ta and i <= tb:
                s += G
            elif i > tb:
                s += H
        answer = max(s, answer)

    return answer
            
        


N, C, G, H = map(int, input().split())

arr = []

for _ in range(N):
    arr.append(tuple(map(int, input().split())))

answer = solution(N)

print(answer)