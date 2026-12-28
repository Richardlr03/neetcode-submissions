# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        if not root:
            return []
        stack = [(root, 0)]
        depth = set()

        while stack:
            node, lvl = stack.pop()
            if lvl not in depth:
                depth.add(lvl)
                ans.append(node.val)

            if node.left:
                stack.append((node.left, lvl+1))
            if node.right:
                stack.append((node.right, lvl+1))

        return ans
        