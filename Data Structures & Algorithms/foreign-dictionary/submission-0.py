class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        edges = defaultdict(set)
        char_exists = set()
        duplicate = set()

        def decrypt(word1,word2):
            if word1 == word2:
                return True
            len1,len2 = len(word1),len(word2)
            for i in range(min(len1,len2)):
                if word1[i] != word2[i]:
                    edges[word1[i]].add(word2[i])
                    return True
            return len1 < len2

        for i in range(n):
            for c in words[i]:
                char_exists.add(c)
            if words[i] in duplicate:
                continue
            duplicate.add(words[i])
            for j in range(i+1,n):
                if not decrypt(words[i],words[j]):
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
            


        

        