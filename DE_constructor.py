class Emp():

   company = 'XYZ'
   
   def __init__(self,emp_name,emp_dept):
      self.emp_name = emp_name
      self.emp_dept = emp_dept

   def info(self):
     print(f"Emp {self.emp_name} works in {self.emp_dept} , {self.company}")

   @classmethod
   def changeInClass(cls,company):
      cls.company = company

   @staticmethod
   def addition(x,y):
        print("Yo static method! " , x+y)



emp1 = Emp("Tushant","IT") 
emp1.changeInClass("Yo New company") 
print(emp1.company)
# emp1.info()   
# emp1.addition(2,3)           #BTS emp1.addition(emp1,2,3)  