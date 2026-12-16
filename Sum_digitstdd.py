def sum_digits_tdd(num):
    sum=0
    str_num=str(abs(num))
    print(str_num,str_num[0])
    
    for i in range(0,len(str_num)):
        if str_num[i]!= '.':
            sum=sum+int(str_num[i])
   
    return sum



##################################################

# 1. works for single digit
# 2. can add tweo digits together
# 3. can add more than wo together
# 4 ignore decimal points
# 5 ignores - sign

def test_returns_single_digit_when_passed_single_digit():
    assert sum_digits_tdd(5) == 5
def test_returns_single_digit_when_passed_two_digit():
    assert sum_digits_tdd(11) == 2
def test_returns_single_digit_when_passed_three_digit():
    assert sum_digits_tdd(112) == 4
def test_returns_single_digit_when_passed_five_digit():
    assert sum_digits_tdd(12345) == 15
def test_returns_sum_when_passed_decimal_number():
    assert sum_digits_tdd(12345.70) == 22  
def test_returns_sum_when_passed_negative_number():
    assert sum_digits_tdd(-12345.70) == 22


