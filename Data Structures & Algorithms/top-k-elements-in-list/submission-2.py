class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        freq = {}

        for i in nums:

            freq[i] = freq.get(i, 0) + 1 

        # use bucket sort to get o(n) or sort using min heap to get o(n log k)
        return sorted(freq, key=freq.get)[-k:]
