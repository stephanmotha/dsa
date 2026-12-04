class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        ans = []
        removed = 0
        intervals.sort(key=lambda x:x[0])

        for i in intervals:
            if ans == []:
                ans.append(i)
            else:
                last = ans[-1]
                if i[0] >= last[1]:
                    ans.append(i)
                else:
                    if i[1] <= last[1]:
                        ans.pop()
                        ans.append(i)
                    removed += 1
        # print(ans)
        return removed
                        


        