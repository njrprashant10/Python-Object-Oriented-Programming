# Student Management System

**Schoolroom** is a small Python application for registering students and teachers and recording student grades. It includes a console program and a Streamlit web interface, with records stored locally in JSON.

## Interface previews

These illustrative previews use fictional data and are based on the screens in `app.py`.

### Overview

![Schoolroom overview with summary metrics and charts](../images/schoolroom-dashboard.svg)

### Student directory

![Schoolroom student directory with search and student records](../images/schoolroom-students.svg)

### Grade entry

![Schoolroom grade entry form and recorded grades](../images/schoolroom-grade-entry.svg)

## Features

- Register students with a name, age, email, and roll number.
- Register teachers with a name, age, email, subject, and employee ID.
- Check required fields, basic email format, and duplicate student roll numbers or teacher IDs.
- Add or update subject grades for a student.
- Browse and search student and teacher records.
- View student averages, school metrics, and grade charts.
- Remove a student or teacher after confirming the action.
- Save records in `school_data.json` so they persist between runs.

## Two ways to run the project

Run commands from this project directory:

```powershell
cd "Student Management System"
```

### Console program

The console version uses Python's standard library:

```powershell
python main.py
```

It presents a one-action menu for registering a student or teacher, adding a grade, or viewing a record.

### Streamlit web app

The web app uses Streamlit and pandas. Install them if needed, then launch the app:

```powershell
python -m pip install streamlit pandas
streamlit run app.py
```

Streamlit prints a local URL to open in your browser. Stop the server with `Ctrl+C`.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit UI, domain classes, validation, and JSON data operations. |
| `main.py` | Interactive console version using abstract classes and JSON persistence. |
| `school_data.json` | Local student and teacher records shared by the scripts when run from this directory. |

## Data and scope

The JSON file is ordinary local data, not a protected database. Keep a backup before manually editing or replacing it. The app has no authentication, authorization, or multi-user data protection, so it is intended for learning and local demonstration—not for storing real student information or production use.

The web app expects to be launched with this folder as its working directory so it can find `school_data.json`.

## Lessons learned

- Abstract base classes can describe shared behavior while student and teacher classes provide their own registration rules.
- Separating records into JSON makes a small app's data survive restarts.
- Validation and duplicate checks prevent common mistakes in user-entered records.
- Streamlit can turn Python data operations into a navigable browser interface.
- Empty states and summary views help make record-management screens easier to use.
- Plain JSON is convenient for a demonstration, but it does not provide the protections or concurrency guarantees of a production database.

## Conclusion

Schoolroom brings together object-oriented modeling, input validation, persistence, and a user interface in one approachable project. It is a learning project and a foundation for future improvements such as a database, stronger validation, automated tests, and secure user access.
