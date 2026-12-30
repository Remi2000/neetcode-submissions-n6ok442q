class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l = 0
        res = 0

        for r in range(len(s)):
            # 1. 将右边的字符加入 count
            count[s[r]] = count.get(s[r], 0) + 1

            # 2. 判断窗口是否合法
            while (r - l + 1) - max(count.values()) > k:
                # 3. 减少左边字符的出现次数
                count[s[l]] -= 1
                # 4. 移动左指针
                l += 1

            # 5. 更新最长长度
            res = max(res, r - l + 1)

        return res