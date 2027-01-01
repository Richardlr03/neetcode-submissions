from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.posts = defaultdict(list)
        self.follows = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((tweetId, self.time))
        self.follows[userId].add(userId)
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feeds = []
        heapq.heapify(feeds)
        count = 0
        for user in self.follows[userId]:
            posts = self.posts[user]
            n = len(posts)
            if n > 10:
                posts = posts[n-10:]
            n = len(posts)
            for i in range(n-1, -1, -1):
                time = posts[i][1]
                post_id = posts[i][0]
                if count < 10:
                    heapq.heappush(feeds, (time, post_id))
                    count += 1
                elif time > feeds[0][0]:
                    heapq.heappop(feeds)
                    heapq.heappush(feeds, (time, post_id))

        ans = []
        while feeds:
            ans.append(heapq.heappop(feeds)[1])

        return ans[::-1]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
