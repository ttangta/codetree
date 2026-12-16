def solution(N):
    answer = 0 # 빙산의 높이는 1~1000 해수면은 0이상의 정수 이므로 s가 1000일때 모든 빙산이 물에 잠김 이 경우 덩어리의 개수는 0개이므로 최소 정답을 0으로 초기화

    # 해수면(s)의 의미있는 범위는 0~1000
    for s in range(1001):
        part = [] # s 높이의 해수면인 경우 연속적으로 붙어있는 빙산의 정보를 담을 리스트
        p = [] # part에 각 요소의 리스트
        for i in range(N):
            h = arr[i]
            if h <= s: # 만약 hi 번째 빙산의 높이가 해수면 높이 이하라면 물에 잠김
                # 이전에 s보다 높은 빙산들이 존재한 경우 p를 part에 더함
                if len(p) != 0:
                    part.append(p)
                    # p를 part에 더한 후 p 초기화
                    p = []
            else: # 만약 hi 번째 빙산의 높이가 s보다 높은 경우 p에 해당 빙산 추가
                p.append(h)
        # 모든 빙산을 조회한 뒤 p에 남은 부분이 있다면 해당 p도 part에 더해줌
        if len(p) != 0:part.append(p)
        # 현재 part의 크기와 answer중 큰 값을 정답으로 갱신
        answer = max(answer, len(part))

    return answer
N = int(input())

arr = []

for _ in range(N):
    arr.append(int(input()))

answer = solution(N)

print(answer)