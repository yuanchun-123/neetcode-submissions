class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)

        if endWord not in words:
            return 0

        q = deque([(beginWord, 1)])
        words.discard(beginWord)

        while q:
            word, step = q.popleft()

            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    nei = word[:i] + c + word[i+1:]
                    if nei in words:
                        if nei == endWord:
                            return step + 1
                        words.discard(nei)
                        q.append((nei, step+1))
        return 0
