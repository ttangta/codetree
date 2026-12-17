def solution(N):
    answer = 0 

    # cups = [0] * 4 # 최초 종이컵에 배치된 조약돌 (0번 인덱스 사용 X)

    for i in range(1,4): # 조약돌을 각 종이컵에 한 번씩 넣어 보고 시작
        # cups 배열을 i번 종이컵 시작 시 초기화 진행
        cups = [0] * 4
        cups[i] = 1
        score = 0
        for j in range(N): # i번째 종이컵에 조약돌을 넣고 시작한 경우 N번의 연산에서 얻는 점수 
            a,b,c = arr[j]
            cups[a], cups[b] = cups[b], cups[a]
            score += cups[c]

        answer = max(answer, score)
        # cups[i] = 0 처음 넣은 조약돌의 위치와 연산 후 조약돌의 마지막 위치는 다를 수 있기 때문에 전채적으로 조약돌 초기화 필요

    print(answer)
    return answer

N = int(input())

arr = []

for _ in range(N):
    arr.append(tuple(map(int, input().split()))) 

answer = solution(N)

