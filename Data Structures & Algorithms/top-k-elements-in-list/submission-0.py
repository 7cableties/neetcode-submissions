class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        freq = {}

        for i in nums:

            if i not in freq.keys():
                freq[i] = 1
            else:
                freq[i] += 1

        return sorted(freq, key=freq.get, reverse=True)[:k]
