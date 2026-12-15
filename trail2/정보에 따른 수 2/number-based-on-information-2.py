import sys
def solution(a, b):
    # 전체 수직선에서 전달받은 a ~ b 까지의 범위 추출
    # a = arr[a: b+1]

    answer = 0

    for i in range(1001): # 각 위치의 k에 대한 반복
        if i < a or i > b: continue
        # 0번 인덱스부터 i까지 범위를 하나씩 좁혀가며 해당 범위 내에서 'S'의 
        # a.index('S', j) : j의 값 증가시켜가며 a배열 내에서 j 기준 'S'의 등장 인덱스 값 찾기
        d1 = sys.maxsize
        for j in range(i+1):
            if 'S' not in arr[j:]:
                break
            d1_idx = arr.index('S', j)
            d1 = min(d1, abs(i-d1_idx))

        d2 = sys.maxsize
        for j in range(i+1):
            if 'N' not in arr[j:]:
                break
            d2_idx = arr.index('N', j)
            d2 = min(d2, abs(i-d2_idx))

        if d1 <= d2:answer+=1

    return answer

T, a, b = map(int, input().split())

arr = [" "] * 1001

for _ in range(T):
    c, x = input().split()

    arr[int(x)] = c

answer = solution(a,b)
print(answer)