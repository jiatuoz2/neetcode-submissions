class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if beginWord == endWord:
            return 0

        edges = defaultdict(list) 
        levels = defaultdict(int)
        n = len(wordList)

        for i in range(n):
            other = wordList[i]
            cnt = 0

            for k in range(len(beginWord)):
                if beginWord[k] != other[k]:
                    cnt += 1
                    if cnt > 1:
                        break
            if cnt == 1:
                edges[beginWord].append(other)
                edges[other].append(beginWord)

        for i in range(n): 
            word1 = wordList[i]
            for j in range(i + 1, n):
                word2 = wordList[j]
                cnt = 0

                for k in range(len(beginWord)):
                    if word1[k] != word2[k]:
                        cnt += 1
                        if cnt > 1:
                            break
                if cnt == 1:
                    edges[word1].append(word2)
                    edges[word2].append(word1)
        
        # bfs
        queue = deque()
        queue.append(beginWord)
        levels[beginWord] = 1

        while len(queue):
            front = queue.popleft()
            level = levels[front]
            
            for neighbor in edges[front]:
                if levels[neighbor] == 0:
                    queue.append(neighbor)
                    levels[neighbor] = level + 1
        
        return levels[endWord]
