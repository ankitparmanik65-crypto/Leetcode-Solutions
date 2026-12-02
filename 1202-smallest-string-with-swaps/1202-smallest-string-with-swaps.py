class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # Union-Find (Disjoint Set Union) + Sorting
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
                rootA, rootB = rootB, rootA

            parent[rootB] = rootA

            if rank[rootA] == rank[rootB]:
                rank[rootA] += 1

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(s[i])

        for root in groups:
            groups[root].sort(reverse=True)

        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)