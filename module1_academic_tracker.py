# SDS 105 — Algorithms & Programming I
# Module 1: Academic Tracker - GPA & Scholarship
# Author:  Zhaiyk Mussakhan
# Instructor: Dossymova Zhibek

# Purpose:
# --------
# This program allows a student to record their subjects, grades, and credit hours,
# calculate the weighted GPA on a 4.0 scale, and determine their scholarship status.
# It reinforces Python fundamentals: variables, lists, loops, conditions, and functions.

def percent_to_letter(percent):
    if percent >= 95:
        return "A"
    elif percent >= 90:
        return "A-"
    elif percent >= 85:
        return "B+"
    elif percent >= 80:
        return "B"
    elif percent >= 75:
        return "B-"
    elif percent >= 70:
        return "C+"
    elif percent >= 65:
        return "C"
    elif percent >= 60:
        return "C-"
    elif percent >= 55:
        return "D+"
    elif percent >= 50:
        return "D"
    elif percent >= 25:
        return "FX"
    else:
        return "F"


def percent_to_points(percent):
    if percent >= 95:
        return 4.00
    elif percent >= 90:
        return 3.67
    elif percent >= 85:
        return 3.33
    elif percent >= 80:
        return 3.00
    elif percent >= 75:
        return 2.67
    elif percent >= 70:
        return 2.33
    elif percent >= 65:
        return 2.00
    elif percent >= 60:
        return 1.67
    elif percent >= 55:
        return 1.33
    elif percent >= 50:
        return 1.00
    else:
        return 0.00


def calculate_gpa(subjects):
    if not subjects:
        return 0.0, 0
    total_grade_points = 0.0
    total_credits = 0
    for subject in subjects:
        credits = subject['credits']
        grade_points = percent_to_points(subject['percent'])
        total_grade_points += grade_points * credits
        total_credits += credits
    return round(total_grade_points / total_credits, 2) if total_credits else 0.0, total_credits


def get_scholarship_status(gpa):
    if gpa >= 3.8:
        return "Dean's List + Merit Scholarship"
    elif gpa >= 3.5:
        return "Merit Scholarship"
    elif gpa >= 2.0:
        return "No Scholarship"
    else:
        return "Scholarship Lost"


def add_subject(subjects, name, credits, percent):
    for i, subject in enumerate(subjects):
        if subject['name'].lower() == name.lower():
            subjects[i] = {
                'name': name, 'credits': credits, 'percent': percent,
                'letter': percent_to_letter(percent), 'points': percent_to_points(percent)
            }
            return subjects, f"Updated: {name}"

    new_subject = {
        'name': name, 'credits': credits, 'percent': percent,
        'letter': percent_to_letter(percent), 'points': percent_to_points(percent)
    }
    subjects.append(new_subject)
    return subjects, f"Added: {name}"


def update_subject(subjects, name, new_credits=None, new_percent=None):
    for i, subject in enumerate(subjects):
        if subject['name'].lower() == name.lower():
            credits = new_credits if new_credits is not None else subject['credits']
            percent = new_percent if new_percent is not None else subject['percent']
            subjects[i] = {
                'name': subject['name'], 'credits': credits, 'percent': percent,
                'letter': percent_to_letter(percent), 'points': percent_to_points(percent)
            }
            return subjects, "Successfully updated"
    return subjects, "Subject not found"


def delete_subject(subjects, name):
    for i, subject in enumerate(subjects):
        if subject['name'].lower() == name.lower():
            subjects.pop(i)
            return subjects, "Successfully deleted"
    return subjects, "Subject not found"


def get_valid_credits():
    while True:
        try:
            credits = int(input("Credits: "))
            if credits > 0:
                return credits
            print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a positive integer.")


def get_valid_percent():
    while True:
        try:
            percent = int(input("Percent: "))
            if 0 <= percent <= 100:
                return percent
            print("Please enter a number between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 100.")


