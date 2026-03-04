# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Project Description: A program to process student marks and calculate statistics.

def calculate_grade(average):
    """Determine grade and a personalized comment based on average marks."""
    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!'
    elif average >= 80:
        return 'B', 'Very Good! You\'re doing well.'
    elif average >= 70:
        return 'C', 'Good. Room for improvement.'
    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.'
    else:
        return 'F', 'Failed. Please seek help from teacher.'

def get_valid_number(prompt, min_val=0, max_val=100, is_int=False):
    """Gets a valid number within specified range with error handling."""
    while True:
        try:
            val_str = input(prompt)
            value = int(val_str) if is_int else float(val_str)
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Error: Please enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input! Please enter a valid numerical value.")

def save_to_file(student_names, student_results, stats):
    """Saves the final results to a text file."""
    try:
        with open("results_sample.txt", "w") as f:
            f.write("STUDENT GRADE REPORT\n" + "="*30 + "\n")
            for i in range(len(student_names)):
                f.write(f"{student_names[i]}: Avg {student_results[i]['average']:.1f} | Grade: {student_results[i]['grade']}\n")
            f.write("\nCLASS STATISTICS\n" + "="*30 + "\n")
            f.write(f"Class Average: {stats['class_avg']:.1f}\n")
            f.write(f"Highest: {stats['max_avg']:.1f}\n")
        print("\n[System] Results successfully saved to results_sample.txt")
    except Exception as e:
        print(f"Error saving file: {e}")

def main():
    print("=" * 50)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 50)
    
    num_students = get_valid_number("Enter number of students: ", 1, 100, is_int=True)
    
    student_names = []
    student_results = [] # Stores average, grade, and comment
    
    for i in range(num_students):
        print(f"\n=== STUDENT {i+1} ===")
        name = input("Student name: ").strip()
        while not name:
            print("Name cannot be empty!")
            name = input("Student name: ").strip()
        student_names.append(name)
        
        print("Enter marks (0-100):")
        math = get_valid_number("  Math: ")
        science = get_valid_number("  Science: ")
        english = get_valid_number("  English: ")
        
        avg = (math + science + english) / 3
        grade, comment = calculate_grade(avg)
        
        student_results.append({
            'average': avg,
            'grade': grade,
            'comment': comment
        })

    # Display Results Table
    print("\n" + "=" * 65)
    print(f"{'Name':<20} | {'Avg':>5} | {'Grade':^5} | Comment")
    print("-" * 65)
    for i in range(num_students):
        name = student_names[i]
        res = student_results[i]
        print(f"{name:<20} | {res['average']:>5.1f} | {res['grade']:^5} | {res['comment']}")

    # Calculate Statistics
    averages = [r['average'] for r in student_results]
    stats = {
        'class_avg': sum(averages) / len(averages),
        'max_avg': max(averages),
        'min_avg': min(averages)
    }
    
    print("\n" + "=" * 50)
    print("          CLASS STATISTICS")
    print("=" * 50)
    print(f"Class Average: {stats['class_avg']:.1f}")
    print(f"Highest Average: {stats['max_avg']:.1f}")
    print(f"Lowest Average: {stats['min_avg']:.1f}")

    # Menu System (Step 7 Requirements)
    while True:
        print("\n" + "-"*20)
        print("1. Search Student\n2. Save Results to File\n3. Exit")
        choice = input("Select an option (1-3): ")
        
        if choice == '1':
            query = input("Enter student name to search: ").lower()
            found = False
            for i in range(len(student_names)):
                if query in student_names[i].lower():
                    print(f"Found: {student_names[i]} - Avg: {student_results[i]['average']:.1f} ({student_results[i]['grade']})")
                    found = True
            if not found: print("Student not found.")
            
        elif choice == '2':
            save_to_file(student_names, student_results, stats)
            
        elif choice == '3':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice, please select 1, 2, or 3.")

if __name__ == "__main__":
    main()