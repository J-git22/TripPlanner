# File: automation_report.py
# Description: Scans a directory, counts file types, identifies oldest/newest
#              files, generates a report, and handles errors gracefully.
# Assignment Number: 9
# Name: <YOUR NAME>
# SID:  <YOUR SID>
# Email: <YOUR EMAIL>
# Grader: <YOUR GRADER'S NAME >
# On my honor, <YOUR NAME>, this programming assignment is my own work
# and I have not provided this code to any other student.

import os
import datetime


def count_files(directory):
    """
    Scan the directory and count files by type.
    Returns a tuple: (total, txt, py, csv, other).
    """
    total = 0
    txt_count = 0
    py_count = 0
    csv_count = 0
    other_count = 0

    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            total += 1
            if filename.endswith(".txt"):
                txt_count += 1
            elif filename.endswith(".py"):
                py_count += 1
            elif filename.endswith(".csv"):
                csv_count += 1
            else:
                other_count += 1

    return total, txt_count, py_count, csv_count, other_count


def find_oldest_and_newest(directory):
    """
    Find the oldest and newest files in the directory by modification time.
    Returns a tuple: (oldest_name, newest_name).
    """
    oldest_name = None
    newest_name = None
    oldest_time = None
    newest_time = None

    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            mtime = os.path.getmtime(filepath)
            if oldest_time is None or mtime < oldest_time:
                oldest_time = mtime
                oldest_name = filename
            if newest_time is None or mtime > newest_time:
                newest_time = mtime
                newest_name = filename

    return oldest_name, newest_name


def find_old_files(directory, days=30):
    """
    Bonus: Find files older than the specified number of days.
    Returns a string listing old filenames, or a message if none found.
    """
    now = datetime.datetime.now()
    result = ""

    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            mtime = os.path.getmtime(filepath)
            file_date = datetime.datetime.fromtimestamp(mtime)
            age = (now - file_date).days
            if age > days:
                result += filename + " (" + str(age) + " days old)\n"

    if result == "":
        return "None"
    return result.strip()


def write_report(directory, counts, oldest, newest, old_files):
    """
    Write the automation report to automation_report.txt.
    counts is a tuple: (total, txt, py, csv, other).
    """
    total, txt_count, py_count, csv_count, other_count = counts
    generated = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("automation_report.txt", "w") as report:
        report.write("AUTOMATION REPORT\n")
        report.write("=================\n\n")
        report.write("Directory: " + directory + "\n\n")
        report.write("Total Files: " + str(total) + "\n\n")
        report.write("Text Files: " + str(txt_count) + "\n")
        report.write("Python Files: " + str(py_count) + "\n")
        report.write("CSV Files: " + str(csv_count) + "\n")
        report.write("Other Files: " + str(other_count) + "\n\n")
        report.write("Oldest File: " + str(oldest) + "\n")
        report.write("Newest File: " + str(newest) + "\n\n")
        report.write("Files Older Than 30 Days:\n" + old_files + "\n\n")
        report.write("Generated: " + generated + "\n")


def display_summary(counts, oldest, newest):
    """
    Display the directory analysis summary to the console.
    counts is a tuple: (total, txt, py, csv, other).
    """
    total, txt_count, py_count, csv_count, other_count = counts

    print("\nDirectory Analysis Complete\n")
    print("Total Files: " + str(total))
    print("Text Files: " + str(txt_count))
    print("Python Files: " + str(py_count))
    print("CSV Files: " + str(csv_count))
    print("Other Files: " + str(other_count))
    print("\nOldest File: " + str(oldest))
    print("Newest File: " + str(newest))
    print("\nReport written to automation_report.txt")


def main():
    """
    Main functiuh on: runs the Python Automation Report Generator.
    """
    print("Python Automation Report Generator\n")
    directory = input("Enter directory name: ")

    if not os.path.isdir(directory):
        print("Directory does not exist. Ending program.")
        return

    try:
        counts = count_files(directory)
        oldest, newest = find_oldest_and_newest(directory)
        old_files = find_old_files(directory)
        write_report(directory, counts, oldest, newest, old_files)
        display_summary(counts, oldest, newest)

    except PermissionError:
        print("Unable to access directory.")
    except Exception:
        print("An unexpected error occurred.")


main()
