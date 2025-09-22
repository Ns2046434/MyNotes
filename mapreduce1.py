import functools

def map_func(dct):
    su = functools.reduce(s, dct["scores"])
    av = su / len(dct["scores"])
    dct.pop("scores")
    dct["average_score"] = av
    return dct

def filter_func(dct):
    return dct["average_score"] > 90
    
def s(x,y):
    return (x+y)
    
l = random_student_dataset
list(map(map_func, l))
list(filter(filter_func, l))