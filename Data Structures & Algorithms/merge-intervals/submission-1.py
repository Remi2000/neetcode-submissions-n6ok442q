class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []

        for start, end in intervals:
            if not res:
                res.append([start, end])
                continue
            
            pre_end = res[-1][1]

            if start <= pre_end:
                res[-1][1] = max(pre_end, end)
            else:
                res.append([start, end])

        return res