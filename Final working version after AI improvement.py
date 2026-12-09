import csv
import os
from datetime import datetime

# Store assignments
assignments = []

FILE_NAME = "assignments.csv"

def load_assignments():
    """Load previously assignments from csv file"""
    global assignments
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline='') as file:
            reader = csv.DictReader(file)
            assignments = list(reader)

# Save assignments to CSV file
def save_assignments():
    """Save assignments to csv file"""
    with open(FILE_NAME, "w", newline='') as file:
        fieldnames = ["name", "course", "due_date", "priority", "status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(assignments)

# Add a new assignment
def add_assignment():
    """Allow users to enter and save a new assignment."""
    print("\n --- Add Assignment ---")
    name = input("Assignment name: ")
    course = input("Course name: ")

    try:
        due_date = input("Due date (YYYY-MM-DD): ")
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        print("Invaid date. Please use YYYY-MM-DD.")
        return

    priority = input("Priority (Low, Medium, High): ").capitalize()

    if priority not in ["Low", "Medium", "High"]:
        print("Invalid priority. Setting to Medium.")
        priority = "Medium"

    assignment = {
        "name": name,
        "course": course,
        "due_date": due_date,
        "priority": priority,
        "status": "Incomplete"
    }

    assignments.append(assignment)
    save_assignments()
    print("Assignment successfully added!")

# View all assignments
def view_assignments():
    """Display all assignments"""
    print("\n --- View Assignments ---")

    if not assignments:
        print("No assignments found.")
        return
    for number, assignment in enumerate(assignments, 1):
        print(f"\nAssignment #{number}")
        print("Name:", assignment["name"])
        print("Course:", assignment["course"])
        print("Due date:", assignment["due_date"])
        print("Priority:", assignment["priority"])
        print("Status:", assignment["status"])

# Mark an assignment as complete
def mark_complete():
    """Change the status of assignments to Complete"""
    view_assignments()

    try:
        number = int(input("\nEnter assignment number to complete: "))

        if 1 <= number <= len(assignments):
            assignments[number - 1]["status"] = "Complete"
            save_assignments()
            print("Assignment marked as complete!")
        else:
            print("Invalid assignment number.")

    except ValueError:
        print("Please enter a valid number.")

# View upcoming deadlines
def upcoming_deadlines():
    """Display upcoming deadlines ordered by their due dates"""
    print("\n--- Upcoming Deadlines ---")

    today = datetime.today().date()

    upcoming = [
        a for a in assignments
        if datetime.strptime(a["due_date"], "%Y-%m-%d").date() >= today
        and a["status"] == "Incomplete"
    ]

    upcoming.sort(key=lambda a: a["due_date"])

    if not upcoming:
        print("No upcoming assignments!")
        return
    for assignment in upcoming:
        print(
            assignment["name"],
            "| Course:", assignment["course"],
            "| Due date:", assignment["due_date"],
            "| Priority:", assignment["priority"]
        )

# Delete an assignment
def delete_assignment():
    """Remove a assignment from the assignments list"""
    view_assignments()

    try:
        number = int(input("\nEnter assignment number to delete: "))
        if 1 <= number <= len(assignments):
            removed = assignments.pop(number - 1)
            save_assignments()
            print(removed["name"], "was deleted.")
        else:
            print("Invalid assignment number.")

    except ValueError:
        print("Please enter a valid number.")

# Search assignments
def search_assignments():
    """Search for assignments using an assignment name or course."""
    search = input("\nEnter assignment name or course: ").lower()

    found = False

    for assignment in assignments:
        if (search in assignment["name"].lower()
                or search in assignment["course"].lower()):

            print("\nName:", assignment["name"])
            print("Course:", assignment["course"])
            print("Due date:", assignment["due_date"])
            print("Priority:", assignment["priority"])
            print("Status:", assignment["status"])

            found = True

    if not found:
        print("No matching assignments found.")

# Change assignment priority
def set_priority():
    """Allow users to chnage the priority of an assignment."""
    view_assignments()
    try:
        number = int(input("\nEnter assignment number to set priority: "))
        if 1 <= number <= len(assignments):
            priority = input("New priority (Low, Medium, High): ").capitalize()

            if priority in ["Low", "Medium", "High"]:
                assignments[number - 1]["priority"] = priority
                save_assignments()
                print("Priority successfully updated!")
            else:
                print("Invalid priority.")
        else:
            print("Invalid assignment number.")
    except ValueError:
        print("Please enter a valid number.")

# Main application menu
def main():
    """Run the main menu and manage user selections."""
    load_assignments()
    while True:
        print("\n================================")
        print("         STUDENT SUCCESS PLANNER")
        print("==============================")
        print("1. Add Assignment")
        print("2. View Assignments")
        print("3. Mark Assignment as Complete")
        print("4. View Upcoming Deadlines")
        print("5. Delete Assignment")
        print("6. Search Assignments")
        print("7. Set Assignment Priority")
        print("8. Save Assignments")
        print("9. Exit")
        print("=============================")

        choice = input("Please select an option (1-9): ")
        if choice == "1":
            add_assignment()
        elif choice == "2":
            view_assignments()
        elif choice == "3":
            mark_complete()
        elif choice == "4":
            upcoming_deadlines()
        elif choice == "5":
            delete_assignment()
        elif choice == "6":
            search_assignments()
        elif choice == "7":
            set_priority()
        elif choice == "8":
            save_assignments()
            print("Assignments successfully saved!")
        elif choice == "9":
            save_assignments()
            print("Thank you for using Student Success Planner!")
            break

        else:
            print("Invalid choice. Please select 1-9.")

# Run the application
if __name__ == "__main__":
    main()
