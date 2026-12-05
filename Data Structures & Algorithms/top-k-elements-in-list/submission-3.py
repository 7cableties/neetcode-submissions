class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # hashmap to count the occurences of each number/element in the input array
        counts = {} 

        # count the occurrences
        for num in nums:
            # increments the count for a given key (num)
            # if key isn't in the hashmap, create the instance initialised to 0, then increment by 1
            counts[num] = counts.get(num, 0) + 1
        
        # create the list of buckets (BOUNDED by input array)
        # the number of buckets depends on the length of the input array + 1 
        # (index = 0 empty list i.e. no occurences hence unused, index = 1 list of all numbers with one occurence, etc)
        # to add an number to the occurences list, we append to the list
        buckets = [[] for _ in range(len(nums)+1)]

        # populate the buckets (bucket sort)
        # each value of each key in the hashmap maps to the bucket index.
        for num, count in counts.items(): # items returns the key AND value at once   
            buckets[count].append(num)
        
        # in this neetcode it's guaranteed not to happen
        # if (len(buckets) - 1) == k
            # return None # or [] 
        # we append k most frequent values to this.
        result = []

        # we always traverse the list of buckets from the end (highest index - 1) regardless of k 
        # as we want MOST frequent (highest index by nature is the most frequent)
        # starts at index = len(buckets) - 1
        # stops at index = 0
        # steps by -1 (decrement) 
        for count in range(len(buckets)-1, 0, -1):
            # in each bucket, collect k most frequent until we reach k values in our result list and return
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result



