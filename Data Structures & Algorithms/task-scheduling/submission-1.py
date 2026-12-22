class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if not tasks:
            return 0
        
        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque()
        while q or maxHeap:
            time += 1

            if not maxHeap:
                time = q[0][1]
            else:
                cnt = -heapq.heappop(maxHeap)
                cnt -= 1
                if cnt:
                    q.append((cnt, time + n))
            
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, -q.popleft()[0])
        
        return time