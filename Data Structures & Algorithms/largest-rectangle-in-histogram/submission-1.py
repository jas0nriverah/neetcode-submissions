from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # (earliest starting index, height)
        largest = 0

        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][1] > height:
                index, previous_height = stack.pop()
                largest = max(largest, previous_height * (i - index))
                start = index
            if not stack or stack[-1][1] < height:
                stack.append((start, height))

        n = len(heights)
        for start, height in stack:
            largest = max(largest, height * (n - start))

        return largest