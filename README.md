# IS 3020 Final Project

## Student and Project Information

- Student name: Kyle Kakareka
- GitHub username: kykakareka1
- Project title: Student Success Planner
- Application purpose: Help students be better organized with their assignments as well as help prioritize more major assignments.

## How to Run the Application

Explain the required Python version, required files, and the exact steps for starting the application in PyCharm.

The Student Success Planner was created using Python in PyCharm. Python 3.8 or newer is recommended to run the application. The main file required is main.py, which contains the programs code. Since it uses built-in Python modules, no additional packages need to be installed. To start it, open PyCharm, open the Student Success Planner project, and select the main.py file. After you click the green 'Run' button to launch the program, the application will display a menu in the console where you can select different options. An assignments.csv file will automatically be created when assignments are saved.

## Major Features

List the major user-facing features implemented in the final application.

The Planner includes eight main features designed to help college students stay organized. Users can add assignments by entering the assignment name, course, due date, and priority level. They can view all assignments, mark assignments as complete, and view upcoming deadlines. The application also allows users to delete assignments, search for specific assignments by name or course, and change assignment priority levels. Finally, the program saves assignment information in a CSV file so that information can be accessed again when the application is reopened.

## Python Concepts Used

Explain how the application uses functions, collections, conditionals, loops, file persistence, and exception handling.

Functions are used to organize the different features, such as adding, viewing, searching, and deleting assignments. Lists and dictionaries store assignment information and allow multiple assignments to be managed at once. Conditional statements determine which actions are performed based on the users menu selection, while loops keep the application running until the user chooses to exit. For loops display and search through assignment records. File handling is used to save and load information through a CSV file. Finally, try/except statements help handle invalid dates and incorrect number inputs so the program can continue running without immediately stopping.

## Data Files

Describe each CSV or JSON file and provide a brief explanation of its fields.

When an assignment is saved, its under a CSV file and each one is stored with five fields:
1. Name: The name of the assignment
2. Course: The class or course associated with the assignments
3. Due Date: The deadline for completing the assignment
4. Priority: The importance of the assignment, listed as Low, Medium, or High.
5. Status: Shows whether the assignment is Complete or Incomplete
The CSV file will allow the student to keep their assignment information even after closing the program. When the application starts again, it loads the previously saved information.

## Testing Summary

Describe the major scenarios tested, including invalid input and file-related errors.

The application can be tested by adding assignments, viewing the assignment list, searching for specific courses or assignment names, changing priority levels, marking assignments as complete, and deleting assignments. I also considered invalid inputs, such as entering an incorrect date format, selecting an invalid priority, or entering letters instead of numbers when choosing an assignment. Additional testing should include opening the application without an existing CSV file and checking that previously saved assignments load correctly after restarting the program. These scenarios help make sure the application performs its main functions and handles common user mistakes.

## AI Use

Complete `AI_USAGE.md` and summarize the most important AI-assisted improvements here.
