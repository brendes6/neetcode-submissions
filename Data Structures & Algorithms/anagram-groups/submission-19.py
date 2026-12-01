class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Strategy: strings can be grouped together
        # by having same freqs of characters:
        # either determined via sorted strings or l-26 string of 0/123

        # we need to find a common factor with anagram strings and
        # hash them together in a dictionary. Can be string sorted


        groups = defaultdict(list)

        for s in strs:
            groups[str(sorted(s))].append(s)
        
        return list(groups.values())

        