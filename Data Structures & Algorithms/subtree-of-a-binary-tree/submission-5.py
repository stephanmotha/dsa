# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # we are given 2 roots
        # we want to find whether subroot is a subtree of root
        # if subroot is None, return False
        # if root is None, could return true, based on subroot
        if not subRoot:
            return True
        if not root:
            return False

        if self.dfs(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)


    def dfs(self, root, subRoot):
        if not root and not subRoot:
            return True

        if (root and subRoot and root.val == subRoot.val):
            return self.dfs(root.left, subRoot.left) and self.dfs(root.right, subRoot.right)

        return False


            

        