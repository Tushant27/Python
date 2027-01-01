class Emp():

   company = 'XYZ'
   
   def __init__(self,emp_name,emp_dept):
      self.emp_name = emp_name
      self.emp_dept = emp_dept

   @property          #Getter
   def info(self):
    return (f"Emp {self.emp_name} works in {self.emp_dept} , {self.company}") #return nh likhenge to "NONE" aayenga output me

   @info.setter
   def info(self,new_empdetails):
      new_empname   =    new_empdetails[0]
      new_empdept    =    new_empdetails[1]

      self.emp_name = new_empname
      self.emp_dept = new_empdept
      


emp1 = Emp("Yo","IT") 
emp1.info = ["Tushant","HR"]
print(emp1.info)
