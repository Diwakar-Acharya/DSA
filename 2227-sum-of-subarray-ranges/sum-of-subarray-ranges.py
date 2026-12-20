
# class Solution:
#     def subArrayRanges(self, nums: List[int]) -> int:
#         total = 0
#         n = len(nums)

#         for i in range(n):
#             maxi = nums[i]
#             mini = nums[i]

#             for j in range(i, n):
#                 maxi = max(maxi, nums[j])
#                 mini = min(mini, nums[j])

#                 total += maxi - mini

#         return total



class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        stack = []
        n = len(nums)
        max_sum = 0
        min_sum = 0

        # Sum of subarray maximums
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] <= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1

                max_sum += (i - mid) * (mid - left) * nums[mid]

            if i < n:
                stack.append(i)

        # Sum of subarray minimums
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1

                min_sum += (i - mid) * (mid - left) * nums[mid]

            if i < n:
                stack.append(i)

        return max_sum - min_sum

