class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        queue = deque()
        indegree = defaultdict(int)
        adjacency = defaultdict(list)

        for course, pre in prerequisites:
            indegree[course] += 1
            adjacency[pre].append(course)
        
        for courseNum in range(numCourses):
            if indegree[courseNum] == 0:
                queue.append(courseNum)
        
        path = []
        while queue:
            curr_course = queue.popleft()
            path.append(curr_course)

            for c in adjacency[curr_course]:
                indegree[c] -= 1
                if indegree[c] == 0:
                    queue.append(c)
        
        if len(path) != numCourses:
            return []
        
        return path
