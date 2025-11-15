import os
import shutil
import datetime
import sys
from logging_utility import log_event

# function that creates a directory
def create_directory(path):

    try:
        os.makedirs(path, exist_ok=True)
        print(f"Directory created or already exists: {path}")
        return True
    except OSError as e:
        print(f"Error creating directory {path}: {e}")
        return False

# Task 1: Initialization function
def initialize_project_folder(folder_name="StudentFiles"):

    folder_path = os.path.join(os.getcwd(), folder_name)
    print(f"Checking folder: {folder_path}")

    if os.path.isdir(folder_path):
        print(f"Folder '{folder_name}' already exists.")
    else:
        if not create_directory(folder_path):
            print(f"ERROR: Failed to create required directory '{folder_name}'")
            sys.exit(1)

        else:
            print(f"Successfully created folder: '{folder_name}'")

    absolute_path = os.path.abspath(folder_path)
    print(f"Absolute path: {absolute_path}")

    return absolute_path


# function that creates a backup into a time-stamped directory
def backup_file_or_folder(source_path, destination_base):
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = os.path.join(destination_base, f"backup_{timestamp}")
        create_directory(backup_dir)

        dest_path = os.path.join(backup_dir, os.path.basename(source_path))

        if os.path.isfile(source_path):
            shutil.copy2(source_path, dest_path)
        
        elif os.path.isdir(source_path):
            shutil.copytree(source_path, dest_path, dirs_exist_ok=True)

        print(f"Successfully backed up '{source_path}' to '{dest_path}'")
        return True
    
    except Exception as e:
        print(f"Error during backup of {source_path}: {e}")
        return False

# TASK 2: File creation function & writing function
def create_and_write_student_records(base_folder_path, num_records=5):

    try:
        current_date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        file_name = f"records_{current_date_str}.txt"

        full_file_path = os.path.join(base_folder_path, file_name)

        student_names = []
        print(f"\n-- Entering {num_records} Student Names --")

        for i in range(1, num_records + 1):
            name = input(f"Enter student name {i}: ")
            student_names.append(name)

            with open(full_file_path, 'w') as f:
                for name in student_names:
                    f.write(name + "\n")

            creation_time = datetime.datetime.now().strftime("%H:%M:%S")

            success_message = (
                f"\nSuccessfully created and saved records"
                f"\nFile Name: {file_name}"
                f"\nFile Path: {full_file_path}"
                f"\nCreation Time: {creation_time}"
            )

            print(success_message)
            return True 
        
    except Exception as e:
        print(f"Error creating/writing student records: {e}")
        return False

# TASK 3: Reading file information
def read_and_display_file_info(base_folder_path):
    try:
        current_date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        file_name = f"records_{current_date_str}.txt"
        full_file_path = os.path.join(base_folder_path, file_name)

        if not os.path.exists(full_file_path):
            print(f"File '{file_name}' does not exist in '{base_folder_path}'.")
            return False
        
        print(f"\n-- Reading Student Records from {file_name} --")

        with open(full_file_path, 'r') as f:
            contents = f.read()
            print(contents.strip() if contents.strip() else "(file is empty)")

        file_size_bytes = os.path.getsize(full_file_path)
        print(f"File Size: {file_size_bytes} bytes")

        mod_timestamp = os.path.getmtime(full_file_path)

        last_modified_dt = datetime.datetime.fromtimestamp(mod_timestamp)

        print(f"Last Modified: {last_modified_dt.strftime('%Y-%m-%d %H:%M:%S')}")
        return True
    
    except Exception as e:
        print(f"Error reading file information: {e}")
        return False
    

# TASK 4: Backup and Archiving
def backup_and_archive_records(base_folder_path):
    try:
        current_date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        original_file_name = f"records_{current_date_str}.txt"
        original_file_path = os.path.join(base_folder_path, original_file_name)

        backup_file_name = f"backup_{original_file_name}"
        backup_file_path = os.path.join(base_folder_path, backup_file_name)

        if not os.path.exists(original_file_path):
            print(f"\n ERROR: Original file '{original_file_name}' does not exist.")
            print("Backup operation aborted... Run Task 2 to create the file.")
            return False
        
        print(f"\n-- Backing up {original_file_name}")

        shutil.compy(original_file_path, backup_file_path)
        print(f"Backup created: {backup_file_name}")

        archive_folder_name = "Archives"
        archive_path = os.path.join(base_folder_path, archive_folder_name)

        if not create_directory(archive_path):
            raise IOError(f"Failed to create archive directory: {archive_path}")
        
        print(f"Archive folder ready at: {archive_path}")

        final_archive_path = os.path.join(archive_path, backup_file_name)
        shutil.move(backup_file_path, final_archive_path)
        print(f"Backup file moved to archive")

        archive_contents = os.listdir(archive_path)
        print(f"\n-- Current contents of '{archive_folder_name}' folder --")

        if archive_contents:
            for item in archive_contents:
                print(f"   - {item}")
        else:
            print("(Archive folder is empty)")
        
        return True
    
    except Exception as e:
        print(f"Error during backup and archiving: {e}")
        return False
    
def delete_file_and_list_contents(base_folder_path):
    print("\n-- Deleting records file and listing folder contents --")
    user_choice = input("Do you want to delete a file from StudentFiles? (yes/no): ").strip().lower()

    if user_choice != 'yes':
        print("File deletion skipped by user.")
        return True
    
    file_to_delete = input("enter the exact file name to delete (e.g., records_2019-9-18.txt): ").strip()
    full_path_to_delete = os.path.join(base_folder_path, file_to_delete)

    try:
        if not os.path.isfileI(full_path_to_delete):
            print(f"\n ERROR: File '{file_to_delete}' does not exist in '{base_folder_path}'.")
            log_event(f"attempted to delete non-existent file: {file_to_delete}", "ERROR")
            return False
        
        os.remove(full_path_to_delete)
        print(f"File '{file_to_delete}' has been deleted.")
        log_event(f"File '{file_to_delete}' has been deleted.", "INFO")

    except Exception as e:
        print(f"Error deleting file '{file_to_delete}': {e}")
        log_event(f"Error deleting file '{file_to_delete}': {e}", "ERROR")
        return False
    
    print(f"\n-- Current contents of 'StudentFiles' folder --")
    remaining_files = os.listdir(base_folder_path)

    if remaining_files:
        for item in remaining_files:
            print(f"   - {item}")
    else:
        print("(StudentFiles folder is empty)")

    return True