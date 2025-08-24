def buble_sort(graph_list):
    for r in range(1, len(graph_list)):
        for i in range(0, len(graph_list) - r):
            if graph_list[i] > graph_list[i + 1]:
                graph_list[i], graph_list[i + 1] = graph_list[i + 1], graph_list[i]


def modifyBuble_sort(graph_list):
    for r in range(1, len(graph_list)):
        for i in range(len(graph_list) - r):
            swapped = False
            if graph_list[i] > graph_list[i + 1]:
                graph_list[i], graph_list[i + 1] = graph_list[i + 1], graph_list[i]
                swapped = True
        if not swapped:
            break


def seletion_sort(graph_list):
    n = len(graph_list)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if graph_list[j] < graph_list[min_index]:
                min_index = j
        graph_list[i], graph_list[min_index] = graph_list[min_index], graph_list[i]


l = [56, 76, 34, 78, 90, 23, 48, 71, 89, 24]
# buble_sort(l)
# modifyBuble_sort(l)
# print(l)

seletion_sort(l)
print(l)
