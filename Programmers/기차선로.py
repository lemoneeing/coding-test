# 0-기반 인덱스 접근을 위한 road 상수 리스트 정의
# 각 타일은 [북(0), 동(1), 남(2), 서(3)] 순서의 open(1)/close(0) 상태를 나타냄
road = [
    [0, 0, 0, 0],
    [0, 1, 0, 1],  # 1번: 가로 직선 (동-서)
    [1, 0, 1, 0],  # 2번: 세로 직선 (북-남)
    [1, 1, 1, 1],  # 3번: 십자 사거리
    [1, 0, 0, 1],  # 4번: 북-서
    [1, 1, 0, 0],  # 5번: 북-동
    [0, 1, 1, 0],  # 6번: 동-남
    [0, 0, 1, 1],  # 7번: 남-서
]

def solution(grid: list) -> int:
    """
    최초 호출 함수.
    주어진 n x m 격자판에 road 타일을 배치하여 모든 open 방향이 
    서로 완벽하게 연결되는 방법의 총 개수를 반환함.
    """
    n = len(grid)
    m = len(grid[0])
    
    # 방향 벡터 정의: 북(0), 동(1), 남(2), 서(3)
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]
    
    total_methods = 0

    def get_tile_status(r: int, c: int) -> list:
        """
        지정한 좌표의 타일 상태(4방향 리스트)를 반환하는 헬퍼 함수.
        장애물(-1)이거나 격자 밖이면 모두 막힌 [0, 0, 0, 0]을 반환함.
        """
        if 0 <= r < n and 0 <= c < m:
            tile_idx = grid[r][c]
            if tile_idx != -1 and tile_idx != 0:
                return road[tile_idx]
        return [0, 0, 0, 0]

    def is_valid_connection(r: int, c: int) -> bool:
        """
        현재 칸 (r, c)을 기준으로 이미 배치가 확정된 
        위쪽(북) 및 왼쪽(서) 칸과의 경계면 연결성이 올바른지 실시간 검사하는 함수.
        """
        curr_status = road[grid[r][c]]

        # 1) 위쪽(북, 0) 및 왼쪽(서, 3) 검사: 이미 배치가 확정된 상태이므로 항상 검사함
        if r + c != 0:
            for d in (0, 3):
                adjr, adjc = r + dr[d], c + dc[d]
                if 0 <= adjr < n and 0 <= adjc < m:
                    opp_status = get_tile_status(adjr, adjc)
                    if curr_status[d] != opp_status[(d + 2) % 4]:
                        return False
                else:
                    if curr_status[d] == 1:
                        return False

        # 2) 오른쪽(동, 1) 및 아래쪽(남, 2) 검사: 이미 배치된 고정 타일이나 장애물이 있는 경우에만 검사함
        for d in (1, 2):
            adjr, adjc = r + dr[d], c + dc[d]
            if 0 <= adjr < n and 0 <= adjc < m:
                if grid[adjr][adjc] != 0:
                    opp_status = get_tile_status(adjr, adjc)
                    if curr_status[d] != opp_status[(d + 2) % 4]:
                        return False
            else:
                if curr_status[d] == 1:
                    return False
          
        return True

    def check_entire_grid() -> bool:
        """
        격자 배치가 완료된 시점에 호출되어, (0, 0)에서 시작하여 
        기차 선로를 따라 이동하며 도착점 (n-1, m-1)에 도달하는지, 
        그리고 모든 배치된 선로를 통과하고 십자 선로(3)는 가로/세로 양방향 모두 지났는지 검증함.
        """
        visited_cells = set()
        cross_horiz = set()
        cross_vert = set()
        
        # 시작점 타일 유효성 검사
        start_tile = grid[0][0]
        if start_tile <= 0 or start_tile > 7:
            return False
            
        visited_cells.add((0, 0))
        r, c = 0, 0
        
        # 기차는 (1, 1)에서 오른쪽(동쪽) 방향으로 출발함
        start_status = road[start_tile]
        if start_status[1] != 1:
            return False
            
        d = 1 # exiting East from (0, 0)
        
        # 무한 루프 방지를 위해 최대 이동 횟수 제한 (격자 크기의 몇 배 정도)
        max_steps = n * m * 2 + 10
        for _ in range(max_steps):
            nr, nc = r + dr[d], c + dc[d]
            if not (0 <= nr < n and 0 <= nc < m):
                if r == n - 1 and c == m - 1:
                    break # 성공적으로 격자 밖으로 빠져나감
                else:
                    return False
                    
            tile = grid[nr][nc]
            if tile <= 0 or tile > 7:
                return False
                
            opp_d = (d + 2) % 4
            tile_status = road[tile]
            if tile_status[opp_d] != 1:
                return False
                
            # 다음 진출 방향 결정
            if tile == 3: # 십자 사거리
                out_d = d
                if d in (1, 3):
                    cross_horiz.add((nr, nc))
                else:
                    cross_vert.add((nr, nc))
            else:
                out_d = -1
                for od in range(4):
                    if od != opp_d and tile_status[od] == 1:
                        out_d = od
                        break
                if out_d == -1:
                    return False
                    
            visited_cells.add((nr, nc))
            r, c = nr, nc
            d = out_d
        else:
            return False
            
        if not (r == n - 1 and c == m - 1):
            return False
            
        # 격자 내에 배치된 모든 선로(1~7번)가 실제로 방문되었는지 확인
        for tr in range(n):
            for tc in range(m):
                t = grid[tr][tc]
                if 1 <= t <= 7:
                    if (tr, tc) not in visited_cells:
                        return False
                    if t == 3:
                        if (tr, tc) not in cross_horiz or (tr, tc) not in cross_vert:
                            return False
                            
        return True

    def backtrack(r: int, c: int):
        """
        행 우선(Row-major) 순서로 격자를 순회하며 빈 칸에 road를 임시 배치하는 백트래킹 함수.
        """
        nonlocal total_methods
        
        # 행 우선 순회 위치 조정: 열의 끝에 도달하면 다음 행의 첫 번째 열로 이동
        if c == m:
            r += 1
            c = 0
            
        # [종료 조건] 격자의 모든 셀을 순회 완료한 경우
        if r == n:
            if check_entire_grid():
                total_methods += 1
            return

        # Case 1: 장애물(-1)이거나 이미 고정된 road(시작점 등)가 있는 칸인 경우
        if grid[r][c] != 0:
            # 기존 고정된 타일이더라도 위/왼쪽과의 연결성이 깨져있다면 더 이상 탐색하지 않음 (가지치기)
            if grid[r][c] != -1 and r != n-1 and c != m-1 and not is_valid_connection(r, c):
                return
            
            backtrack(r, c + 1)
            return

        # Case 2: 빈 칸(0)인 경우 -> 7가지 road 타일을 차례대로 배치해 봄
        for tile_idx in range(0, 8):
            grid[r][c] = tile_idx
            
            # 실시간 유효성 검사를 통과한 유망한(Promising) 분기만 다음 탐색 진행
            if is_valid_connection(r, c):
                backtrack(r, c + 1)
                
        # 역추적 원상복구 (백트래킹)
        grid[r][c] = 0

    # 2. 백트래킹 시작 좌표 (0, 0) 설정
    backtrack(0, 0)
    
    return total_methods

# 샘플
print(solution([[1, 0, -1], [0, 0, 7], [0, 0, 2]])) # 2
print(solution([[1, 0, 0, 0, 0, -1, -1], [-1, 0, 0, 1, 0, 0, 1]])) # 2
print(solution([[1, 0, 0, 0, 0], [0, 0, 3, 0, 2], [0, 0, 0, 0, 2]])) # 4
print(solution([[1, -1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, -1], [0, 0, -1, 1]])) # 0
print(solution(	[[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]])) # 644