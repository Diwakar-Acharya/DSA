class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        nums = set(nums)
        dummy = ListNode(0, head)

        prev = dummy
        cur = head

        while cur:
            if cur.val in nums:
                cur = prev.next.next
                prev.next = cur
            else:
                cur = cur.next
                prev = prev.next

        return dummy.next