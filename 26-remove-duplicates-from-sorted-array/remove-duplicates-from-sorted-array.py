# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         temp_list = []

#         i = 0

#         while i < len(nums):
#             temp_list.append(nums[i])
            
#             while i + 1 < len(nums) and nums[i] == nums[i + 1]:
#                 i += 1

#             i += 1

#         nums[:len(temp_list)] = temp_list
            
#         return len(temp_list)


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k=1
        for i in range(1,len(nums)):
            if nums[i]!=nums[i-1]:
                nums[k]=nums[i]
                k+=1

        return k
        


                        