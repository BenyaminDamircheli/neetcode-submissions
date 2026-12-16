class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_count = Counter(tasks)
        heap = [-count for count in task_count.values()]
        heapq.heapify(heap)

        queue = deque()
        time = 0
        while heap or queue:
            time += 1

            if not heap:
                time = queue[0][1]
            else:
                count = 1 + heapq.heappop(heap)
                if count:
                    queue.append([count, time + n])
            if queue and time >= queue[0][1]:
                    heapq.heappush(heap, queue.popleft()[0])
        
        return time




    
