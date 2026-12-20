x = "Honey Singh"

print(x.upper())
print(x.lower())
print(x.capitalize())
print(x.replace("H", "T"))
print(x.replace("Ho", "T"))

my_list = x.split()
print(my_list)              #['Honey', 'Singh']

file = "raw_data.csv"
if (file.endswith("csv")):
    print("CSV File")

file = "raw_data.csv"
if (file.startswith("raw")):
    print("RAW File")

statement = "Yo Yo Honey Singh"
print(statement.count("Yo"))          #2

demo_str="Hello"
demo_var = "10"

print(demo_str.isnumeric())       #False
print(demo_var.isnumeric())       #True

demo_var = "10abc"

print(demo_var.isalnum()) 

------------------------------------------------------------



employee_name = "Rahul123"

employee_name = employee_name.strip()

print(employee_name)

if (employee_name.isalpha() == True) :
    print("Invalid Employee Name")
else:
    print("Valid Employee Name")
