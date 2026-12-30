import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l = 1
        r = max(piles)
        res = r

        while l <= r:

            # 1. 计算当前吃香蕉的速度 k
            k = (l + r) // 2

            # 2. 初始化 hours
            hours = 0

            # 3. 遍历所有香蕉堆，计算总时间
            for pile in piles:
                hours += math.ceil(pile/k)

            # 4. 判断能不能在 h 小时内吃完
            if hours <= h:
                # 保存答案，尝试更慢的速度
                res = k
                r = k - 1
            else:
                # 尝试更快的速度
                l = k + 1

        return res