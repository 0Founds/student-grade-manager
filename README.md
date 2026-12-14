# Student Grade Manager

A command-line Python application for registering students, recording grades, and tracking class performance. Data is stored locally in JSON, and the student list can be exported to CSV.

## Features

- Register students without empty or duplicate names.
- Record grades between **0 and 20**.
- Calculate each student's average and status. The minimum passing average is **10**.
- List students and their averages.
- Rank students by average from highest to lowest.
- Show class statistics: average and median of individual averages, population standard deviation, and pass rate.
- Export students to a semicolon-separated CSV file.
- Persist data in `students.json` when the exit option is selected.

## Requirements

- Python 3
- No external dependencies: the program uses only the Python standard library.

## How to Run

Clone the repository and enter the project folder. Then run:

```bash
python3 student-grade--manager.py
```

On Windows, if `python3` is unavailable, use:

```bash
python student-grade--manager.py
```

## Menu

```text
1 - Add student
2 - Add grade
3 - Show students
4 - Ranking
5 - Class statistics
6 - Export to CSV
0 - Save and exit
```

The menu is displayed in English in the program. To add a grade, enter the student's name and a value between 0 and 20. Decimal comma values, such as `15,5`, are also accepted.

## Generated Files

- `students.json`: created or updated when selecting `0 - Save and exit`. Each student is stored with their grade list.
- `grades.csv`: created or replaced when selecting `6 - Export to CSV`. The file includes the name, grade count, average, and status; students without grades are also included in the export.

Files are written in the directory where the program was started. Statistics consider the individual average of each student who has grades.

## Project Structure

```text
student-grade-manager/
├── README.md
└── student-grade--manager.py
```
