#-----------------------------------------------------------------------------
# Name:        Documentation (documentation.py)
# Purpose:     Demonstrating descriptive comments and NumPy-style function
#              docstrings, using the late calculator from Lesson 11
#
# Author:      Mr. Kowalczewski
# Created:     28-Sept-2026
# Updated:     16-Nov-2026
#-----------------------------------------------------------------------------

def seidelonian_constant():
    '''
    This function calculates the Seidelonian constant and returns that value to the caller

    Parameters
    ----------
    None

    Returns
    -------
    float
      The value of the Seidelonian constant.
    '''
    # calculate the numerator, denominator of the seidelonian constant and return the final result
    numerator = 5 * 8
    denominator = 10 ** 9 % 2 + 1
    return numerator / denominator


def late_calculator(grade, lates=0):
    '''
    Calculates the reduced grade of a student depending on number of lates.

    First checks that both parameters are integers, then that grade is between
    0 and 100 and lates is zero or more. If the parameters are valid, deducts 5%
    per late and returns the final grade.

    Parameters
    ----------
    grade : int
      the student's current grade
    lates : int, optional
      the number of lates the student has (default of zero)

    Returns
    -------
    int
      the student's final grade after deduction

    Raises
    ------
    TypeError
      if the grade or lates are not integers
    ValueError
      if grade is not between 0 and 100, or if lates is negative
    '''
    # raise TypeError if grade and lates are not integers
    if not isinstance(grade, int) or not isinstance(lates, int):
        raise TypeError("Grade and lates must be integers.")

    # raise ValueError for an invalid grade or lates
    if (grade < 0 or grade > 100) or lates < 0:
        raise ValueError("Grade must be between 0 and 100, lates must be 0 or more.")

    # Take off 5% per late and return
    lates_deduction = lates * 5
    grade = grade - lates_deduction
    return grade


# --- Readable code -----------------------------------------------------------
# given the speed of a car in km/h, calculate the rotational velocity
speed_of_car = 5
rotational_velocity = speed_of_car ** 5 + seidelonian_constant()
print(str(rotational_velocity))


# --- Using the documented function -------------------------------------------
# Calculating Billy's grade depending on how many lates he has
print("You have a student named Billy in your class, his grade is currently 90%")
try:
    lates = int(input("How many times was Billy late this week? "))
    billy_grade = late_calculator(90, lates)
    print(f"Billy's new grade is: {billy_grade}%")

    # Applying one late to his grade
    print("Oh no! It's raining today and Billy was late.")
    billy_grade = late_calculator(billy_grade, 1)
    print(f"Billy's new grade is: {billy_grade}%")

    # Checking if he's happy with his grade
    if billy_grade < 80:
        print("He will not be happy with his grade anymore")
# the error's message gets stored in the variable 'e'
except TypeError as e:
    print(f"TypeError: {e}")
except ValueError as e:
    print(f"ValueError: {e}")
