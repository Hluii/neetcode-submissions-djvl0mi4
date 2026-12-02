class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # make a dict [opp_val, index]
        # populate dict of opps
        # and check for the opp in dict
        opps = defaultdict(int)
        for i,num in enumerate(nums):
            opp = target - num
            print(num, opp, i)
            if num in opps:
                print("found")
                return [opps[num], i]
            opps[opp] = i
        print(opps)
        return [0,0]