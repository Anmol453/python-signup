# Student Registration Console Application

A modular Python console application for interactive student registration with validation and colorful terminal output.

## Features

- Interactive one-question-at-a-time interface
- Comprehensive validation (age 10+, phone patterns, name formats)
- Auto-capitalization and formatted output
- Colorful ANSI terminal display
- Modular architecture with separation of concerns

## Quick Start

```bash
cd python_console_app
python main.py
```

## Project Structure

```
python_console_app/
├── main.py                     # Entry point
├── requirements.txt            # No dependencies
└── src/
    ├── controllers/           # Application flow
    ├── models/               # Student data model
    ├── services/             # Form processing
    ├── utils/                # Console utilities
    └── validators/           # Input validation
```

## Sample Output

```
============================================================
Hello John!
You are registered! Below are your details:
============================================================
Student ID        : STU1704067200123
First Name        : John
Middle Name       : N/A
Last Name         : Doe
Date of Birth     : 2005-03-15
Phone Number      : 555-123-4567
Desired Course    : Computer Science
Registration Date : 2024-01-01 10:20:00
============================================================
```

## Requirements

- Python 3.6+
- No external dependencies
