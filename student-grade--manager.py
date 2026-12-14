import csv
import json
import statistics
from pathlib import Path
DATA_FILE=Path("students.json")
CSV_FILE=Path("grades.csv")
PASS_MARK=10.0
class Student:
    def __init__(self,name,grades=None):
        self.name=name
        self.grades=grades if grades is not None else []
    def average(self):
        if not self.grades:return None
        return statistics.mean(self.grades)
    def status(self):
        avg=self.average()
        if avg is None:return "No grades"
        return "Passed" if avg>=PASS_MARK else "Failed"
def load_students(path):
    if not path.exists():return {}
    with path.open(encoding="utf-8") as f:data=json.load(f)
    return {name:Student(name,grades) for name,grades in data.items()}
def save_students(students,path):
    data={name:s.grades for name,s in students.items()}
    with path.open("w",encoding="utf-8") as f:json.dump(data,f,indent=4)
def add_student(students):
    name=input("Student name: ").strip().title()
    if not name:print("Name cannot be empty.")
    elif name in students:print("That student already exists.")
    else:
        students[name]=Student(name)
        print(f"Student '{name}' added.")
def add_grade(students):
    name=input("Student name: ").strip().title()
    if name not in students:
        print("Student not found.");return
    try:grade=float(input("Grade (0-20): ").replace(",","."))
    except ValueError:
        print("Invalid number.");return
    if not 0<=grade<=20:
        print("Grade must be between 0 and 20.");return
    student=students[name]
    student.grades.append(grade)
    print(f"Grade added. New average: {student.average():.2f}")
def show_students(students):
    if not students:
        print("No students registered.");return
    print(f"\n{'Name':<20}{'Grades':>8}{'Average':>10}{'Status':>12}")
    print("-"*50)
    for name in sorted(students):
        s=students[name]
        avg=f"{s.average():.2f}" if s.average() is not None else "-"
        print(f"{name:<20}{len(s.grades):>8}{avg:>10}{s.status():>12}")
def show_ranking(students):
    graded=[s for s in students.values() if s.grades]
    if not graded:
        print("No grades registered yet.");return
    graded.sort(key=lambda s:s.average(),reverse=True)
    print("\nRanking:")
    for position,s in enumerate(graded,start=1):
        print(f"{position:>2}. {s.name:<20} {s.average():.2f}")
def show_stats(students):
    averages=[s.average() for s in students.values() if s.grades]
    if not averages:
        print("No grades registered yet.");return
    passed=sum(1 for avg in averages if avg>=PASS_MARK)
    print(f"Class average:   {statistics.mean(averages):.2f}")
    print(f"Median:          {statistics.median(averages):.2f}")
    print(f"Std deviation:   {statistics.pstdev(averages):.2f}")
    print(f"Pass rate:       {100*passed/len(averages):.1f}%")
def export_csv(students,path):
    with path.open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f,delimiter=";")
        writer.writerow(["Name","Grades","Average","Status"])
        for name in sorted(students):
            s=students[name]
            avg=f"{s.average():.2f}" if s.average() is not None else "-"
            writer.writerow([name,len(s.grades),avg,s.status()])
    print(f"Exported to {path}.")
def print_menu():
    print("\n=== GRADE MANAGER ===")
    print("1 - Add student")
    print("2 - Add grade")
    print("3 - Show students")
    print("4 - Ranking")
    print("5 - Class statistics")
    print("6 - Export to CSV")
    print("0 - Save and exit")
def main():
    students=load_students(DATA_FILE)
    print(f"Loaded {len(students)} student(s).")
    actions={
        "1":add_student,
        "2":add_grade,
        "3":show_students,
        "4":show_ranking,
        "5":show_stats,
        "6":lambda students:export_csv(students,CSV_FILE),
    }
    while True:
        print_menu()
        choice=input("Choice: ").strip()
        if choice=="0":
            save_students(students,DATA_FILE)
            print("Data saved. Goodbye!")
            break
        elif choice in actions:
            actions[choice](students)
        else:
            print("Invalid option.")
if __name__=="__main__":
    main()