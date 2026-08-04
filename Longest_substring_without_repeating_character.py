"""
Problem Statement: 
Given a string s, find the length of the longest substring without duplicate characters.
"""

"""
Intuition:
Lets take an example:
s = "abba"

We need to find the longest substring without duplicates, that means no character in the substring should be same. Looking at
the example string s, we see that either "ab" or "ba" are valid substring with lenght 2, but not "bb" or "abba" itself as 
there are repeating characters.
"""

"We can use sliding window to solve the problem"

def maximum_length(s: str):

    # we initialize left pointer which starts at 0, max_length as 0 because initially there is no window, and a character map 
    # to track the position of each character seen as we traverse throught the input string.
    left = 0
    max_length = 0
    char_map = {} # will store {character: index}

    for right in range(len(s) - 1):
        # now we check if char exists in char_map and also check if the index of the existing character is less than or equal to left pointer value
        if s[right] in char_map and char_map[s[right]] >= left:
            left = char_map[s[right]] + 1

        char_map[s[right]] = right # adding character to the character map

        max_length = max(max_length, right - left + 1) # max_length is the maximum of current maximum and the two pointer difference + 1

    return max_length

s = "abba"
print(maximum_length(s)) # 2

"""
Let's trace through the example:
s = "abba"
right = 0, left = 0, max_length = 0
- s[0] = 'a', not in char_map, so add it: char_map = {'a': 0}
- max_length = max(0, 0-0+1) = 1

right = 1, left = 0, max_length = 1
- s[1] = 'b', not in char_map, so add it: char_map = {'a': 0, 'b': 1}
- max_length = max(1, 1-0+1) = 2

right = 2, left = 0, max_length = 2
- s[2] = 'b', in char_map and char_map['b'] >= left (1 >= 0), so update left: left = 1 + 1 = 2
- update char_map: char_map = {'a': 0, 'b': 2}
- max_length = max(2, 2-2+1) = 2

right = 3, left = 2, max_length = 2
- s[3] = 'a', in char_map and char_map['a'] >= left (0 >= 2), this fails so we don't update left
- update char_map: char_map = {'a': 3, 'b': 2}
- max_length = max(2, 3-2+1) = 2

Return max_length which is the length of the longest substring without repeating characters.
"""