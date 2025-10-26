def flick_switch(lst):
    res, state = [], True

    for item in lst:
        if item == 'flick':
            state = not state
        res.append(state)
    return res
    


print(flick_switch(['codewars', 'flick', 'code', 'wars']))
print(flick_switch(['bicycle', 'jarmony', 'flick', 'sheep', 'flick']))