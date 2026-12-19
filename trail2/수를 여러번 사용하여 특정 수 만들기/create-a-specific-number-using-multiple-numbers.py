import sys
def solution(A, B, C):
    # A의 더하는 횟수를 정한 뒤 해당 값과 C의 차만큼 B로 보완하는 A더하기 횟수와 B의 더하기 횟수
    a1_set = tuple([C//A, (C - (A * (C//A)))//B])
    a1 = (A * a1_set[0]) + (B * a1_set[1])
    # B의 더하는 횟수를 정한 뒤 해당 값과 C의 차만큼 A로 보안하는 B더하기 횟수와 A의 더하기 횟수
    a2_set = tuple([C//B, (C - (B * (C//B)))//A])
    a2 = (B * a2_set[0]) + (A * a2_set[1])


    a3 = 0
    for i in range(C//(A+B)+1):
        n1 = n2 = i

        s = (A * n1) + (B * n2)
        gap = C - s # A와 B의 더하기 횟수를 동일하게 적용한 뒤 C와의 차 계산

        # 만약 gap을 A또는 B로 나눴을 때 나머지가 0인 경우
        # 해당 값을 gap//(A || B) 만큼 추가적으로 더하면 정확히 C의 값이 나옴 (: 정답이 될 수 있는 가장 큰 값)
        if gap % A == 0 or gap % B == 0:
            if gap % A == 0:
                n1 += gap // A
                a3 = (A * n1) + (B * n2)
            else:
                n2 += gap // B
                a3 = (A * n1) + (B * n2)
            break

        # 정확히 gap을 (A || B)와 나눴을 때 정확히 떨어지지 않는 경우
        # gap//A, gap//B 중 큰 값을 추가적으로 더함 
        else:
            A_div = gap // A # gap을 A로 나눌 떄 추가적으로 더할 수 있는 개수
            B_div = gap // B # gap을 B로 나눌 때 추가적으로 더할 수 있는 개수
            if A_div > B_div: # A로 더 많이 나눌 수 있는 경우 해당 갯수를 n1에 추가
                n1 += A_div
            elif A_div < B_div:
                n2 += B_div
            elif A_div == B_div: # gap을 A와 B로 나눌 때 나눌 수 있는 개수가 동일한 경우 나머지가 더 작은 값이 C에 더욱 근접한 값이므로 나머지가 작을 때의 횟수를 더함
                if (gap % A) < (gap % B):
                    n1 += A_div
                else:
                    n2 += B_div
            a3 = max(a3, ((A * n1) + (B * n2)))
    return max(a1, a2, a3)


A, B, C = map(int, input().split())

answer =solution(A, B, C)
print(answer)
