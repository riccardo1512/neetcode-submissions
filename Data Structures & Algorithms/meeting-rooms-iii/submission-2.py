class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        count = [0] * n

        free_rooms = list(range(n))
        busy_rooms = []

        for start, end in meetings:
            while busy_rooms and busy_rooms[0][0] <= start:
                end_time, index = heapq.heappop(busy_rooms)
                heapq.heappush(free_rooms, index)

            if free_rooms:
                index = heapq.heappop(free_rooms)
                heapq.heappush(busy_rooms, (end, index))
            else:
                end_time, index = heapq.heappop(busy_rooms)
                heapq.heappush(busy_rooms, (end_time + end - start, index))

            count[index] += 1

        return count.index(max(count))