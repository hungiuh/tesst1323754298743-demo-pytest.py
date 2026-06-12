import pytest 

def divide(first_num:float, second_num:float)->float:
    result = first_num/second_num
    return result

def test_happy_case():
    assert divide(10.0, 5.0) == 2