import sys
def solution(N):
    answer = sys.maxsize
    for i in range(N):
        max_x, min_x = -sys.maxsize, sys.maxsize
        max_y, min_y = -sys.maxsize, sys.maxsize 
        for j in range(N):
            if i == j: continue        
            point = points[j]
            x, y = point[0], point[1]
            max_x = max(max_x, x)
            min_x = min(min_x, x)

            max_y = max(max_y, y)
            min_y = min(min_y, y)
        answer = min(answer, ((max_x - min_x) * (max_y - min_y)))
    
    if answer == sys.maxsize: return 0
    else: return answer

N = int(input())

points = []

for _ in range(N):
    x, y = map(int, input().split())

    points.append(tuple([x, y]))

answer = solution(N)

print(answer)
