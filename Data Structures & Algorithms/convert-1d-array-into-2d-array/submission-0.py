class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        if m * n != len(original):
            return []

        res = []
        idx = 0
        for r in range(m):
            row = []
            for c in range(n):
                row.append(original[idx])
                idx += 1
            res.append(row)
        return res