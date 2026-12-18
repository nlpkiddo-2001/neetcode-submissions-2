class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}
        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in freq_map.items():
            buckets[count].append(num)
        

        result = []
        for count in range(len(nums), -1, -1):
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result
        