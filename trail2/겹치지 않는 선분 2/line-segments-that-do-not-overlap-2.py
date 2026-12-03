def solution(N):
    answer = 0

    for i in range(N):
        ix1, ix2 = p[i][0], p[i][1]
        is_valid = True
        for j in range(N):
            if i == j:continue
            jx1, jx2 = p[j][0], p[j][1]

            if (ix1 > jx1 and ix2 < jx2) or (ix1 < jx1 and ix2 > jx2):
                is_valid = False
                break
        if is_valid:answer += 1
            
    return answer

N = int(input())

p = []

for _ in range(N):
    p.append(tuple(map(int, input().split())))

answer = solution(N)

print(answer)