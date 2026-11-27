# Python Object-Oriented Programming

Small Python projects for practicing object-oriented programming, from a command-line student exercise to a school management application.

## Projects

| Project | What it covers | Start here |
| --- | --- | --- |
| [Basic](Basic/README.md) | A console-based `Student` class, object state, mark updates, and class methods. | [`Basic/students.py`](Basic/students.py) |
| [Student Management System](Student%20Management%20System/Readme.md) | Student and teacher records, grades, JSON persistence, a console interface, and a Streamlit web interface. | [`Student Management System/Readme.md`](Student%20Management%20System/Readme.md) |

### School Management System preview

The interface previews below use fictional example records and are illustrative images of the Streamlit app's layout.

![Schoolroom dashboard preview](images/schoolroom-dashboard.svg)

More screens: [student directory](images/schoolroom-students.svg) · [grade entry](images/schoolroom-grade-entry.svg)

## Getting started

- Install Python 3.
- For the **Basic** project, run `python students.py` from the `Basic` folder.
- For the **Student Management System** console, run `python main.py` from the `Student Management System` folder.
- For its **web interface**, install the packages `streamlit` and `pandas`, then run `streamlit run app.py` from the `Student Management System` folder. See the [project guide](Student%20Management%20System/Readme.md) for complete instructions.

## Lessons learned

- Classes and instances are useful for grouping related data and behavior.
- Inheritance and abstract base classes can give different domain objects a shared interface.
- Input validation and duplicate checks help keep records consistent.
- JSON provides a simple way to persist small projects between runs.
- A graphical interface and a console interface can present the same domain in different ways.

## Conclusion

Together, these projects show a practical progression from learning Python classes to building a small application with persistent data and a browser-based interface. They are educational examples rather than production-ready school software.
