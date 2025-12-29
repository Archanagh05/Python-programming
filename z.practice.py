# # Find the longest common prefix string among an array of strings. Input: ["flower","flow","flight"]

ls = ["flower","flow","flight"]

for i in ls:
    for j in ls:
        if i !=j:
            if i in j:
                print(i)
                