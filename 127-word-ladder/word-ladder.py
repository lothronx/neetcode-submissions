class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        wildcard = string.ascii_lowercase
        q = deque([(beginWord, 1)])

        while q:
            word, step = q.popleft()
            if word == endWord:
                return step
            for i in range(len(word)):
                for char in wildcard:
                    nxt = word[: i] + char + word[i + 1:]
                    if nxt in wordSet:
                        q.append([nxt, step + 1])
                        wordSet.remove(nxt)

        return 0
        