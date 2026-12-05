from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))
        

    def getNewsFeed(self, userId: int) -> list[int]:
        sources = set(self.following[userId])
        sources.add(userId)

        heap = []
        for uid in sources:
            user_tweets = self.tweets[uid]
            if user_tweets:
                idx = len(user_tweets) - 1
                t, tid = user_tweets[idx]
                heapq.heappush(heap, (-t, uid, idx, tid))

        feed = []
        while heap and len(feed) < 10:
            neg_t, uid, idx, tid = heapq.heappop(heap)
            feed.append(tid)
            if idx > 0:
                prev_t, prev_tid = self.tweets[uid][idx - 1]
                heapq.heappush(heap, (-prev_t, uid, idx - 1, prev_tid))

        return feed
    

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)