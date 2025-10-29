def checker(arr):
    results = []
    for item in arr:
        if type(item) == int:
            results.append(item ** 2)
    return results


print(checker([1,2,"Gym", 4, 5]))
