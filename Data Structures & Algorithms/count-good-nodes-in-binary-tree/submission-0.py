# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = 0
        q = deque([(root, None)])

        while q:
            node, cur_max = q.popleft()
            if cur_max is None or node.val >= cur_max:
                ans += 1
                cur_max = node.val
            if node.left:
                q.append((node.left, cur_max))
            if node.right:
                q.append((node.right, cur_max))

        return ans
        