def add_gpa_trend(gpa_trend, semester, gpa):
    if not semester.strip():
        return gpa_trend, "Empty label not allowed."
    for i, (sem, _) in enumerate(gpa_trend):
        if sem.lower() == semester.lower():
            gpa_trend[i] = (semester, gpa)
            return gpa_trend, "Trend updated."
    gpa_trend.append((semester, gpa))
    return gpa_trend, "Trend added."


def view_gpa_trend(gpa_trend):
    if not gpa_trend:
        print("No trend data available.")
        return
    print("\n--- GPA Trend ---")
    for semester, gpa in gpa_trend:
        status = get_scholarship_status(gpa)
        print(f"{semester}: {gpa} ({status})")


def print_report(subjects):
    if not subjects:
        print("No subjects data available.")
        return
    gpa, total_credits = calculate_gpa(subjects)
    status = get_scholarship_status(gpa)
    print("\n+------------------------------+---------+---------+--------+--------+")
    print("| Subject                      | Credits | Percent | Letter | Points |")
    print("+------------------------------+---------+---------+--------+--------+")
    for subject in subjects:
        name = subject['name']
        credits = subject['credits']
        percent = subject['percent']
        letter = subject['letter']
        points = subject['points']
        print(f"| {name:28} | {credits:7} | {percent:7} | {letter:6} | {points:6.2f} |")
    print("+------------------------------+---------+---------+--------+--------+")
    print(f"| Total Credits                | {total_credits:7} |         |        |        |")
    print(f"| Weighted GPA                 |         |         |        | {gpa:6.2f} |")
    print(f"| Scholarship Status           |         |         |        | {status:6} |")
    print("+------------------------------+---------+---------+--------+--------+")


def academic_tracker():
    subjects = []
    gpa_trend = []

    while True:
        print("\n--- Smart Student Assistant ---")
        print("1) Add subject")
        print("2) Update subject")
        print("3) Delete subject")
        print("4) View report")
        print("5) GPA trend (add current)")
        print("6) View GPA trend")
        print("7) Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            name = input("Subject: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            credits = get_valid_credits()
            percent = get_valid_percent()
            subjects, msg = add_subject(subjects, name, credits, percent)
            print(msg)

        elif choice == "2":
            if not subjects:
                print("No subjects added yet.")
                continue
            name = input("Subject to update: ").strip()
            subject_to_update = next((s for s in subjects if s['name'].lower() == name.lower()), None)

            if not subject_to_update:
                print("Subject not found.")
                continue

            print(f"Current: credits={subject_to_update['credits']}, percent={subject_to_update['percent']}")

            credits_input = input("New credits (press Enter to skip): ").strip()
            percent_input = input("New percent (press Enter to skip): ").strip()

            new_credits = None
            if credits_input:
                try:
                    new_credits = int(credits_input)
                except ValueError:
                    print("Invalid credits, keeping old value.")

            new_percent = None
            if percent_input:
                try:
                    new_percent = int(percent_input)
                except ValueError:
                    print("Invalid percent, keeping old value.")

            subjects, msg = update_subject(subjects, name, new_credits, new_percent)
            print(msg)


        elif choice == "3":
            if not subjects:
                print("No subjects added yet.")
                continue
            name = input("Subject to delete: ").strip()
            subjects, msg = delete_subject(subjects, name)
            print(msg)

        elif choice == "4":
            print_report(subjects)

        elif choice == "5":
            if not subjects:
                print("No subjects added yet.")
                continue
            gpa, _ = calculate_gpa(subjects)
            semester = input("Semester (e.g., Fall 2024): ").strip()
            gpa_trend, msg = add_gpa_trend(gpa_trend, semester, gpa)
            print(msg)

        elif choice == "6":
            view_gpa_trend(gpa_trend)

        elif choice == "7":
            print("Exiting tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")




def main():
    academic_tracker()


if __name__ == "__main__":
    main()
