class Solution:
    def appendCharacters(self, s: str, t: str) -> int:

        """

        Appraoch

        coachingd    coding

        Approach: So this is obviously a two pointer problem. I'm going to
        have a pointer at the start of both strings, and increment the pointer
        on s until it reaches the t value we need, then increment both.
        If we exceed t, return 0.
        If we exceed s, return len(t) - t_ptr

        """


        s_ptr, t_ptr = 0, 0

        while s_ptr < len(s) and t_ptr < len(t):

            if s[s_ptr] == t[t_ptr]:
                t_ptr += 1
            
            s_ptr += 1
        
        
        return len(t) - t_ptr

        