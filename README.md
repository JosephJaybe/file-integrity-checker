# File Integrity Checker

## Project Overview
The File Integrity Checker is a beginner cybersecurity project developed using Python and SHA-256 hashing in Kali Linux.

It helps detect unauthorized or unexpected file modifications by comparing a file's current hash against a previously saved baseline hash.

## Objective
The objective of this project is to demonstrate how cryptographic hashing can be used to monitor file integrity and identify changes that may indicate tampering.

## Features
- Calculates SHA-256 hashes of files.
- Creates and saves an original hash baseline.
- Compares current file hashes against the saved baseline.
- Detects file modifications.
- Displays a warning when changes are detected.
- Allows the user to reset the baseline.
- Provides an interactive terminal menu.

## Technologies Used
- Python 3
- hashlib
- os
- SHA-256
- Kali Linux

## How It Works
1. The user selects an operation from the program menu.
2. The program reads the selected file.
3. SHA-256 calculates a unique hash based on the file's contents.
4. The hash is stored as a baseline or compared against an existing baseline.
5. If the hashes differ, the program reports that the file has been modified.

## Installation and Usage

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd file-integrity-checker
```

Run the program:

```bash
python3 integrity_checker.py
```

Choose an option from the menu and provide the file path you want to monitor.

## Testing
The project was tested by:
- Creating a baseline for a test file.
- Checking a file without modifying it.
- Modifying the test file and checking for a warning.
- Resetting the baseline after an intentional modification.
- Testing invalid menu options.

## Cybersecurity Relevance
File integrity monitoring is an important security practice used to identify changes to files that may indicate unauthorized access, tampering, or malware activity.

This project demonstrates the basic principles of file integrity monitoring using cryptographic hashing.

## Limitations
- The current version stores a baseline in a local text file.
- It monitors one baseline at a time.
- The baseline file itself is not protected against tampering.
- It does not automatically monitor files in real time.

This project is a learning tool and is not intended to replace enterprise file integrity monitoring systems.

## Future Improvements
- Monitor multiple files independently.
- Protect baseline records from unauthorized modification.
- Add timestamps and monitoring logs.
- Implement automatic directory monitoring.
- Add alert notifications.

## Screenshots
Project screenshots will be added here to demonstrate baseline creation, integrity verification, modification detection, and baseline reset.

## Author
Joseph Umoh

Cybersecurity Portfolio Project
