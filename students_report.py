import json
import csv
import os
import sys

# Define input/output paths relative to the project structure
STUDENT_FILES_DIR = "StudentFiles"
INPUT_FILE_NAME = "students.json"
OUTPUT_FILE_NAME = "report.csv"

def generate_student_report():
    """
    Reads student data from a JSON file, computes averages, sorts the data,
    and writes the results to a CSV file.
    """
    
    input_path = os.path.join(STUDENT_FILES_DIR, INPUT_FILE_NAME)
    output_path = os.path.join(STUDENT_FILES_DIR, OUTPUT_FILE_NAME)
    
    processed_students = []

    # d) Implement error handling for a missing students.json file
    try:
        # a) Read a JSON file
        print(f"Reading data from: {input_path}")
        with open(input_path, 'r') as f:
            students_data = json.load(f)
            
    except FileNotFoundError:
        print(f"\n❌ ERROR: Input file '{INPUT_FILE_NAME}' not found inside the '{STUDENT_FILES_DIR}' folder.")
        print("Please ensure you have placed the JSON file there before running the report.")
        # Terminate gracefully since the core data dependency is missing
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"\n❌ ERROR: File '{INPUT_FILE_NAME}' is corrupted or improperly formatted JSON.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: An unexpected error occurred while reading the JSON file. {e}")
        sys.exit(1)

    # b) Compute each student’s average score, rounded to two decimal places
    for student in students_data:
        scores = student.get("scores", [])
        
        if scores:
            average = sum(scores) / len(scores)
            # Round to two decimal places
            student["average"] = round(average, 2)
        else:
            student["average"] = 0.00
            print(f"Warning: Student {student['id']} ({student['name']}) has no scores and was assigned 0.00 average.")
        
        # Keep only the fields needed for the report
        processed_students.append({
            "id": student["id"],
            "name": student["name"],
            "average": student["average"]
        })

    # c) Sort the data by average (descending order)
    # The 'reverse=True' parameter ensures descending order (highest score first)
    processed_students.sort(key=lambda x: x['average'], reverse=True)
    print("Data processed and sorted by average score (descending).")


    # c) Write the results into a CSV file named report.csv
    try:
        # 'w' mode for writing; newline='' prevents extra blank rows on Windows
        with open(output_path, 'w', newline='') as csvfile:
            # Define the column headers
            fieldnames = ['id', 'name', 'average']
            
            # Create a DictWriter, which maps dictionary keys to the fieldnames
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            # Write the header row
            writer.writeheader()
            
            # Write the student rows
            writer.writerows(processed_students)
        
        print(f"\n✅ **SUCCESS!** Report generated.")
        print(f"Results written to: {output_path}")

    except Exception as e:
        print(f"\n❌ ERROR: Failed to write CSV file at {output_path}. Details: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the StudentFiles directory exists before attempting read/write
    if not os.path.isdir(STUDENT_FILES_DIR):
        print(f"Directory '{STUDENT_FILES_DIR}' not found. Please run the main utility first (Option 1).")
        sys.exit(1)
        
    generate_student_report()