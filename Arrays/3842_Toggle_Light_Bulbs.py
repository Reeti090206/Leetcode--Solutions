# Count the frequency of each bulb using Counter.
# Keep only elements with odd frequencies because even occurrences cancel out.
# Sort the remaining elements in ascending order and return them.


class Solution(object):
    def toggleLightBulbs(self, bulbs):
        freq =  {}
        for i in bulbs:
            freq[i] = freq.get(i,0)+1
        ans = []
        for i in freq:
            if freq[i] % 2  != 0:
                ans.append(i)
        
        return sorted(ans)
