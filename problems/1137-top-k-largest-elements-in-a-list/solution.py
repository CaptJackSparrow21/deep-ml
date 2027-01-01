def top_three_largest(values):
    # values: list of numbers
    # return the three largest values in descending order

    return sorted(values, reverse = True) [: 3]

    # values = sorted(values, reverse = True)
    # ans = []
    # n = len(values)
    # if n < 3 :
    #     return values

    # for i in range(3) :
    #     ans.append(values[i])

    # return ans