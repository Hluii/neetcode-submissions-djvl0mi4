class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sort each word and put into a  dict [sorted, og_word]
        ana_map = defaultdict(list)
        for word in strs:
            sorted_word = sorted(word)
            ana_map[str(sorted_word)].append(word)
        return list(ana_map.values())