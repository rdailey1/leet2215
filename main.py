# class Solution:
#     def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
#         map1, map2 = {},{}

#         for num in nums1:
#             map1[num] = True

#         for num in nums2:
#             map2[num] = True

#         answer1, answer2 = [],[]

#         for key in map1:
#             if key not in map2:
#                 answer1.append(key)
#         for key in map2:
#             if key not in map1:
#                 answer2.append(key)

#         return [answer1, answer2]
    
class Solution:
    def findDifference(self, nums1, nums2):
        s1, s2 = set(nums1), set(nums2)
        ans = [[], []]

        for i in s1:
            if i not in s2:
                ans[0].append(i)
        
        for i in s2:
            if i not in s1:
                ans[1].append(i)
        
        return ans