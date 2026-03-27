class A:
    def __init__(self,a):
        self.a = a
    def __lt__(self, other):
        if(self.a<other.a):
            return "ob1 is less than ob2"
        else:
            return "ob2 is less than ob1"
    def __eq__(self, other):
        if(self.a == other.a):
            return "both are equal "
        else:
            return "both are not equal"
ob1 = A(8)
ob2 = A(4)
print("passed Value :", ob1.a, ob2.a)
print(ob1 < ob2)

ob3 = A(5)
ob4 = A(5)
print("passed Value :", ob3.a, ob4.a)
print(ob3 == ob4)

    