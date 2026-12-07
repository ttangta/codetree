def solution(K,N):
    answer = 0

    for i in range(N-1):
        a = arr[0][i]
        for j in range(i+1, N):
            b = arr[0][j]
            flag = True
            for k in range(K):
                if arr[k].index(a) > arr[k].index(b):
                    flag = False
                    break
            if flag: answer += 1
    
    return answer

K, N = map(int, input().split())

arr = []

for _ in range(K):
    arr.append(list(map(int, input().split())))

answer = solution(K, N)

print(answer)