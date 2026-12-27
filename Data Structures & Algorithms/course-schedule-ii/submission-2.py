from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        g = defaultdict(list)
        pre_req = [0] * numCourses

        for u, v in prerequisites:
            g[v].append(u)
            pre_req[u] += 1

        visited = set()
        order = []

        for i in range(numCourses):
            if i not in visited and pre_req[i] <= 0:
                stack = [i]
                while stack:
                    u = stack.pop()
                    if u not in visited and pre_req[u] <= 0:
                        visited.add(u)
                        order.append(u)
                        for v in g[u]:
                            stack.append(v)
                            pre_req[v] -= 1

        if len(visited) != numCourses:
            return []

        return order