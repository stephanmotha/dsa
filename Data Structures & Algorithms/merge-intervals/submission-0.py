class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort
        # keep an ans array
        # add to ans array
        # merge if new interval is mergeable with last interval
        intervals.sort(key=lambda x:x[0])

        ans = []

        for curr in intervals:
            if ans == []:
                ans.append(curr)
            else:
                last = ans[-1]
                if curr[0] <= last[1]:
                    ans.pop()
                    ans.append([last[0], max(last[1], curr[1])])
                else:
                    ans.append(curr)

        return ans


        