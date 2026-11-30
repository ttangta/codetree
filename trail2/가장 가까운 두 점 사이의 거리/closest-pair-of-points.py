import sys
def solution():
    answer = sys.maxsize

    # points 에서 서로 다른 두 점을 찾기 위한 반복 
    for i in range(N-1):
        p1 = points[i]
        x1, y1 = p1[0], p1[1]
        for j in range(i+1, N):
            p2 = points[j]
            x2, y2 = p2[0], p2[1]
            answer = min(answer , ((x1-x2) ** 2 + (y1-y2) ** 2))

    return answer
N = int(input())

points = []

for _ in range(N):
    points.append(tuple(map(int, input().split())))

answer = solution()

print(answer)