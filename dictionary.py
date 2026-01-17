student_score = {
    "Harry" : 80,
    "Amit" : 65,
    "Rohit" : 45,
    "Pratik" : 70,
    "ABC" : 95
}
student_grades = {}

for key in student_score:
    if (student_score[key]) >= 95 : 
        student_grades[key] = "Best";
    elif(student_score[key]) >=80 and (student_score[key]) < 95 :
        student_grades[key] = "Better" ;
    elif(student_score[key]) >=70 and (student_score[key]) < 80 :
        student_grades[key] = "Good" ;
    elif(student_score[key]) >45 and (student_score[key]) <= 65 :
        student_grades[key] = "Average" ;
    else :
        student_grades[key] = "Poor"
print(student_grades)
