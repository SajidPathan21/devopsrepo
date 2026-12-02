# singal inheritance 
"""class company_A:
    def calling_to_Employee_1(self):
        print("Calling a employee 1")

class company_B(company):
    def calling_to_Employee_2(self):
        print("Calling a employee 2")

obj=company_2()
obj.calling_to_Employee()
obj.calling_to_Employee_2()
"""

"""#Multiple Inheritance
class company_A:
    def calling_to_Employee_A(self):
        print("Calling a employee 1")

class company_B:
    def calling_to_Employee_B(self):
        print("Calling a employee 2")


class company_C(company_A,company_B):
    def calling_to_Employee_AB(self):
        print("calling the both a & b")


obj=company_C()
obj.calling_to_Employee_A()
obj.calling_to_Employee_B()
obj.calling_to_Employee_AB()"""



'''# Multilevel inheritance
class company_A:
    def calling_company_A(self):
        print("This is Company A")

class company_B(company_A):
    def calling_company_B(self):
        print("This is Company B")

class company_C(company_B):
    def calling_company_C(self):
        print("This is Company C")

obj=company_C()
obj.calling_company_A()
'''



