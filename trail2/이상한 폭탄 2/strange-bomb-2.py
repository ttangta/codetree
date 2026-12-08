def solution(N, K):
    answer = -1

    for i in range(N-1):
        for j in range(i+1, N):
            if a[i] == a[j] and abs(i-j) <= K:
                answer = max(answer, a[i])

    return answer

N, K = map(int, input().split())

a = []

for _ in range(N):
    a.append(int(input()))

answer = solution(N, K)

print(answer)