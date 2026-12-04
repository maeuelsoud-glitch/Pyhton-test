# ================================================ Q_[1] ===========================================
lst = [10, 20, 30, 40, 50, 60, 70]
count = 0
for i in lst :
    if i > 50 : 
        count += 1
    else:
        continue       
print(f"THE COUNT OF NUMBERS GREATER THAN 50 ARE : {count}")
# ============================================== Q_[2] ==========================================
scores = [45, 82, 94, 55, 67, 34, 99, 12]
sorted_scores = sorted(scores )
smallest_two = sorted_scores[:2]
largest_two = sorted_scores[-2:]
print(f" LARGEEST NUMBERS: {largest_two}")
print(f" smallest numbers : {smallest_two}")
# ============================================== Q_[3] ==========================================
user_input = input("ENTER A LIST OF NUMBERS THAT AND MAKE SURE THE SEPARATOR IS ','")
lst = [int(x) for x in user_input.split(sep=",")]
print(f" TOTAL NUMBERS IN LIST : {len(lst)}")
print(f" LAST ELEMENT IS  : {lst[-1]}")
print(f" THE INVERS OF LIST  : {lst[::-1]}")
if 5 in lst:
    print("Yes")
else:
    print("No")
print(f" THE COUNT OF HOW MUCH NO.5 IN LIST : {lst.count(5)}")
if len(lst) >= 2:
    remaining = lst[1:-1]
    remaining.sort()
    print(f" REMAINING NUMBERS AFTER REMOVER LAST AND FIRST NUMBERS   : {remaining}")
else:
    print("THERE IS NO ELEMENT ENOUGH IN THE LIST TO REMOVE IT ")
less_than_five = sum(1 for x in lst if x < 5)
print(f" LEN OF NUMBERS LESS THAN 5 : {less_than_five}")
# ============================================== Q_[4] ==========================================

import random
random_list = [random.randint(1, 100) for _ in range(20)]
print(f" RANDOM LIST : {random_list}")
avg = sum(random_list) / len(random_list)
print(f"AVERAGE : {avg:.2f}")
print(f"MAX VALUE : {max(random_list)} - MIN VALUE : {min(random_list)}")
# 4. طباعة ثاني أكبر وثاني أصغر قيمة (بعد إزالة التكرار)
unique_sorted = sorted(list(set(random_list)))
if len(unique_sorted) >= 2:
    print(f" SECOND MAX VALUE: {unique_sorted[1]}")
    print(f" SECOND MIN VALUE : {unique_sorted[-2]}")
else:
    print("THERS IS NO UNIQ VALUE TO GET SECOND MAX/MIN VALUE")

even_count = sum(1 for x in random_list if x % 2 == 0)
print(f"EVEN NUMBERS IN THE LIST: {even_count}")

# ============================================== Q_[5] ==========================================

user_input = input(" ENTER NUMBERS BETWEEN 1 AND 12 : ")
lst = [int(x) for x in user_input.split(sep=",")]
modified_list = [10 if x > 10 else x for x in lst]
print(f"THE LIST AFTER EDITING: {modified_list}")

# ============================================== Q_[6] ==========================================

PASS_MARK = 60
courses = []
print("ENTER 'done' AFTER FOR FINISHING")
while True:
    name = input("ENTER THE NAME OF SUBJECT OR ENTER DONE IF YOU FINISHED").strip()
    if name.lower() == 'done':
        break
        
    weight = float(input(f"ENTER THE NUMBERES OF HOURS ({name}): "))
    in_class = float(input("ENTER MARK OF ASSIGNMENT: "))
    mid_grade = float(input("ENTER MARK OF MID EXAM: "))
    final_grade = float(input("ENTER MARK OF FINAL EXAM: "))
    
    total_grade = in_class + mid_grade + final_grade
    
    courses.append({
        'name': name,
        'weight': weight,
        'total_grade': total_grade
    })

total_weighted_grades = 0
total_weights = 0
passed_courses = []
failed_courses = []

for c in courses:
    total_weighted_grades += c['total_grade'] * c['weight']
    total_weights += c['weight']
    
    if c['total_grade'] >= PASS_MARK:
        passed_courses.append(c['name'])
    else:
        failed_courses.append(c)

print("\n" + "="*40)
if total_weights > 0:

    gpa = total_weighted_grades / total_weights
    print(f"THE SUM OF MARKS FOR ALL SUBJECTS: {sum(c['total_grade'] for c in courses):.2f}")
    print(f"THE GPA FOR STUDENT: {gpa:.2f}")
else:
    gpa = 0
    print("SORRY THERES NO DATA FOR STUDENT ")

print(f"THE SUBJECTES THAT : {', '.join(passed_courses) if passed_courses else 'لا يوجد'}")
print(f"Failed subjects : {', '.join([c['name'] for c in failed_courses]) if failed_courses else 'لا يوجد'}")

if failed_courses:
    print("\n--- Grades to success ---")
    for c in failed_courses:
        needed = PASS_MARK - c['total_grade']
        print(f"subject '{c['name']}' total now {c['total_grade']:.2f}.  need  {needed:.2f} extra gardes   .")

if failed_courses:
    print("\n--- count the failed subjects---")
    hypothetical_weighted_grades = total_weighted_grades
    
    for c in failed_courses:
        expected = float(input(f"put he mark'{c['name']}': "))
        hypothetical_weighted_grades -= c['total_grade'] * c['weight']
        hypothetical_weighted_grades += expected * c['weight']
        
    new_gpa = hypothetical_weighted_grades / total_weights
    print(f"Grades: {new_gpa:.2f}")