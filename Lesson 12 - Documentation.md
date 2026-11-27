# Lesson 12 - Documentation

The example code for this lesson is in `documentation.py`. Open it alongside
these notes.

> "Code is more often read than written." (Guido van Rossum)

Imagine you are on a team, and each teammate contributes pieces of code to a
larger project. Which of these would you rather receive?

```python
def foo():
    return 5 * 8 / 10 ** 9 % 2 + 1

xyzzy = 5
corge = xyzzy ** 5 + foo()
print(str(corge))
```

```python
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

# given the speed of a car in km/h, calculate the rotational velocity
speed_of_car = 5
rotational_velocity = speed_of_car ** 5 + seidelonian_constant()
print(str(rotational_velocity))
```

Both do the same work, but the second is much easier to read, and the purpose
of the function is clear.

## Header and comments

We have already learned about the program header and comments. In your next
assignment you will be assessed on an accurate, up-to-date header and on
descriptive comments throughout your program.

Include enough comments that someone can follow what you are trying to do. One
comment can cover a "block" of code (see the example above). This includes code
inside functions: all code should be commented.

## Function documentation (docstrings)

Docstrings are Python's formal way of documenting functions and other
structures (the Grade 12 course uses them more). For functions, we will use a
standard format called NumPy/SciPy docstrings, written in reStructuredText:

```python
def function_name(parameter1, parameter2, parameter3=0):
    '''
    Short summary of the use of the function

    Longer description of the use of the function. This is an area where you can
    expand on the short summary.

    Parameters
    ----------
    parameter1 : type
      description of parameter1
    parameter2 : type
      description of parameter2
    parameter3 : type, optional
      description of parameter3

    Returns
    -------
    type
      description of what's being returned

    Warnings (this section is optional)
    --------
    This is a free-text area that describes any warnings that could come up
    in this program

    Raises (this section is only needed if your function raises an exception)
    ------
    ExceptionType
      Describe why/how this exception gets raised
    '''
    # code of function
```

Warnings is optional. You **must** always Include:

- Short summary
- Longer description
- Parameters (write None if there are no parameters)
- Returns (write None if there is no returned value)
- Raises (remove if the function does not raise errors)

## Example

Here is `late_calculator()` from Lesson 11 with documentation added. The
descriptive comments were already there.

Keep the formatting, including the indents. The point of a standard is quality
and consistency, so everyone can follow and understand it.

```python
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
```

## Assessment

Your header, comments and function documentation will be assessed in your next
assignment. Docstrings will not be on the next test, but they will be on the
final exam. You will never have to memorize the format or type it out from
scratch, but given an example or template you may have to correct it, explain
sections, or fill in or change fields.

## Lab

That is it for the lesson. Move on to Lab 12, in `README.md`.
