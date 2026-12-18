import sys
def solution(N):
    # 최솟값을 찾는 문제이기 때문에 최초 정답값을 가장 큰 값으로 초기화
    answer = sys.maxsize

    # N개의 요소 중 i번째만 원소값 두 배 적용
    for i in range(N):
        a_1 = arr.copy()
        a_1[i] *= 2
        # a_1 배열에서 N번 반복하면서 j번째 원소 제거해봄
        for j in range(N):
            a_2 = a_1.copy()
            a_2.pop(j) # j번째 원소가 제거된 배열 -> 인접값들의 차를 구해봐야하는 대상
            score = 0
            for k in range(len(a_2)-1):
                score += abs(a_2[k] - a_2[k+1])
            answer = min(answer, score)
        
    return answer

N = int(input())

# N개의 원소 담기
arr = list(map(int, input().split()))[:N]

answer = solution(N)

print(answer)