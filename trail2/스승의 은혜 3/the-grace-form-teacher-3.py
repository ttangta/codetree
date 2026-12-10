import sys
def solution(N, B):
    tmp = []
    answer = 0

    # N명의 학생 중 각 학생들의 선물가격을 절반으로 한 번씩 적용해봤을 떄 
    for i in range(N):
        t = []
        for j in range(N):
            if i == j:
                t.append(arr[j][0]//2 + arr[j][1])
            else:
                t.append(arr[j][0] + arr[j][1])
        tmp.append(t)

    for i in range(N):
        t = tmp[i].copy()
        s = t[i]
        cnt = 0
        if s <= B:
            cnt+=1
        else:
            answer = max(answer, cnt)    
        t.pop(i)
        t.sort()
        for j in t:
            if s + j <= B:
                s += j
                cnt += 1
            else:
                break
        answer = max(answer, cnt)

    return answer
        


N, B = map(int, input().split())

arr = []

for _ in range(N):
    arr.append(tuple(map(int, input().split())))


answer = solution(N, B)

print(answer)