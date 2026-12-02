
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA == rootB:
                return

            if rank[rootA] < rank[rootB]:
                parent[rootA] = rootB
            elif rank[rootA] > rank[rootB]:
                parent[rootB] = rootA
            else:
                parent[rootB] = rootA
                rank[rootA] += 1

        # Connect indices
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        groups = {}

        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        # Sort characters in each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Build the smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
