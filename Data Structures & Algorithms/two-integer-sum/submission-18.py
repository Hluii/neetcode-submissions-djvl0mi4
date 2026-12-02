class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # make a dict [opp_val, index]
        # populate dict of opps
        # and check for the opp in dict
        opps = defaultdict(int)
        for i,num in enumerate(nums):
            if num in opps:
                return [opps[num], i]
            opps[target - num] = i
        return [0,0]