from functools import reduce

def map_func(dct):
    su = reduce(s, dct["price"])
    av = su / len(dct["price"])
    return {'category' : dct['category'], "average_price" : av}
  
def s(x,y):
    return (x+y)

def filter_func(dct):
    return dct["average_price"] > 50

categories = ["Electronics", "Home", "Sports", "Books", "Clothing", "Toys"]

grouped=dict()
for cat in categories:
    grouped[cat] = []

for dct in random_dataset:
    grouped[dct["category"]].append(dct["price"])

l = [{"category": cat, "price": prices} for cat, prices in grouped.items()]

mapped = list(map(map_func, l))
list(filter(filter_func, mapped))