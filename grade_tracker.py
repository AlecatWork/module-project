# grade tracker program


import csv



def load_students(filepath):
    """
        Read student data from a CSV file.

        Each row becomes a dictionary. The CSV has columns:
        student_name, math, science, english, history

        Some cells may be empty strings (missing grades) — that's expected.

        Args:
            filepath: Path to the CSV file.

        Returns:
            A list of dicts, one per student.
            Example: [{"student_name": "Alice", "math": "92", ...}, ...]

        Raises:
            FileNotFoundError: if the CSV file doesn't exist.
        """

    students =[]
    try:
         # Open the file safely in read-only mode
        with open(filepath, "r") as file:
            # DictReader uses the first row of the CSV as keys for our dictionaries
            reader = csv.DictReader(file)

            for row in reader:
            
                students.append(row)
            return students
        
    except FileNotFoundError:
        # handles error statement if the CSV isn't found where expected
        print("File not found!")
        print("Please check the file path and try again")
        return []




def calculate_average(grades):
    """
    Calculate the average of a list of grade values.

    Grade values may be strings (from the CSV), empty strings, or numbers.
    Ignore any value that can't be converted to a float.

    Args:
        grades: A list of values (e.g., ["92", "88", "", "79"]).

    Returns:
        The average as a float, rounded to 1 decimal place.
        Returns None if there are no valid grades.
    """
    valid_grades = []

    # Filter out empty elements so they don't count against the student as 0
    for grade in grades:
        if grade != "" and grade is not None:
            # Convert text values to integers for math
            valid_grades.append(int(grade))

    
    if not valid_grades:
        return None
    

    # Calculate average of grades
    avg = sum(valid_grades) / len(valid_grades)
    return round(avg, 1)





def get_letter_grade(average):
    """
    Convert a numeric average to a letter grade.

    Scale:
        90+  → "A"
        80-89 → "B"
        70-79 → "C"
        60-69 → "D"
        < 60  → "F"
        None  → "N/A" (no grades available)

    Args:
        average: The numeric average, or None.

    Returns:
        The letter grade as a string.
    """

    if average is None: return "N/A"
    if average >= 90: return "A"
    elif average >= 80: return "B"
    elif average >= 70: return "C"
    elif average >= 60: return "D"
    else: return "F"





def generate_report(students):
    """
    Generate a class summary report.

    Args:
        students: The list of student dicts from load_students().

    Returns:
        A dict with these keys:
            "total_students":   int — how many students
            "class_average":    float — average of all valid averages
            "highest_average":  float — the best average
            "lowest_average":   float — the lowest average
            "grade_distribution": dict — {"A": 3, "B": 5, ...}
            "students":         list of dicts, each with:
                                  name, average, grade
    """
    if not students:
        return {}
    

    all_individual_averages =[]
    student_details = []
    grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}


    for student in students:
        
        grades = [
            student.get("math", ""), 
            student.get("science", ""),
            student.get("english", ""), 
            student.get("history", "")
        ]


        # Call our sub-functions to process this specific student row
        student_avg = calculate_average(grades)
        letter_grade = get_letter_grade(student_avg)

        # Track valid numbers separately to calculate overall metrics later
        if student_avg is not None:
            all_individual_averages.append(student_avg)

        if letter_grade in grade_distribution:
            grade_distribution[letter_grade] += 1

        #  save individual student info into the student_details dictionary
        student_details.append({
            "name": student["student_name"],
            "average": student_avg,
            "grade": letter_grade
                                
        })



    # use floating-point precision rounded to 1 decimal place
    if all_individual_averages:
        class_average = round(sum(all_individual_averages) / len(all_individual_averages), 1)
        highest_average = max(all_individual_averages)
        lowest_average = min(all_individual_averages)
    else:
        class_average, highest_average, lowest_average = 0.0, 0.0, 0.0
    
    return { 
        "total_students": len(students),
        "class_average" :class_average ,
        "highest_average" : highest_average,
        "lowest_average": lowest_average,
        "grade_distribution": grade_distribution,
        "students": student_details

    }
    
    




def write_report(report, filepath):
    if not report:
        print ("No report data provided.")
        return
    
    #Open target file path in write mode ("w")
    with open(filepath, "w") as file:
        
        file.write(f"\n --- Summary ---")
        print(f"Total students: {report['total_students']}", file =file)
        print(f"Class average: {report['class_average']}", file =file)
        print(f"Highest average: {report['highest_average']}", file = file)
        print(f"Lowest average: {report['lowest_average']}", file = file)
        print("", file =file )

        print(f"Grade Distribution:", file =file)
        for grade, count in report['grade_distribution'].items():
            print(f" {grade}: {count}", file = file)
        print("", file =file )

        print(f"\n Top 5 students:", file=file)
        sorted_students = sorted(
            [s for s in report["students"] if s["average"] is not None],
            key=lambda s: s["average"],
            reverse=True
        )
        for student in sorted_students[:5]:
            avg_str = f"{student['average']:.1f}" if student['average'] is not None else "N/A"
            print(f" {student['name']:<15} {avg_str:<6} ({student['grade']})", file=file)
                    
        





def main():
    print("Loading student data...")
    students = load_students("data/students.csv")
    print(f"Loaded {len(students)} students.")

    print("Generating report...")
    report = generate_report(students)

    print("\n--- Summary ---")
    print(f"Total students:   {report['total_students']}")
    print(f"Class average:    {report['class_average']}")
    print(f"Highest average:  {report['highest_average']}")
    print(f"Lowest average:   {report['lowest_average']}")

    print("\nGrade Distribution:")
    for grade, count in sorted(report["grade_distribution"].items()):
        print(f"  {grade}: {count}")

    print("\nTop 5 students:")
    sorted_students = sorted(
        [s for s in report["students"] if s["average"] is not None],
        key=lambda s: s["average"],
        reverse=True
    )
    for s in sorted_students[:5]:
        print(f"  {s['name']:<20} {s['average']:.1f}  ({s['grade']})")

    write_report(report, "grade_report.txt")
    print("\nReport written to grade_report.txt")


if __name__ == "__main__":
    main()