def solution(N):
    answer = 0

    for i in range(N-2):
        for j in range(i+1, N-1):
            for k in range(j+1, N):
                a = [0] * 101
                flag = True
                for n in range(N):
                    if n == i or n == j or n == k:continue
                    line = arr[n]
                    for p in range(line[0], line[1]+1):
                        a[p] += 1
                for p in range(101):
                    if a[p] >=2:
                        flag = False
                        break
                if flag: answer += 1
                        

    return answer

N = int(input())

arr = []

for _ in range(N):
    arr.append(tuple(map(int, input().split())))

answer = solution(N)

print(answer)