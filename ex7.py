
students = {
     101: {'name': 'aditi',"score":[20 , 20 , 25]},
     102: {'name': 'rahul',"score":[45 , 60 , 50]},
     103: {'name': 'Sneha',"score":[10, 14, 95]},
     104: {'name': 'karan',"score":[40, 30, 40]},
     105: {'name': 'priya',"score":[50 ,51, 47, 33]}

}
#cal avg score and flag pass and fail
for sid, details in students.items():
    avg = sum(details['score']) / len(details['score'])
    details['avg'] = avg
    details["passed"] = avg >= 30

print("student who passed:")
for sid, details in students.items():
    if details["passed"]:
       print(details["name"])
 
