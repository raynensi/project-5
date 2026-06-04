
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Employee(Person):
    def __init__(self,name,age,emp_id,salary):
        super().__init__(name,age)
        self.emp_id=emp_id
        self.salary= salary
    def display(self):
        super().display()
        print(f"Employee ID : {self.emp_id}")
        print(f"Salary: {self.salary}")

class Manager(Employee):
    def __init__(self,name,age,emp_id, salary,department):
        super().__init__(name, age, emp_id, salary)
        self.department= department
    def display(self):
        super().display()
        print(f"Department: {self.department}")

#main program
person = None
employee = None
manager= None

print("--- Python OOP Project: Employee Mnagement system ---")

while True:
    print("Choose an opereation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice:")

    if choice == '1':
        name=input("Enter Name: ")
        age=int(input("Enter your age:"))
        person=Person(name,age)
        print(f"Person created with name:{name} and age: {age}.")

    elif choice=='2':
        name=input("Enter Name: ")
        age=int(input("Enter your age:"))
        emp_id=input(" EnterEmployee ID:")
        salary=float(input("Enter your salary:"))
        employee=Employee(name,age,emp_id,salary)
        print(f"Employee created with name:{name}, age:{age}, Id:{emp_id} and salary:{salary}.")

    elif choice=='3':
        name=input("Enter Name: ")
        age=int(input("Enter your age:"))
        emp_id=input(" EnterEmployee ID:")
        salary=float(input("Enter your salary:"))
        employee=Employee(name,age,emp_id,salary)
        department=input("Enter your department:")
        manager=Manager(name,age,emp_id,salary,department)
        print(f"Manager created with name:{name}, age:{age}, salary:{salary}, ID:{emp_id} and department:{department}")

    elif choice=='4':
        print("Choose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        show=input("Enter your choice :")
        
        if show=='1' and person:
            print("Person Details:")
            person.display()
        elif show=='2'and employee:
            print("Employee Details:")
            employee.display()
        elif show=='3' and manager:
            print("Manager Details:")
            manager.display()
        else:
            print("No data found.Create it first.")

    elif choice=='5':
        print("Existing the system.All resources have been freed.")
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")       







