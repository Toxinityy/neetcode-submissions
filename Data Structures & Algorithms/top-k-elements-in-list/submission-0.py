class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:        
        counts = Counter(nums)
        # res = counts.nlargest(k, counts, key=counts.get)
        res = []
        for key, count in counts.most_common(k):
            res.append(key)

        return res
