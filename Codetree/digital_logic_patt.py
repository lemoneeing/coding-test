def solution():
    digital_logic = input()
    K, M = map(int, input().split())
    if not digital_logic:
        return

    if len(digital_logic) < K:
        print(0)
        return

    # k_limit: 길이 K개의 비트만 유지하기 위한 마스크 (예: K=3 -> 0b111)
    k_limit = (1 << K) - 1
    patt_cnt = {}

    # 4. 초기 길이 K 구간의 비트 값을 계산
    mask = 0
    for i in range(K):
        mask = (mask << 1) | (1 if digital_logic[i] == "1" else 0)

    patt_cnt[mask] = 1
    if M <= 1:
        print(1)
        return

    # 슬라이딩 윈도우로 한 칸씩 이동하며 비트 값을 O(1)로 갱신
    # (dict.get 호출 오버헤드를 줄이기 위해 get 메서드를 지역 변수에 바인딩)
    get_cnt = patt_cnt.get
    for ch in digital_logic[K:]:
        # 가장 오래된 왼쪽 비트를 밀어내고(bit_limit 연산), 오른쪽에 새 비트를 추가
        mask = ((mask << 1) & k_limit) | (1 if ch == "1" else 0)

        new_cnt = get_cnt(mask, 0) + 1
        if new_cnt >= M:
            # 동일한 길이 K 패턴이 M번 이상 등장하면 즉시 1(불안정) 출력 후 종료
            print(1)
            return
        patt_cnt[mask] = new_cnt

    print(0)

solution()
