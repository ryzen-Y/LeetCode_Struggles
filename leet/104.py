# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if root == None:
            return 0

        
        left_ht = self.maxDepth(root.left)
        right_ht = self.maxDepth(root.right)

        curr =  max(left_ht, right_ht) + 1

        return curr
    
    def maxDepth(self, root: TreeNode | None) -> int:
        return self.Nodescount(root)  
      
        

# No Function

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if root == None:
            return 0 

        left_ht = self.maxDepth(root.left)
        right_ht = self.maxDepth(root.right)

        curr  = max(left_ht , right_ht) + 1

        return curr
        
        