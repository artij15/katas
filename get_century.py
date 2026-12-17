def get_century(year):
    yr = ""
    yr = (str(int(year/100)+1))
    last_digit = 0
    last_digit = int(yr[-1])
    suffix = ""
    match last_digit:
        case 1:
            suffix = "st"
        case 2:
            suffix = "nd"
        case 3:
            suffix = "rd"
        case _:
            suffix = "th"

    return (yr+suffix)

    # print(yr, last_digit, suffix)


print(get_century(1999))
print(get_century(2000))
print(get_century(2100))
print(get_century(9999))









def test_20th_century():
    assert get_century(1999) == '20th' 
def test_19th_century():
    assert get_century(1877) =='19th'
def test_21th_century():
    assert get_century(2004) =='21st' 
def test_100th_century():
    assert get_century(9999) =='100th' 

#get_century(2004)--> '21st'
#get_century(1877) --> '19th'