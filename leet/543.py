class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        diameter = 0

        def height(root):
            nonlocal diameter

            if root == None:
                return 0

            left_ht = height(root.left)
            right_ht = height(root.right)

            curr = left_ht + right_ht

            diameter = max(diameter, curr)

            return 1 + max(left_ht, right_ht)

        height(root)

        return diameter
