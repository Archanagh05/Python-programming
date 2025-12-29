# # # Find the longest common prefix string among an array of strings. Input: ["flower","flow","flight"]

# ls = ["flower","flow","flight"]

# for i in ls:
#     for j in ls:
#         if i !=j:
#             if i in j:
#                 print(i)


l = ["flower", "flow", "flight"]

prefix = l[0]

for word in l[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]
        if prefix == "":
            break

print(prefix)
