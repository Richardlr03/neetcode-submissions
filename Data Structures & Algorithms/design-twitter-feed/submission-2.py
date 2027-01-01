from collections import defaultdict

class Twitter:

    def __init__(self):
        self.posts = defaultdict(list)
        self.follows = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((tweetId, self.time))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feeds = self.posts[userId].copy()
        for users in self.follows[userId]:
            feeds += self.posts[users]

        feeds.sort(key=lambda x:-x[1])
        ans = []
        n = len(feeds)
        i = 0

        while i < 10 and i < n:
            ans.append(feeds[i][0])
            i += 1

        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
