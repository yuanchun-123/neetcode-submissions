class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)

        q = deque([(beginWord, 1)])
        words.discard(beginWord)

        while q:
            word, step = q.popleft()
            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    nei = word[:i] + c + word[i+1:]
                    if nei in words:
                        if nei == endWord:
                            return 1 + step
                        words.discard(nei)
                        q.append((nei, step+1))
        return 0


