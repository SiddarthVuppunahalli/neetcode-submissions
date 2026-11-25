class Solution:
    def trap(self, height: list[int]) -> int:
        max_height_left = []
        max_height_right = [0] * len(height)
        temp_max_height = 0
        for i in height:
            if i > temp_max_height :
                temp_max_height = i
            max_height_left.append(temp_max_height)

        temp_max_height = 0
        for i in range(len(height) - 1, 0, -1):
            if height[i] > temp_max_height :
                temp_max_height = height[i]
            max_height_right[i] = temp_max_height

        water_trapped = 0
        for i in range(len(height)):
            if height[i] < min(max_height_left[i], max_height_right[i]):
                water_trapped += min(max_height_left[i], max_height_right[i]) - height[i]

        return water_trapped