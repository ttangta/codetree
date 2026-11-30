import sys
def solution():
    answer = sys.maxsize # 최소차를 구해야 하므로 초기값을 최대값으로 갱신
    flag = False # 팀간 차를 구할 수 없는 상황인 경우
    for i in range(len(arr)):
        total = sum(arr)
        A = arr[i]
        total -= A
        for j in range(len(arr)):
            if i == j: continue # i와 j가 같다는건 같은 요소가 선택되었음을 의미하므로 건너뛰기
            for k in range(len(arr)):
                if i == k or j == k: continue # k가 i 또는 j와 같다는 것은 같은 요소가 선택되었다는 것 의미하므로 건너뛰기
                B = arr[j] + arr[k]
                C = total - B
                if A == B or A == C or B == C: continue # 각 팀의 능력치 합이 동일하다면 건너뛰기
                max_v = max(A, B, C)
                min_v = min(A, B, C)
                answer = min(answer , (max_v - min_v))
                flag = True
    
    if flag:return answer
    else: return -1

arr = list(map(int, input().split()))[:6]
answer = solution()

print(answer)