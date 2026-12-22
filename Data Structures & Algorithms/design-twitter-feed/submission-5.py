class Twitter:

    def __init__(self):
        self.time = 0
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(list)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.time, tweetId))
        self.time -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []

        users = self.followMap[userId] | {userId}

        for u in users:
            if u in self.tweetMap and self.tweetMap[u]:
                index = len(self.tweetMap[u]) - 1
                time, tweetId = self.tweetMap[u][index]
                heapq.heappush(maxHeap, (time, tweetId, u, index))

        while maxHeap and len(res) < 10:
            time, tweetId, u, index = heapq.heappop(maxHeap)
            res.append(tweetId)
            index -= 1
            if index >= 0:
                time, tweetId = self.tweetMap[u][index]
                heapq.heappush(maxHeap, (time, tweetId, u, index))
        
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
        
