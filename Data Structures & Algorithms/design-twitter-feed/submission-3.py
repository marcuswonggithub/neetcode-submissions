class Twitter:

    def __init__(self):
        self.fmap = defaultdict(set)
        self.postmap = defaultdict(list)
        self.timestamp = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        idx = len(self.postmap[userId])
        self.postmap[userId].append([self.timestamp, tweetId, userId, idx])
        self.fmap[userId].add(userId)
        self.timestamp -= 1


    def getNewsFeed(self, userId: int) -> List[int]:
        minheap = []
        for follows in self.fmap[userId]:
            postlist = self.postmap[follows]
            if postlist:
                minheap.append(postlist[-1])
        heapq.heapify(minheap)
        res = []
        count = 0
        while(count < 10 and minheap):
            ts, tweetid, userid, idx = heapq.heappop(minheap)
            res.append(tweetid)
            idx -= 1
            if idx > -1:
                topushlist = self.postmap[userid]
                heapq.heappush(minheap, topushlist[idx])
            count += 1
        return res




    def follow(self, followerId: int, followeeId: int) -> None:
        self.fmap[followerId].add(followerId)
        self.fmap[followerId].add(followeeId)

        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.fmap[followerId]:
            self.fmap[followerId].remove(followeeId)
