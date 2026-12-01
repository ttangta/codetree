import sys
def solution(N):
    answer = -sys.maxsize

    for i in range(N):
        x1, y1 = p[i][0], p[i][1]
        for j in range(N):
            if i == j:continue
            x2, y2 = p[j][0], p[j][1]

            # 1. x 평행이 존재하는 경우 -> 높이 계산
            if x1 == x2 and y1 != y2:
                height = abs(y1 - y2) 
                for k in range(N): # 너비 계산
                    if i == k or j == k:continue
                    x3, y3 = p[k][0], p[k][1]

                    # i 번째 점으로 너비 계산 가능 여부 판단
                    if x1 != x3 and y1 == y3:
                        width = abs(x1 - x3)
                        answer = max(answer, height * width)
                    # j 번째 점으로 너비 계산 가능 여부 판단
                    elif x2 != x3 and y2 == y3:
                        width = abs(x2 - x3)
                        answer = max(answer, height * width)
                    # 모두 안된다면 유효한 평행 y 존재하지 않는 상황
                    else:continue

            # 2. y 평행이 존재하는 경우 -> 너비 계산
            elif x1 != x2 and y1 == y2:
                width = abs(x1 - x2)
                for k in range(N): # 높이 계산
                    if i == k or j == k:continue
                    x3, y3 = p[k][0], p[k][1]

                    # i 번째 점으로 높이 계산 가능 여부 판단
                    if x1 == x3 and y1 != y3:
                        height = abs(y1 - y3)
                        answer = max(answer, height * width)
                    # j 번째 점으로 높이 계산 가능 여부 판단
                    elif x2 == x3 and y2 != y3:
                        height = abs(y2 - y3)
                        answer = max(answer, height * width)
                    else: continue

            # 3. 유효한 평행이 존재하지 않는 경우 
            else: continue

    if answer == -sys.maxsize: return 0
    return answer

N = int(input())
p = []

for _ in range(N):
    p.append(tuple(map(int, input().split())))

answer = solution(N)
print(answer)