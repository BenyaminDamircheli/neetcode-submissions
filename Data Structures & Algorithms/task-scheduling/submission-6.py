class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0

        count_of_tasks = defaultdict(int)
        for task in tasks:
            count_of_tasks[task] += 1
        heap = [(-count, task) for task, count in count_of_tasks.items()]
        heapq.heapify(heap)
        cool_off = deque()

        while True:
            if not cool_off and not heap:
                break
            if heap:
                time += 1 
                neg_count, task = heapq.heappop(heap)
                if neg_count + 1 < 0:
                    cool_off.append((time + n, neg_count + 1, task))
            elif cool_off:
                time = cool_off[0][0]
            while cool_off and cool_off[0][0] <= time:
                _, count, task = cool_off.popleft()
                heapq.heappush(heap, (count, task))
            
        
        return time

            





    
