# def solution(cost, hint):
#     answer = cost[0][0]
    
#     nxt_stg = 2
#     tot_stg = len(cost[0])
#     my_hints = [0]*(tot_stg)
    
#     for h in hint:
#         target_stg = h[1:]
#         save = sum([cost[t-1][my_hints[t-1]] - cost[t-1][my_hints[t-1]+1] for t in target_stg])
        
#         if h[0] < save:
#             for stg in target_stg:
#                 my_hints[stg-1] += 1

#     for i, mh in enumerate(my_hints):
#         if i == 0:
#             continue

#         answer += cost[i][mh]
    
#     return answer

# ------------------------- 이번 구매하는 힌트권 사용 비용이 비효율이지만 그 다음 힌트권 사용이 압도적으로 효율적인 경우를 계산하지 못함.
import sys
# sys.setrecursionlimit(10**6)

def dfs(curr, tot_stg, hint, cost, my_hints, my_cost):

    usable_hints = min(my_hints[curr], tot_stg-1)
    my_cost += cost[curr][usable_hints]

    if curr == tot_stg - 1:
        return my_cost

    # 힌트권 구매 X\
    c1 = dfs(curr+1, tot_stg, hint, cost, my_hints, my_cost)

    
    # 힌트권 구매
    my_cost += hint[curr][0] # 구매 비용 추가
    for tg in hint[curr][1:]: # 보유 힌트 수 갱신
        my_hints[tg-1] += 1
    c2 = dfs(curr+1, tot_stg, hint, cost, my_hints, my_cost)
    for tg in hint[curr][1:]: # 보유 힌트 수 복구
        my_hints[tg-1] -= 1

    return min(c1, c2)


def solution(cost, hint):
    answer = 0
    
    TOTAL_STAGE = len(cost[0])

    my_hints = [0]*(TOTAL_STAGE)

    answer = dfs(0, TOTAL_STAGE, hint, cost, my_hints, answer)

    return answer


print(solution([[160, 140, 120, 110, 60], [290, 270, 260, 120, 10], [160, 130, 120, 60, 20], [160, 120, 80, 70, 20], [110, 70, 60, 30, 20]], [[40, 2, 3], [40, 5, 3], [20, 5, 4], [50, 5, 5]]))
print(solution([[110, 100, 90, 80, 70, 50, 10], [170, 160, 150, 140, 130, 110, 30], [260, 250, 190, 180, 170, 130, 100], [170, 150, 120, 90, 60, 40, 30], [220, 140, 110, 100, 70, 60, 50], [290, 180, 150, 130, 100, 20, 10], [110, 100, 90, 70, 50, 40, 30]],
                [[40, 3, 4, 3], [80, 3, 7, 4], [40, 7, 6, 5], [40, 7, 5, 5], [50, 6, 7, 6], [30, 7, 7, 7]]))