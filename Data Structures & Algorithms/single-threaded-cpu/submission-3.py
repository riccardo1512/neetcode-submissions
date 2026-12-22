class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        res = []

        arr = []
        for index, t in enumerate(tasks):
            arr.append((t[0], t[1], index)) # enqueueTimei, processingTimei, index
        arr.sort()

        time = 0
        i = 0
        ready = []
        while ready or i < len(arr):

            while i < len(arr) and time >= arr[i][0]:
                enqueueTime, processingTime, index = arr[i]
                i += 1
                heapq.heappush(ready, (processingTime, index))

            if ready:
                processingTime, index = heapq.heappop(ready)
                time += processingTime
                res.append(index)
            else:
                time = arr[i][0]


        return res
        