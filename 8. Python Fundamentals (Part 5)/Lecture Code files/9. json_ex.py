# import json

# json_str = '{"name": "Milan", "isTeacher":null}'

# py_obj = json.loads(json_str)

# print(type(py_obj), py_obj) #<class 'dict'> {'name': 'Milan', 'isTeacher': None}



# import json

# py_obj = {
#     "name": "Shradha",
#     "isTeacher": None
# }

# json_str = json.dumps(py_obj)

# print(type(json_str), json_str)

# import json

# with open("data.json", "r") as f:
#     py_obj = json.load(f)
#     print(type(py_obj), py_obj)

# # <class 'dict'> {'name': 'Milan', 'isTeacher': True, 
# # 'address': {'city': 'KTM', 'country': 'India'}, 
# # 'subjects': ['Python', 'AI/ML']}


import json

data = {
    "name": "Shradha",
    "age": 27,
    "isTeacher": True
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=4, sort_keys=True)
    
