def remove_duplicates(list_dup):
    return_list = []
    for i in range(0,len(list_dup)):
       if list_dup[i] not in return_list:
           return_list.append(list_dup[i])
    return return_list

print(remove_duplicates([1,2,2,3,3,3,4,4,4,5,5,52,6,42,2,1123,567,-1]))



#############Test############

def test_remove_duplicates():
    assert remove_duplicates([1]) == [1]