import numpy as np
import pandas as pd
courses = pd.read_csv('pandas&matplotlib/courses.csv')
print(courses)
student = pd.read_csv('pandas&matplotlib/students.csv')
print(student)
regmonth1 = pd.read_csv('pandas&matplotlib/reg-month1.csv')
# print(regmonth1)
regmonth2 = pd.read_csv('pandas&matplotlib/reg-month2.csv')
# print(regmonth2)

# Concat
regs=pd.concat([regmonth1,regmonth2],ignore_index=True)
print(regs)

# merge and join
#1. inner join
print(student.merge(regs,how='inner',on='student_id'))
#2. left join all table record appear
print(courses.merge(regs,how='left',on='course_id'))
# 3. right join 
temp_df = pd.DataFrame({
    'student_id':[26,27,28],
    'name':['Nitish','Ankit','Rahul'],
    'partner':[28,26,17]
})

student = pd.concat([student,temp_df],ignore_index=True)
print(student)
print(student.merge(regs,how='right',on='student_id'))

# 4. outer join
print(student.merge(regs,how='outer',on='student_id'))