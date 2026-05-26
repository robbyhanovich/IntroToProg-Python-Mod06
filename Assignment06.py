# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   Robby Hanovich, 23 May 2026, Modified script with the following:
#
#   Added Class
#       FileProcessor
#       IO
#
#   Added Functions
#       output_error_messages (messages: str, error: Exception = None)
#       output_menu (menu: str)
#       input_menu_choice ()
#       output_student_courses (student_data: list)
#       input_student_data (student_data: list)
#       read_data_from_file (file_name: str, student_data: list)
#       write_data_from_file (file_name: str, student_data: list)
#
# ------------------------------------------------------------------------------------------ #

import json

# Define and initialize Constants
FILE_NAME: str = "Enrollments.json"
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''

# Define and initialize variables
students: list = [] # a table of student data
menu_choice: str = ""  # Hold the choice made by the user.


# Processing ------------------------------------------------------------------------------ #

class FileProcessor:
    """
    A set of functions to work with JSON files

    Change Log: (Who, When, What)
    Robby Hanovich, 23 May 2026, Created Class
    """
    @staticmethod
    def read_data_from_file (file_name: str, student_data: list) -> list[dict[str,str]]:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function to read data from a JSON file.

            :param file_name: the name of the file to open and read from
            :param student_data: the list of student data
            :return: return the list of student data
        """
        file = None

        try:
            file = open(file_name, "r")
            student_data = json.load(file)

        except FileNotFoundError as e:
            IO.output_error_messages("\nError! The file was not found...creating file.\n", e)
            file = open(file_name, "w")
            file.close()

        except Exception as e:
            IO.output_error_messages("\nAn error was encountered.\n", e)

        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()

        return student_data

    @staticmethod
    def write_data_to_file (file_name: str, student_data: list) -> None:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function to write data to a file in JSON format.

            :param file_name: the name of the file to write data to
            :param student_data: the list of data to write
            :return: None
        """
        file = None

        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
            IO.output_error_messages("The following data was saved to file!")
            IO.output_student_courses(student_data)
        except Exception as e:
            IO.output_error_messages("Error: There was a problem with writing to the file. "
                                     "\nPlease check that the file is not open by another program.",e)
        finally:
            # Close the file
            if file is not None and file.closed == False:
                file.close()


class IO:
    """
    A set of functions to work with user input and output

    Change Log: (Who, When, What)
    Robby Hanovich, 23 May 2026, Created Class
    """

    @staticmethod
    def output_error_messages (messages: str, error: Exception = None) -> None:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function to display messages and error information to user.
            :param messages: a string to display to the user
            :param error: Optional, error information
            :return: None
        """
        print(f"{messages}")
        if not error is None:
            print (f"--- Technical Error Message -- '\n {error.__doc__} '\n {error.__str__()}")

    @staticmethod
    def output_menu (menu: str) -> None:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function to display menu choices to the user.

            :param menu: the menu string to display
            :return: None.
        """
        print(menu)

    @staticmethod
    def input_menu_choice ()-> str:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function get user input
            :return: the user input from the range of correct choices.
        """
        userinput: str = "0"

        try:
            userinput = input("What would you like to do? ")
            if userinput not in ("1","2","3","4"):
                raise Exception ("\nPlease select a value from 1 - 4.")

        except Exception as e:
            IO.output_error_messages(e.__str__())

        return userinput

    @staticmethod
    def output_student_courses (student_data: list)->None:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function to display registered students.
            :param student_data: the list of student data to be displayed
            :return: none
        """
        print("-" * 50)
        for student in student_data:
            print(f'{student["FirstName"]}, {student["LastName"]}, {student["CourseName"]}')
        print("-" * 50)

    @staticmethod
    def input_student_data (student_data: list) -> None:
        """
        Change Log: (Who, When, What)
        Robby Hanovich, 23 May 2026, Created function to display registered students.

            :param student_data: the list of student data to update
            :return: an updated list of student data
        """

        student_first_name: str = ""
        student_last_name: str = ""
        course_name: str = ""
        student: dict = {}

        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError ("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError ("The last name should not contain numbers.")
            course_name = input ("Please enter the name of the course: ")
            student = {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name}
            student_data.append (student)

            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")

        except ValueError as e:
            IO.output_error_messages(e.__str__())  # Prints the custom message

        except Exception as e:
            IO.output_error_messages("Error: There was a problem with your entered data\n",e)

# When the program starts, read the file data into a list of lists (table)
students = FileProcessor.read_data_from_file (file_name= FILE_NAME,student_data= students)

# Present and Process the data
while (True):

    # Present the menu of choices
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        # Process the data to create and display a custom message
        IO.output_student_courses(student_data=students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME,student_data= students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

print("Program Ended")
