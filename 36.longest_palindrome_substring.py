# Find the all longest palindromic substring Input: "babad"

s="babad"
longest_substring=[]
max_len=0
for i in range(0,len(s)):
    for j in range(i+1,len(s)+1):
        substring=s[i:j]

        if substring==substring[::-1]:
            current_len=len(substring)

            if current_len>max_len:
                max_len=current_len
                longest_substring=[substring]

            elif current_len==max_len:
                if substring not in longest_substring:
                    longest_substring.append(substring)

print(longest_substring)

