class Solution:
    def spiralMatrix(
        self, m: int, n: int, head: Optional[ListNode]
    ) -> List[List[int]]:
        res = [[-1] * n for _ in range(m)]
        top, bottom = 0, m - 1
        left, right = 0, n - 1

        while head:
            for c in range(left, right + 1):
                if not head:
                    return res
                res[top][c] = head.val
                head = head.next
            top += 1

            for r in range(top, bottom + 1):
                if not head:
                    return res
                res[r][right] = head.val
                head = head.next
            right -= 1

            for c in range(right, left - 1, -1):
                if not head:
                    return res
                res[bottom][c] = head.val
                head = head.next
            bottom -= 1

            for r in range(bottom, top - 1, -1):
                if not head:
                    return res
                res[r][left] = head.val
                head = head.next
            left += 1

        return res