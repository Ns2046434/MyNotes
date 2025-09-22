import functools

def map_func(dct):
    su = functools.reduce(s, dct["salary"])
    av = su / len(dct["salary"])
    return {'department' : dct['department'], "average_salary" : av}
  
def s(x,y):
    return (x+y)

def filter_func(dict):
    return dict["average_salary"] > 65000

departments = ["Engineering", "HR", "Marketing", "Sales", "Finance", "IT"]

grouped = dict()
for dep in departments:
    grouped[dep] = []

for dct in random_employee_dataset:
    grouped[dct["department"]].append(dct["salary"])

l = [{"department": dept, "salary": salaries} for dept, salaries in grouped.items()]
    
new_l = list(map(map_func, l))
list(filter(filter_func, new_l))