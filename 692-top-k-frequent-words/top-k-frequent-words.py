class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        cnt = Counter(words)
        heap = [(-c, w) for w, c in cnt.items()]
        heapify(heap)
        return [heappop(heap)[1] for _ in range(k)]
        