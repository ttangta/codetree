def solution(N, B):
    answer = 0

    cost.sort()

    for i in range(N):
        s = cost[i] // 2
        cnt = 0
        if s <= B: cnt+=1
        else: 
            answer = max(answer, cnt)
            break
        for j in range(N):
            if i == j: continue

            if s + cost[j] <= B:
                cnt += 1
                s += cost[j]
            else:
                answer = max(answer, cnt)
                break
        answer = max(answer, cnt)

    
    return answer

N, B = map(int, input().split())

cost = []

for _ in range(N):
    cost.append(int(input()))

print(solution(N, B))