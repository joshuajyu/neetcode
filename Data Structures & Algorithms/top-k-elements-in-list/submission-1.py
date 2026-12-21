class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numfreq_map: dict[int, int] = {}
        for num in nums:
            numfreq_map[num] = numfreq_map.get(num, 0) + 1
        return [num for num, _ in sorted(numfreq_map.items(), key=lambda item: item[1], reverse=True)[:k]]