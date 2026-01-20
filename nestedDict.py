# num = 12345
# count = 0

# for i in str(num):
#   count += 1
  
# print(count)

# def prime(num):
#   check = True
#   if num == 0 or num == 1:
#     print(f"{num} is not a prime number")
#   elif num > 1:
#     for i in range(2,num):
#       if (num % i) == 0:
#         check = False
#         break
    
#   if check:
#     print(f"{num} is prime number")
#   else:
#     print(f"{num} is not prime number")
    
# prime(11)

# def prime(n):
  
#   if n <= 1:
#     return f"{n} not a prime"
#   else:
#     for i in range(2,n):
#       if n % i == 0:
#         return f"{n} not a prime"
#         break
#       else:
#         return f"{n} is prime"

# print(prime(11))

# def even(l):
#   even = [x for x in l if x % 2 == 0]
#   return even
  
# print(even([1,2,3,4,5,5,6,7,8,9]))

# s = "hello"

# dic = {}

# for i in s:
#   if i in dic:
#     dic[i] += 1
#   else:
#     dic[i] = 1
    
# print(dic)

company = {
    "company_name": "TechNova Solutions",
    "location": "Bangalore",
    "founded": 2016,

    "departments": {
        "Engineering": {
            "manager": "Rahul Sharma",
            "employees": {
                "ENG101": {
                    "name": "Amit Verma",
                    "role": "Frontend Developer",
                    "salary": 75000,
                    "experience": 3
                },
                "ENG102": {
                    "name": "Neha Singh",
                    "role": "Backend Developer",
                    "salary": 85000,
                    "experience": 4
                },
                "ENG103": {
                    "name": "Ravi Kumar",
                    "role": "DevOps Engineer",
                    "salary": 90000,
                    "experience": 5
                }
            }
        },

        "Design": {
            "manager": "Priya Nair",
            "employees": {
                "DES201": {
                    "name": "Sneha Patel",
                    "role": "UI Designer",
                    "salary": 60000,
                    "experience": 2
                },
                "DES202": {
                    "name": "Arjun Mehta",
                    "role": "UX Researcher",
                    "salary": 65000,
                    "experience": 3
                }
            }
        },

        "Marketing": {
            "manager": "Karan Malhotra",
            "employees": {
                "MKT301": {
                    "name": "Ananya Roy",
                    "role": "Digital Marketer",
                    "salary": 55000,
                    "experience": 2
                },
                "MKT302": {
                    "name": "Vikram Joshi",
                    "role": "SEO Specialist",
                    "salary": 50000,
                    "experience": 3
                },
                "MKT303": {
                    "name": "Pooja Iyer",
                    "role": "Content Strategist",
                    "salary": 52000,
                    "experience": 4
                }
            }
        },

        "HR": {
            "manager": "Sunita Rao",
            "employees": {
                "HR401": {
                    "name": "Rohit Menon",
                    "role": "HR Executive",
                    "salary": 48000,
                    "experience": 3
                }
            }
        }
    }
}


employee = company.get("departments",{}).get("Engineering",{}).get("employees",{}).get("ENG103")
print(employee["name"])

print(company["departments"]["Engineering"]["employees"]["ENG101"]["name"])

for key,value in company:
    print(company["departments"])

name = company["departments"]["Engineering"]["employees"]["ENG101"]["name"]
print(name)


#highest salary paid employee
highest_salary = 0
highest_payed_employee = None
for dep_name,dep_data in company["departments"].items():
  for emp_name,emp_data in dep_data["employees"].items():
    salary = emp_data["salary"]
    if salary > highest_salary:
      highest_salary = salary
      highest_payed_employee = {
        "Employee_id":emp_name,
        "Employee_name":emp_data["name"],
        "Employee_Salary":emp_data["salary"],
        "Employee_role":emp_data["role"],
        "Employee_exp":emp_data["experience"],
      }
print(highest_salary)
print(highest_payed_employee)

print(company["departments"]["Engineering"]["employees"]["ENG101"]["salary"])

for emp_name,emp_data in company["departments"].items():
    for dep_id,dep_data in emp_data["employees"].items():
        salary = dep_data["salary"]
        print(salary)