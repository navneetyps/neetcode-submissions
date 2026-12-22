class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        edges = defaultdict(set)
        char_exists = set()
        duplicate = set()

        def decrypt(x,y):
            if words[x] == words[y]:
                return True
            len1,len2 = len(words[x]),len(words[y])
            for i in range(min(len1,len2)):
                if words[x][i] != words[y][i]:
                    edges[words[x][i]].add(words[y][i])
                    return True
            return len1 < len2

        for i in range(n):
            for c in words[i]:
                char_exists.add(c)
            if i == n-1:
                break
            # if words[i] in duplicate:
            #     continue
            # duplicate.add(words[i])
            if not decrypt(i,i+1):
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
            


        

        