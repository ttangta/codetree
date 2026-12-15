def solution(N):
    # 배열의 요소가 1개인 경우 i < j가 성립될 수 없기때문에 0 바로 반환
    if N == 1:
        return 0
    
    answer = 0
    
    K = []
    for i in range(N-1):
        for j in range(i+1, N):
            if (arr[i]+arr[j]) % 2 == 0:
                K.append((arr[i]+arr[j])//2)

    for k in K: # 유효한 K에 대한 각 후보군 k
        cnt = 0 # 인덱스 i, j 요소로 만들 대상 k
        for i in range(N-1):
            for j in range(i+1, N):
                if (arr[i] + arr[j] == 2 * k) and ((arr[j] - k) == (k - arr[i])):
                    cnt+= 1
        answer = max(answer, cnt)
    return answer
    
N = int(input())

arr = list(map(int, input().split()))[:N]

answer = solution(N)
print(answer)