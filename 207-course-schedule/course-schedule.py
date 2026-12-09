class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = defaultdict(list)
        indeg = [0] * numCourses
        for after, before in prerequisites:
            graph[before].append(after)
            indeg[after] += 1
        
        order = []
        q = deque()
        for i in range(numCourses):
            if indeg[i] == 0:
                q.append(i)
        
        while q:
            course = q.popleft()
            order.append(course)
            for nxt in graph[course]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
        
        return len(order) == numCourses
        
        



        