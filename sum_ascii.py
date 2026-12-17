def sum_ascii(names_list):

    highest_score=0
    name_highest=""
    score=0
    for name in names_list:
        name_in_lower=name.lower()
        for char in name_in_lower:
            score+=ord(char)
        if highest_score< score:
            highest_score=score
            name_highest=name

    return name_highest     

print (sum_ascii(['John', 'Amy', 'Priyanka']))     