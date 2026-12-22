class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        edges = defaultdict(set)
        char_exists = set()
        duplicate = set()

        def decrypt(x):
            if words[x] == words[x+1]:
                return True
            len1,len2 = len(words[x]),len(words[x+1])
            if len1 > len2 and words[x+1] in words[x]:
                return False
            for i in range(min(len1,len2)):
                if words[x][i] != words[x+1][i]:
                    edges[words[x][i]].add(words[x+1][i])
                    return True
            return True

        for i in range(n):
            for c in words[i]:
                char_exists.add(c)
            if i == n-1:
                break
            if not decrypt(i):
                return ""

        def topologicalSort():
            indegree = {c:0 for c in char_exists}
            for u,vset in edges.items():
                for v in vset:
                    indegree[v]+=1
            ordering = ""
            queue = deque([u for u, count in indegree.items() if count == 0])
            while queue:
                u = queue.popleft()
                ordering = ordering + u
                for v in edges[u]:
                    if v in indegree:
                        indegree[v]-=1
                        if indegree[v] == 0:
                            queue.append(v)
                del indegree[u]
            if indegree:
                return ""
            return ordering
        
        return topologicalSort()
            


        

        