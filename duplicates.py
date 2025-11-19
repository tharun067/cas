def remove_duplicates(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

numbers = [4,2,4,5,2,3,5,1]
result = remove_duplicates(numbers)
print(result)