import sys
import os
import datetime
from file_manager import(
    backup_file_or_folder,
    delete_file_and_list_contents,
    initialize_project_folder,
    create_directory,
    create_and_write_student_records,
    read_and_display_file_info,
    backup_and_archive_records
)
from logging_utility import log_event, set_log_file_path, get_log_file_path

STUDENT_FILES_PATH = ""

def view_log():
    log_file_path = get_log_file_path()
    if not os.path.exists(log_file_path):
        print("Log file does not exist.")
        return
    
    print("\n-- Activity Log --")
    try:
        with open(log_file_path, 'r') as f:
            print(f.read())
    except Exception as e:
        print(f"Error reading log file: {e}")

def main_menu():
    global STUDENT_FILES_PATH

    STUDENT_FILES_PATH = initialize_project_folder("StudentFiles")

    set_log_file_path(STUDENT_FILES_PATH)
    log_event("Utility started and project folder verified", "INFO")

    while True:
        print("\n-- File Management & Data Processing --")
        print("1. Create and verify 'StudentFiles' folder")
        print("2. Create and write student Records")
        print("3. Read and display file information")
        print("4. Backup and archive records")
        print("5. Backup a file or folder")
        print("6. Delete a file and list contents")
        print("7. Run JSON/CSV Student Report")
        print("8. Analyze Data file")
        print("9. View log file")
        print("10. Exit")

        choice = input("Enter your choice (1-10): ")

        if choice == '2':
            if create_and_write_student_records(STUDENT_FILES_PATH):
                log_event(f"records_{datetime.datetime.now().strftime('%Y-%m-%d')}.txt created successfully.", "INFO")
            else:
                log_event("Failed to create and write student records file.", "ERROR")

        elif choice == '3':
            if read_and_display_file_info(STUDENT_FILES_PATH):
                log_event(f"Displayed info for records sile.", "INFO")
            else:
                log_event("Failed to read and display file information.", "ERROR")

        elif choice == '4':
            if backup_and_archive_records(STUDENT_FILES_PATH):
                log_event(f"records_{datetime.datetime.now().strftime('%Y-%m-%d')}.txt created and archived.", "INFO")
            else:
                log_event("Failed to backup and archive records file.", "ERROR")

        elif choice == '6':
            if delete_file_and_list_contents(STUDENT_FILES_PATH):
                log_event("File deleted and contents listed successfully.", "INFO")


        elif choice == '9':
            view_log()

        elif choice == '10':
            log_event("Utillity shutting down.")
            print("Exiting the utility. Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main_menu()