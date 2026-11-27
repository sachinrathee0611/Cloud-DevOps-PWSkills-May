#importing Pytest so as we can create decorators out of it! REMEMBER, you DO NOT NEED TO import Pytest to simply run the test cases!
import pytest

# Creating a Pytest decorator, a Marker, to mark the test cases with custom names!
@pytest.mark.less
def testsmallerthan():    # Creating a test function marked as 'less'
    num1 = 80                               # Defining a local variable
    assert num1 < 50                        # Using 'assert' to validate if num 1 is less than 50o

@pytest.mark.big
def testgreaterthanequalsto():
    num1 = 60
    assert num1 >= 60

@pytest.mark.big
def testgreaterthan():
    num1 = 2
    assert num1 > -1

def test_divisibility_by_15(number):
    assert number%15 == 0