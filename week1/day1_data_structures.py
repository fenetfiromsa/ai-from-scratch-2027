students = [
    {
        "name": "dawit",
        "courses": {"AI" : 4, "algorithm": 3.75, "database": 3.9},
        "skills": {"python", "linux", "git"}
    },
    {
        "name": "fenet",
        "courses": {"AI" : 4, "algorithm": 3.75, "database": 3.9},
        "skills": {"python", "linux", "git"}
    },
    {
        "name": "feven",
        "courses": {"AI" : 4, "algorithm": 3.75, "database": 3.9},
        "skills": {"python", "linux", "git"}
    },
    {
        "name": "ephi",
        "courses": {"AI" : 4, "algorithm": 3.75, "database": 3.9},
        "skills": {"python", "linux", "git"}
    }, 
    {
        "name": "fiker",
        "courses": {"AI" : 4, "algorithm": 3.75, "database": 3.9},
        "skills": {"python", "linux", "git"}
    },
]

final = {}
for stud in students:
    totalavg = 0
    
    
    

    grades = stud["courses"].values()
    totalavg = sum(grades) / len(grades)
    
    
    final[stud["name"]:totalavg]

