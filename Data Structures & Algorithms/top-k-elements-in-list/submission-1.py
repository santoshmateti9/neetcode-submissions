class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in nums:
            d[i] = d.get(i,0) + 1
        sortedfrq = sorted(d.items(),key = lambda x:x[1],reverse= True)
        app = []
        for i in range(k):
            app.append(sortedfrq[i][0])
        return app