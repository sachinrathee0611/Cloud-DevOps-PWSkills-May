import math

def testequalcheck():
    var1 = 10
    assert var1 == 10

def testmultiplication():
    var1 = 9*8
    assert var1 == 70

def testsquare():
    var1 = 20
    assert var1 * var1 == 400

def testsquareroot():
    var1 = 81
    assert math.sqrt(var1) == 11
    