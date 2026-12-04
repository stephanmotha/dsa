class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []

        def dfs(curr, sm, idx):
            if sm > target or idx >= len(nums):
                return

            if sm == target:
                ans.append(curr[:])
                return

            dfs(curr + [nums[idx]], sm + nums[idx], idx)
            dfs(curr, sm, idx + 1)

        dfs([], 0, 0)

        return ans


            


            


        



                
                



                





        