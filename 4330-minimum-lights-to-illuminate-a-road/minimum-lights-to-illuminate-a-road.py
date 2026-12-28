
class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        coverage = 0
        extra_right = -1

        for i in range(n):
            coverage += diff[i]

            if coverage > 0 or i <= extra_right:
                continue

            ans += 1
            extra_right = min(n - 1, i + 2)

        return ans