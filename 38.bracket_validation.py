# 3. Given a string s containing just the characters '(', ')', '{', '}', '[', and ']', determine if the input string is valid.
# Example 1:
# Input: s = "()"
# Output: true
 
# Example 2:
# Input: s = "()[]{}"
# Output: true
 
# Example 3:
# Input: s = "(]"

# Example 4:
# Input: s =  "{[()]}"


s = "{([)]}"
result= "true"
stack=[]
for i in s:
    if i=="(" or i=="[" or i=="{":
        stack.append(i)
        
    else:
        if not stack:
            result="false"
            break
        
        top=stack.pop()
        if i==")" and top!="(":
            result="false"
        if i=="}" and top!="{":
            result="false"
        if i=="]" and  top!="[":
            result="false"
if stack:  # Check if any unmatched brackets left
    result = "false"
print(result)


    