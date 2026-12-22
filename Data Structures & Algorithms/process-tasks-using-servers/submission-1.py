class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        res = [-1] * len(tasks)

        free_server, busy_server = [], []

        for i, weight in enumerate(servers):
            heapq.heappush(free_server, (weight, i))

        for j, seconds in enumerate(tasks):

            while busy_server and j >= busy_server[0][0]:
                time, weight, i = heapq.heappop(busy_server)
                heapq.heappush(free_server, (servers[i], i)) # (weight, i)

            
            if free_server:
                weight, i = heapq.heappop(free_server)
                heapq.heappush(busy_server, (j + seconds, weight, i))

                res[j] = i
            else:
                time, weight, i = heapq.heappop(busy_server)
                heapq.heappush(busy_server, (time + seconds, weight, i))

                res[j] = i


        return res
        
