import datetime
import os
import sys

LOG_FILE_PATH = None

def set_log_file_path(base_folder_path):
    global LOG_FILE_PATH
    LOG_FILE_PATH = os.path.join(base_folder_path, 'activity_log.txt')

def set_log_file_path(base_folder_path):
    global LOG_FILE_PATH
    LOG_FILE_PATH = os.path.join(base_folder_path, 'activity_log.txt')

def get_log_file_path():
    return LOG_FILE_PATH


def log_event(message, level="INFO"):

    global LOG_FILE_PATH

    if not LOG_FILE_PATH:
        print("FATAL ERROR: Log file path is not set. Event could not be logged", file=sys.stderr)
        return

    timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    log_entry = f"{timestamp} [{level}] {message}\n"

    try:
        with open(LOG_FILE_PATH, 'a') as f:
            f.write(log_entry)

        if level != "ERROR":
            print(log_entry.strip())

    except Exception as e:
        print(f"FATAL ERROR: Could not write to log file. {e}", file=sys.stderr)
    pass