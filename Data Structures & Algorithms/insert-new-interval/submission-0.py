class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # case 1 - new[0] > curr[1] -> go to next
        # case 2 - new[1] < curr[0] -> insert and add rest
        # 

        ans = []

        for i in range(len(intervals)):
            if newInterval[0]>intervals[i][1]:
                ans.append(intervals[i])
            elif newInterval[1]<intervals[i][0]:
                return ans + [newInterval] + intervals[i:]
            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]
                
        return ans + [newInterval]
        