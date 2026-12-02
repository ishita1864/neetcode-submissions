class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for k in range(len(nums)):
            if nums[k] not in d.keys():
                d[nums[k]]=[k]
            else:
                d[nums[k]].append(k)


        for i in range(len(nums)):
            pair = target-nums[i]
            if pair in d.keys():
                for j in d[pair]:
                    if j != i:
                        return [i, j]


                # if d[pair]>i:
                #     return [i, d[pair]]
                # return [d[pair] , i] 

# k=0, 3: 0
# k=1, 4: 1
# k=2, 5: 2
# k=3, 6: 3

# i=0, pair=7-3=4, d[4] = 1 , 1>0 -> [0,1]