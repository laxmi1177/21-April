# def dict_freq(str1):
#     freq = {}

#     for char in str1:
#         freq[char] = freq.get(char, 0) + 1

#     return freq
# print(dict_freq("HELLO"))

#----------task-2----------------------------------


def commonKey(dict1, dict2):
    dict3 = {}

    for key in dict1:
        if key in dict2:
            dict3[key] = dict1[key] + dict2[key]

    print(dict3)


keys1 = input().split()
values1 = list(map(int, input().split()))

keys2 = input().split()
values2 = list(map(int, input().split()))

dict1 = dict(zip(keys1, values1))
dict2 = dict(zip(keys2, values2))

commonKey(dict1, dict2)