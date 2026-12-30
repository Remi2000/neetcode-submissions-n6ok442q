class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        res = []

        for i in range(len(intervals)):
            start, end = intervals[i]

            if end < newInterval[0]:
                # 左边：直接加入 res
                res.append(intervals[i])

            elif start > newInterval[1]:
                # 右边：加入新区间和剩余区间
                res.append(newInterval)
                res.extend(intervals[i:])
                # 提前 return
                return res

            else:
                # 重叠：更新 newInterval 的左右边界
                newInterval[0] = min(start, newInterval[0])
                newInterval[1] = max(end, newInterval[1])

        # 循环结束后，别忘了处理 newInterval
        res.append(newInterval)

        return res