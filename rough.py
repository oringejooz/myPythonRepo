# freq = [3, 4, 1, 2, 0]
# freq_values = sorted(freq, reverse=True)
# print(freq_values)

# deletions = 0
# for i in range(3, len(freq_values)):
#     print(freq_values[i])
#     deletions += freq_values[i]
import math
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(math.sqrt(n))
