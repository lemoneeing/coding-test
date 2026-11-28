class Solution:
    def trap(self, height: list[int]) -> int:

        start = end = 0
        water = 0

        is_hole = False # 웅덩이 조건 여부
        for i, h in enumerate(height):
            if i == 0:
                continue

            if not is_hole:
                if h >= height[start]:
                    start = i  # start 벽보다 높으면 start를 이동
                else:
                    is_hole = True
            else:
                end = i

                # 한 개의 웅덩이 끝남.
                if start < end and h >= height[start]:
                    wh = min(height[start], height[end])
                    ww = end - start - 1
                    water += wh * ww - (sum([bar for bar in height[start+1:end]]))
                
                    start = end
                    is_hole = False
        
        print(water)

Solution().trap([0,1,0,2,1,0,1,3,2,1,2,1])