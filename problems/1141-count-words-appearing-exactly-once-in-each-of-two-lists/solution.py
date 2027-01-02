from collections import Counter

def count_common_unique(list1, list2):
    # list1: list of strings
    # list2: list of strings
    # return an integer

    freq1 = Counter(list1)
    freq2 = Counter(list2)

    cnt = 0

    for word in freq1 :
        if freq1[word] == 1 and freq2[word] == 1 :
            cnt += 1

    return cnt