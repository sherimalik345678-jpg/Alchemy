
from sqlalchemy import create_engine, Column, Integer, String, func, and_, or_
from sqlalchemy.orm import declarative_base, sessionmaker
Base = declarative_base()
engine = create_engine('sqlite:///company.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()
class Employee(Base):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)
    salary = Column(Integer)
    department = Column(String)
Base.metadata.create_all(engine)
# -------------------------------
e1 = Employee(name="Ali", age=25, salary=50000, department="IT")
e2 = Employee(name="Sara", age=30, salary=70000, department="HR")
e3 = Employee(name="Ahmed", age=28, salary=60000, department="IT")

session.add_all([e1, e2, e3])
session.commit()

print("\nData Inserted\n")
# -------------------------------
print("\n Employees with salary > 55000")
result = session.query(Employee).filter(Employee.salary > 55000).all()

for emp in result:
    print(emp.name, emp.salary)
# -------------------------------
print("\n AND condition (age > 25 AND salary > 55000)")
result = session.query(Employee).filter(
    and_(Employee.age > 25, Employee.salary > 55000)
).all()

for emp in result:
    print(emp.name, emp.age, emp.salary)
# OR CONDITION
# -------------------------------
print("\nOR condition (department = IT OR salary > 65000)")
result = session.query(Employee).filter(
    or_(Employee.department == "IT", Employee.salary > 65000)
).all()

for emp in result:
    print(emp.name, emp.department, emp.salary)
# -------------------------------
print("\n Order by salary DESC")
result = session.query(Employee).order_by(Employee.salary.desc()).all()

for emp in result:
    print(emp.name, emp.salary)
# GROUP BY + COUNT
# -------------------------------
print("\n Group by department (count employees)")
result = session.query(Employee.department, func.count(Employee.id))\
    .group_by(Employee.department)\
    .all()

for dept, count in result:
    print(dept, ":", count)
# AGGREGATE FUNCTIONS
# -------------------------------
print("\nAverage Salary")
avg_salary = session.query(func.avg(Employee.salary)).scalar()
print("Average Salary:", avg_salary)

print("\nTotal Salary")
total_salary = session.query(func.sum(Employee.salary)).scalar()
print("Total Salary:", total_salary)

print("\n Total Employees")
total_emp = session.query(func.count(Employee.id)).scalar()
print("Total Employees:", total_emp)