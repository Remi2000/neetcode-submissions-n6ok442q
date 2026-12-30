class Solution:
    def canFinish(self, numCourses: int,
                  prerequisites: List[List[int]]) -> bool:

        preMap = {i: [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visiting = set()

        def dfs(crs):
            # 1. 有环，无法完成
            if crs in visiting:
                return False

            # 2. 没有需要检查的前置课程
            if not preMap[crs]:
                return True

            # 3. 开始检查当前课程
            visiting.add(crs)

            # 4. 检查所有前置课程
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False

            # 5. 退出当前递归路径
            visiting.remove(crs)

            # 6. 标记已经确认可以完成
            preMap[crs] = []

            # 7. 当前课程可以完成
            return True

        # 8. 检查所有课程
        for crs in range(numCourses):
            if not dfs(crs):
                return False

        return True