# List of dictionaries

student_record = [{"name":"Shreya", "roll_num":10, "marks":100},
                  {"name":"Raj", "roll_num":20, "marks":90}]

print(student_record)

for value in student_record:
    print(value)

# Append

student_record.append({"name":"Kailas", "roll_num":30, "marks":80})

# POP

student_record.pop()

print(student_record)