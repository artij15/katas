def grade_report(marks):

    if marks >= 90 and marks<=100:
        return 'A'
    elif marks >= 80 and marks<=89:
        return 'B'
    elif marks >= 70 and marks<=79:
        return 'C'
    elif marks >= 60 and marks<=69:
        return 'D'
    elif marks<60 and marks>=0:
        return 'F'
    else:
        return 'Invalid score'

 #grade_report(95) --> 'A'
#grade_report(82) --> 'B'
#grade_report(59 --> 'F'   

def test_check_if_grade_A_is_correctly_returned():
    assert grade_report(95)=='A'
def test_check_if_grade_B_is_correctly_returned():
    assert grade_report(82)=='B'
def test_check_if_grade_F_is_correctly_returned():
    assert grade_report(59)=='F'
def test_check_if_grade_C_is_correctly_returned():
    assert grade_report(60)=='D'
def test_check_if_grade_D_is_correctly_returned():
    assert grade_report(79)=='C'
def test_check_if_invalid_score_is_correctly_returned():
    assert grade_report(200)=='Invalid score'
def test_check_if_negative_score_is_correctly_returned():
    assert grade_report(-200)=='Invalid score'

print(grade_report(674))
