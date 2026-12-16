def get_century(year):

    return(str(int(year/100)+1)+'th')

#print (get_century(1999))



def test_20th_century():
    assert get_century(1999) == '20th' 
def test_19th_century():
    assert get_century(1877) =='19th'
def test_21th_century():
    assert get_century(2004) =='21st' 
def test_100th_century():
    assert get_century(9999) =='100th' 

#get_century(2004)--> '21st'
#get_century(1877) --> '19th' */