def solution():
    answer = 0 

    # 아픈 인원이 먹은 치즈 중 후보군 가져오기
    candidates = []
    for p_s, t_s in s: # 아픈 인원 번호, 아픈 시간
        history = d[p_s]
        candidate = []
        for m, t_e in history:
            if t_e < t_s:
                candidate.append(m)
        candidates.append(candidate)


    
    # 아픈 인원이 한 명이라면 해당 인원이 먹은 이력으로 상한 치즈 후보군 확정
    c = []
    if len(s) == 1:
        c = candidates[0]
    # 아픈 인원이 여러명인 경우 p번의 각 m이 p를 제외한 모두의 후보에 존재하는지 확인
    else:
        for i in range(len(candidates)):
            ci = candidates[i]
            for ei in ci:
                flag = True
                for j in range(len(candidates)):
                    if i == j: continue
                    cj = candidates[j]

                    if ei not in cj:
                        flag = False
                        break
                if flag:c.append(ei)
    
    c = list(set(c))
    
    # 모든 인원에 대해 먹은 치즈이력을 비교하며 c에 있는 치즈를 먹은 적 있다면 정답 갯수 증가
    for i in range(1,len(d)):
        history = d[i]
        for m, t_e in history:
            if m in c:
                answer += 1
                break
        
    return answer


N, M, D, S = map(int, input().split())

d = [[] for _ in range(N+1)]

for _ in range(D):
    p, m, t_e = map(int, input().split())
    d[p].append(tuple([m, t_e]))

s = []

for _ in range(S):
    s.append(tuple(map(int, input().split())))


answer = solution()
print(answer)