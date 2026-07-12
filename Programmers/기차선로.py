# 0-기반 인덱스 접근을 위한 road 상수 리스트 정의
# 각 타일은 [북(0), 동(1), 남(2), 서(3)] 순서의 open(1)/close(0) 상태를 나타냄
road = [
    [1, 0, 1, 0],  # 0번: 세로 직선 (북-남)
    [0, 1, 0, 1],  # 1번: 가로 직선 (동-서)
    [1, 1, 0, 0],  # 2번: 북-동
    [0, 1, 1, 0],  # 3번: 동-남
    [0, 0, 1, 1],  # 4번: 남-서
    [1, 0, 0, 1],  # 5번: 서-북
    [1, 1, 1, 1]   # 6번: 십자 사거리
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
        
        # 1) 위쪽(북, 디렉션 0) 검사
        nr, nc = r + dr[0], c + dc[0]
        opp_status = get_tile_status(nr, nc)
        # 내 북쪽 상태와 위쪽 칸의 남쪽(2) 상태가 일치해야 함
        if curr_status[0] != opp_status[2]:
            return False
            
        # 2) 왼쪽(서, 디렉션 3) 검사
        nr, nc = r + dr[3], c + dc[3]
        opp_status = get_tile_status(nr, nc)
        # 내 서쪽 상태와 왼쪽 칸의 동쪽(1) 상태가 일치해야 함
        if curr_status[3] != opp_status[1]:
            return False
            
        # 3) 만약 격자의 맨 오른쪽 경계거나 맨 아래쪽 경계라면 외곽선 밖으로 open(1)이 나가면 안 됨
        if r == n - 1 and curr_status[2] == 1:  # 맨 아래인데 남쪽이 열림
            return False
        if c == m - 1 and curr_status[1] == 1:  # 맨 오른쪽인데 동쪽이 열림
            return False
            
        return True

    def check_entire_grid() -> bool:
        """
        격자의 마지막 셀에 도달했을 때, 아직 검사받지 않은 
        남쪽(아래) 및 동쪽(오른쪽) 경계면까지 포함하여 전체 그리드가 완벽히 연결되었는지 최종 검증함.
        """
        for r in range(n):
            for c in range(m):
                if grid[r][c] == -1:
                    continue
                curr_status = road[grid[r][c]]
                
                for d in range(4):
                    nr, nc = r + dr[d], c + dc[d]
                    opp_status = get_tile_status(nr, nc)
                    opp_d = (d + 2) % 4  # 반대편 방향 인덱스
                    
                    if curr_status[d] != opp_status[opp_d]:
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
            if grid[r][c] != -1 and not is_valid_connection(r, c):
                return
            backtrack(r, c + 1)
            return

        # Case 2: 빈 칸(0)인 경우 -> 7가지 road 타일을 차례대로 배치해 봄
        for tile_idx in range(7):
            grid[r][c] = tile_idx
            
            # 실시간 유효성 검사를 통과한 유망한(Promising) 분기만 다음 탐색 진행
            if is_valid_connection(r, c):
                backtrack(r, c + 1)
                
        # 역추적 원상복구 (백트래킹)
        grid[r][c] = 0

    # 2. 백트래킹 시작 좌표 (0, 0) 설정
    backtrack(0, 0)
    
    return total_methods

print(solution([[1, 0, -1], [0, 0, 7], [0, 0, 2]])) # 2