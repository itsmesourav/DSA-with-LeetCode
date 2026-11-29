class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                result.append(True)
                continue

            possible = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (px == pu and py == pv) or (px == pv and py == pu):
                    possible = False
                    break

            if possible:
                parent[pu] = pv
                result.append(True)
            else:
                result.append(False)

        return result