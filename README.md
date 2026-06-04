*README - Employee Management System

A console-based Python program demonstrating Object-Oriented Programming with inheritance.

### *What it does*
Manages Person, Employee, and Manager objects through a menu system. Shows how inheritance and method overriding work in Python.

### *Features*
1. *Create a Person* - Stores name and age
2. *Create an Employee* - Inherits from Person, adds employee ID and salary  
3. *Create a Manager* - Inherits from Employee, adds department
4. *Show Details* - Displays details using method overriding
5. *Exit* - Closes the program

### *How to Run*
python oop_wrapper.py
Follow the menu and enter choice 1-5. You must create an object before viewing its details.

### *OOP Concepts Used*
- *Inheritance*: `Employee(Person)` and `Manager(Employee)`
- *Method Overriding*: `display()` method redefined in child classes
- *super()*: Calls parent class constructor and method
- *Encapsulation*: Data stored inside class objects

### *Class Structure*
Person
  ├── name, age
  └── display()

Employee (inherits Person)
  ├── emp_id, salary
  └── display() [overrides Person]

Manager (inherits Employee)  
  ├── department
  └── display() [overrides Employee]
### *Sample Output*
Enter your choice: 1
Enter Name: John Doe
Enter Age: 30
Person created with name: John Doe and age: 30.
