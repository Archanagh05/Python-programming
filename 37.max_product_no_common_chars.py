#  Given a string array words, return the maximum value of length(word[i]) * length(word[j]) where the two words do not share common letters. If no such two words exist, return 0.
 
# Example 1:
# Input: words = ["abcw","baz","foo","bar","xtfn","abcdef"]
# Output: 16
# Explanation: The two words can be "abcw", "xtfn".

words =  ["abcw","baz","foo","bar","xtfn","abcdef"]

max_product=0
for i in range(0,len(words)):
    for j in range(i+1,len(words)):
        common=False
        for k in words[i]:
            if k in words[j]:
                common=True
                break
        
        if not common:
            product=len(words[i])*len(words[j])
            if product>max_product:
                max_product=product
print(max_product)

