class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = defaultdict(int)
        queue = deque()
        adjacency = defaultdict(list)
        for course, prereq in prerequisites:
            indegree[course] += 1
            adjacency[prereq].append(course)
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
        
        return len(path) == numCourses
                
