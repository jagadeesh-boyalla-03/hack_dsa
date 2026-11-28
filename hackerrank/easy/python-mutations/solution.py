def mutate_string(string, position, character):
    ls = list(string)
    for i, c in enumerate(ls):
        if i==position:
            ls[i]=character    
    return "".join(ls)

