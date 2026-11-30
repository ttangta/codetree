def solution(N):
    answer = 0 # nums의 각 조건을 만족하는 경우의 수

    # 1~9 사의 수로 각 자리수가 서로 모두 다른 3자리 수로 만들 수 있는 모든 수 
    for i in range(1, 10):
        for j in range(1, 10):
            for k in range(1, 10):
                # i, j, k 가 겹치는 경우는 건너뛰기 (k 값 증가)
                if i == j or i == k or j == k: continue 
                
                # k가 증가할 때 마다 모든 정보의 조건과 부합하는지 판단하기 위한 수 조합 갱신
                target = [0] * 3
                target[0] = i
                target[1] = j
                target[2] = k

                # target을 nums내 모든 정수 배열과 유효한 수의 개수 비교
                valid = True # target을 유효한 후보군으로 초기화
                for n in range(N):
                    # nums의 z번 입력에 대한 정보
                    num = nums[n][0]
                    cnt1 = nums[n][1]
                    cnt2 = nums[n][2]

                    # target의 유효한 수의 정보를 기록할 변수 0으로 초기화 선언
                    t1 = t2 = 0
                    for z in range(3):
                        # target의 z번째 요소가 num 배열에 존재하고,
                        if target[z] in num:
                            #  위치까지 동일하면 t1 증가
                            if target[z] == num[z]: t1 += 1
                            # target[z]가 단순 num 배열에 존재만 한다면 t2 증가
                            else:t2 += 1
                    # nums[n]번째 값에 대한 후보군과의 비교 종료 후
                    if cnt1 != t1 or cnt2 != t2:
                        valid = False
                        break
                if valid: answer += 1
                        
                

    return answer

N = int(input()) # 후보군 입력 횟수

nums = [] # 후보군을 담을 배열 객체

for _ in range(N):
    num, cnt1, cnt2 = input().split()
    num = list(map(int, num))
    cnt1 = int(cnt1)
    cnt2 = int(cnt2)
    nums.append(tuple([num, cnt1, cnt2]))

answer = solution(N)
print(answer)