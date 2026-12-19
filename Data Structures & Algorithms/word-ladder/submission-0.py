class Solution:
    def isEdge(self,word1,word2):
        ans = 0
        for i in range(len(word1)):
            if word1[i] != word2[i]:
                ans +=1
        if ans == 1:
            return True
        return False

    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        edges = defaultdict(list)
        count = len(wordList)
        for i in range(count):
            if self.isEdge(beginWord,wordList[i]):
                edges[-1].append(i)
            for j in range(i+1,count):
                if self.isEdge(wordList[i],wordList[j]):
                    edges[i].append(j)
                    edges[j].append(i)
        vis = [False] * count
        queue = deque([-1])
        level = 1
        while queue:
            size = len(queue)
            for _ in range(size):
                u = queue.popleft()
                print(u,edges[u])
                for v in edges[u]:
                    print(wordList[v],level)
                    if wordList[v] == endWord:
                        return level + 1
                    if not vis[v]:
                        vis[v] = True
                        queue.append(v)
            level +=1
        return 0


