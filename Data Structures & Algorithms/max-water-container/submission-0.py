class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # if len is 1, return -1
        # assume length of at least 2
        # values are only numbers
        l = 0
        r = len(heights) - 1
        ans = -1
        while l<r:
            ans = max(ans, min(heights[l], heights[r])*(r-l))

            if heights[r] > heights[l]:
                l+=1
            else:
                r-=1

        return ans

        