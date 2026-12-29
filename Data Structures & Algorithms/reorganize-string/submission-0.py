class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s)
        maxHeap = [(-cnt, c) for c, cnt in count.items()]
        heapq.heapify(maxHeap)

        res = []
        while maxHeap:
            cnt, c = heapq.heappop(maxHeap)

            if (not res) or (res and c != res[-1]):
                res.append(c)
                cnt += 1
                if cnt:
                    heapq.heappush(maxHeap, (cnt, c))
            else:
                if not maxHeap:
                    return ""
                
                secondCnt, secondC = heapq.heappop(maxHeap)
                res.append(secondC)
                secondCnt += 1
                if secondCnt:
                    heapq.heappush(maxHeap, (secondCnt, secondC))
                
                heapq.heappush(maxHeap, (cnt, c))
               

        return ''.join(res)