from collections import Counter
class Solution:
    def minDeletions(self, s: str, k:int) -> int:
        freq = Counter(s)
        dist = len(freq)
        if dist <= k:
            return 0
        else:
            freq_values = sorted(freq.values(), reverse=True)
            deletions = 0
            for i in range(k, len(freq_values)):
                deletions += freq_values[i]
            return deletions