# Basic Student Management

A small command-line exercise for practicing Python classes and object-oriented programming.

## What it demonstrates

The [`students.py`](students.py) module defines a `Student` class with a name, roll number, and marks. Its methods support updating marks and displaying a student's details. Class-level methods provide simple student lookup and interactive add/update flows.

When run directly, the script presents a text menu for adding a student, updating marks, listing students, or exiting.

## Run it

```powershell
cd Basic
python students.py
```

Python 3 is the only dependency.

## Object-oriented concepts

![Illustration of the Student class and its instances](../images/oop-student-model.svg)

- **Class and instances:** `Student` describes the fields and behavior shared by each student object.
- **Instance state:** each object stores its own name, roll number, and marks.
- **Methods:** `update_marks` and `show_details` operate on an individual student's state.
- **Class methods and shared state:** the class-level list and lookup method demonstrate working with a collection of students.

## Current limitation

The “Show all students” menu option is present, but `show_all_students` is currently defined outside the `Student` class. As a result, calling it as `Student.show_all_students()` raises an `AttributeError`. The method needs to be indented into the class to make that menu option work.

## Lessons learned

- A class keeps related data and operations together.
- Instance attributes keep each object's data separate.
- Class-level data is shared across instances, so it needs deliberate management.
- Menu-driven programs need to connect each menu action to a valid method.

## Conclusion

This project is a useful first step in object-oriented Python. It introduces classes, instance methods, class methods, and simple input-driven workflows; the listing limitation is a good opportunity to practice class structure and debugging.
