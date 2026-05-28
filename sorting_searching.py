def bubble_sort(ids):

    n = len(ids)

    for i in range(n):

        for j in range(0, n-i-1):

            if ids[j] > ids[j+1]:

                ids[j], ids[j+1] = ids[j+1], ids[j]

    return ids


def linear_search(ids, target):

    for i in range(len(ids)):

        if ids[i] == target:
            return i

    return -1