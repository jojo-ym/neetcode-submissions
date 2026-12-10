class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = {} #create empty dictionary to store each number
        freq = [[] for i in range(len(nums) + 1)] #create a list or bucket containing empty lists

        for num in nums:
            counts[num] = 1 + counts.get(num, 0) #insert the actual number and counts its occurences to the counts{} dictionary 

        for num, count in counts.items(): #this loops through the dictionary
            freq[count].append(num) #insert each number into the bucket that matches its frequency

        result = [] # create empty list to store the most frequently occuring numbers

        for i in range(len(freq) - 1, 0, -1): #this loops through the freq[] list backward, starting from highest frequency to lowest
            for num in freq[i]: #this loops through freq[] list
                result.append(num) #insert the number to result[] list
                if len(result) == k: #check if the result[] contains k number
                    return result
        