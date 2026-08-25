"""
Project: Data Analyzer and Transformer
Description:
A menu-driven Python program used to analyze and transform
1D and 2D list-based data.

Topics demonstrated:
1. Built-in functions
2. User-defined functions
3. *args
4. **kwargs
5. __doc__
6. Recursion
7. Lambda functions
8. global keyword
9. Returning multiple values
10. Sorting 1D and 2D lists
"""

# ============================================================
# GLOBAL VARIABLES
# ============================================================

# Global variable to store the dataset summary
dataset_summary = {
    "total_elements": 0,
    "sum": 0,
    "mean": 0
}

# Global dataset
data = []


# ============================================================
# 1. BUILT-IN FUNCTIONS
# ============================================================

def display_builtin_summary(dataset):
    """
    Display basic statistics using Python built-in functions.

    Built-in functions used:
    len(), sum(), min(), max()
    """

    if not dataset:
        print("\nNo data available. Please enter data first.")
        return

    print("\nData Summary:")
    print("- Total elements:", len(dataset))
    print("- Minimum value:", min(dataset))
    print("- Maximum value:", max(dataset))
    print("- Sum of all values:", sum(dataset))

    average = sum(dataset) / len(dataset)
    print("- Average value:", round(average, 2))


# ============================================================
# 2. USER-DEFINED FUNCTIONS
# ============================================================

def calculate_average(dataset):
    """
    Calculate and return the average of the dataset.
    """

    if len(dataset) == 0:
        return 0

    return sum(dataset) / len(dataset)


def find_duplicates(dataset):
    """
    Find duplicate values in a dataset.
    """

    duplicates = []

    for value in dataset:
        if dataset.count(value) > 1 and value not in duplicates:
            duplicates.append(value)

    return duplicates


def find_unique_values(dataset):
    """
    Find unique values from the dataset.
    """

    unique_values = []

    for value in dataset:
        if value not in unique_values:
            unique_values.append(value)

    return unique_values


def display_udf_results(dataset):
    """
    Demonstrate user-defined functions.
    """

    if not dataset:
        print("\nNo data available. Please enter data first.")
        return

    average = calculate_average(dataset)
    duplicates = find_duplicates(dataset)
    unique_values = find_unique_values(dataset)

    print("\nUser-Defined Function Results:")
    print("- Average:", round(average, 2))

    if duplicates:
        print("- Duplicate values:", duplicates)
    else:
        print("- Duplicate values: None")

    print("- Unique values:", unique_values)


# ============================================================
# 3. *ARGS
# ============================================================

def display_args(*values):
    """
    Accept multiple values using *args and display them.
    """

    print("\nValues received using *args:")

    for index, value in enumerate(values, start=1):
        print(f"Value {index}: {value}")


# ============================================================
# 4. **KWARGS
# ============================================================

def display_kwargs(**details):
    """
    Accept key-value pairs using **kwargs and display
    dataset characteristics.
    """

    print("\nDataset Characteristics using **kwargs:")

    for key, value in details.items():
        print(f"- {key}: {value}")


# ============================================================
# 5. GLOBAL KEYWORD
# ============================================================

def update_global_summary(dataset):
    """
    Update the global dataset_summary dictionary.

    Demonstrates the use of the global keyword.
    """

    global dataset_summary

    if not dataset:
        dataset_summary = {
            "total_elements": 0,
            "sum": 0,
            "mean": 0
        }
        return

    dataset_summary["total_elements"] = len(dataset)
    dataset_summary["sum"] = sum(dataset)
    dataset_summary["mean"] = round(sum(dataset) / len(dataset), 2)


def display_global_summary():
    """
    Display the summary stored in the global variable.
    """

    print("\nGlobal Dataset Summary:")

    print(
        "- Total elements:",
        dataset_summary["total_elements"]
    )

    print(
        "- Sum:",
        dataset_summary["sum"]
    )

    print(
        "- Mean:",
        dataset_summary["mean"]
    )


# ============================================================
# 6. RETURN MULTIPLE VALUES
# ============================================================

def calculate_statistics(dataset):
    """
    Return minimum, maximum, sum and average
    as multiple values.
    """

    if not dataset:
        return 0, 0, 0, 0

    minimum = min(dataset)
    maximum = max(dataset)
    total = sum(dataset)
    average = total / len(dataset)

    return minimum, maximum, total, average


def display_multiple_statistics(dataset):
    """
    Display statistics returned by a function.
    """

    if not dataset:
        print("\nNo data available. Please enter data first.")
        return

    minimum, maximum, total, average = calculate_statistics(dataset)

    print("\nDataset Statistics:")

    print("- Minimum value:", minimum)
    print("- Maximum value:", maximum)
    print("- Sum of all values:", total)
    print("- Average value:", round(average, 2))


# ============================================================
# 7. RECURSION - FACTORIAL
# ============================================================

def factorial(number):
    """
    Calculate factorial using recursion.

    Example:
    factorial(5) = 5 * 4 * 3 * 2 * 1 = 120
    """

    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)


# ============================================================
# 8. RECURSION - FIBONACCI
# ============================================================

def fibonacci(number):
    """
    Calculate Fibonacci number using recursion.
    """

    if number <= 0:
        return 0

    if number == 1:
        return 1

    return fibonacci(number - 1) + fibonacci(number - 2)


def recursive_operations():
    """
    Menu for recursive calculations.
    """

    print("\nRecursive Operations")
    print("1. Factorial")
    print("2. Fibonacci")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            number = int(
                input("Enter a number to calculate its factorial: ")
            )

            if number < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                result = factorial(number)
                print(f"\nFactorial of {number} is: {result}")

        except ValueError:
            print("Please enter a valid integer.")

    elif choice == "2":

        try:
            number = int(
                input("Enter the Fibonacci position: ")
            )

            if number < 0:
                print("Please enter a non-negative number.")
            else:
                result = fibonacci(number)
                print(f"\nFibonacci({number}) = {result}")

        except ValueError:
            print("Please enter a valid integer.")

    else:
        print("Invalid choice.")


# ============================================================
# 9. LAMBDA FUNCTION
# ============================================================

def filter_by_threshold(dataset):
    """
    Filter values using a lambda function,
    map() and filter().
    """

    if not dataset:
        print("\nNo data available. Please enter data first.")
        return

    try:

        threshold = float(
            input(
                "\nEnter a threshold value to filter "
                "values >= threshold: "
            )
        )

        # Lambda + filter()
        filtered_data = list(
            filter(lambda x: x >= threshold, dataset)
        )

        # Lambda + map()
        transformed_data = list(
            map(lambda x: x * 2, filtered_data)
        )

        print("\nFiltered Data (values >= threshold):")
        print(filtered_data)

        print("\nTransformed Data (values multiplied by 2):")
        print(transformed_data)

    except ValueError:
        print("Please enter a valid number.")


# ============================================================
# 10. SORTING 1D DATA
# ============================================================

def sort_1d_data(dataset):
    """
    Sort a 1D list using sort() and sorted().
    Demonstrates ascending and descending order.
    """

    if not dataset:
        print("\nNo data available. Please enter data first.")
        return

    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")

    choice = input("Enter your choice: ")

    # Demonstrate sorted() - creates a new list
    if choice == "1":

        sorted_data = sorted(dataset)

        print("\nOriginal Data:")
        print(dataset)

        print("\nSorted Data in Ascending Order:")
        print(sorted_data)

    elif choice == "2":

        sorted_data = sorted(
            dataset,
            reverse=True
        )

        print("\nOriginal Data:")
        print(dataset)

        print("\nSorted Data in Descending Order:")
        print(sorted_data)

    else:
        print("Invalid sorting choice.")


# ============================================================
# 11. SORT() DEMONSTRATION
# ============================================================

def demonstrate_sort_method(dataset):
    """
    Demonstrate the difference between sort()
    and sorted().
    """

    if not dataset:
        print("\nNo data available.")
        return

    original = dataset.copy()

    print("\nOriginal List:")
    print(original)

    # sorted() returns a NEW list
    new_sorted_list = sorted(original)

    print("\nUsing sorted():")
    print(new_sorted_list)

    print("Original list after sorted():")
    print(original)

    # sort() changes the original list
    original.sort()

    print("\nUsing sort():")
    print(original)

    print("sort() changes the original list in-place.")


# ============================================================
# 12. 2D LIST
# ============================================================

def display_2d_list(matrix):
    """
    Display a 2D list in a formatted grid structure.
    """

    if not matrix:
        print("\n2D list is empty.")
        return

    print("\n2D List / Matrix:")

    for row in matrix:
        print(" | ".join(str(value) for value in row))


def input_2d_data():
    """
    Allow the user to enter a 2D list.
    """

    matrix = []

    try:

        rows = int(input("\nEnter number of rows: "))
        columns = int(input("Enter number of columns: "))

        if rows <= 0 or columns <= 0:
            print("Rows and columns must be greater than zero.")
            return []

        for i in range(rows):

            row = []

            print(f"\nEnter values for Row {i + 1}:")

            for j in range(columns):

                value = float(
                    input(
                        f"Enter value [{i + 1}][{j + 1}]: "
                    )
                )

                # Convert integer-like float to int
                if value.is_integer():
                    value = int(value)

                row.append(value)

            matrix.append(row)

        print("\n2D data stored successfully!")

        return matrix

    except ValueError:
        print("Please enter valid numeric values.")
        return []


# ============================================================
# 13. SORTING 2D LIST
# ============================================================

def sort_2d_data(matrix):
    """
    Sort rows of a 2D list using sorted().
    """

    if not matrix:
        print("\nNo 2D data available.")
        return

    print("\nOriginal 2D List:")
    display_2d_list(matrix)

    print("\nChoose sorting option:")
    print("1. Sort rows by first value - Ascending")
    print("2. Sort rows by first value - Descending")

    choice = input("Enter your choice: ")

    if choice == "1":

        sorted_matrix = sorted(
            matrix,
            key=lambda row: row[0]
        )

        print("\nSorted 2D List:")
        display_2d_list(sorted_matrix)

    elif choice == "2":

        sorted_matrix = sorted(
            matrix,
            key=lambda row: row[0],
            reverse=True
        )

        print("\nSorted 2D List:")
        display_2d_list(sorted_matrix)

    else:
        print("Invalid choice.")


# ============================================================
# 14. SAMPLE DATA
# ============================================================

def get_sample_1d_data():
    """
    Return sample 1D data.
    """

    return [34, 12, 56, 78, 43, 21, 90]


def get_sample_2d_data():
    """
    Return sample 2D data.
    """

    return [
        [34, 12, 56],
        [78, 43, 21],
        [90, 15, 65]
    ]


# ============================================================
# 15. INPUT DATA
# ============================================================

def input_data():
    """
    Input 1D or 2D dataset from the user.
    """

    global data

    print("\nInput Data")
    print("1. Enter 1D data manually")
    print("2. Use sample 1D data")
    print("3. Enter 2D data manually")
    print("4. Use sample 2D data")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:

            values = input(
                "\nEnter data for a 1D array "
                "(separated by spaces): "
            )

            data = [
                float(value)
                for value in values.split()
            ]

            # Convert integer-like floats to integers
            data = [
                int(value) if value.is_integer() else value
                for value in data
            ]

            print("\nData has been stored successfully!")

        except ValueError:
            print("Invalid input. Please enter numbers only.")

    elif choice == "2":

        data = get_sample_1d_data()

        print("\nSample 1D data loaded successfully!")
        print("Data:", data)

    elif choice == "3":

        data = input_2d_data()

    elif choice == "4":

        data = get_sample_2d_data()

        print("\nSample 2D data loaded successfully!")
        display_2d_list(data)

    else:
        print("Invalid choice.")


# ============================================================
# 16. DATA TYPE CHECK
# ============================================================

def is_2d_list(dataset):
    """
    Check whether the dataset is a 2D list.
    """

    return (
        isinstance(dataset, list)
        and len(dataset) > 0
        and isinstance(dataset[0], list)
    )


# ============================================================
# 17. *ARGS DEMONSTRATION
# ============================================================

def args_demo():
    """
    Demonstrate *args by accepting multiple values.
    """

    try:

        values = input(
            "\nEnter multiple numbers separated by spaces: "
        ).split()

        numbers = [
            float(value)
            for value in values
        ]

        display_args(*numbers)

    except ValueError:
        print("Please enter numbers only.")


# ============================================================
# 18. **KWARGS DEMONSTRATION
# ============================================================

def kwargs_demo(dataset):
    """
    Demonstrate **kwargs using dataset characteristics.
    """

    if not dataset:
        print("\nNo data available.")
        return

    if is_2d_list(dataset):

        rows = len(dataset)
        columns = len(dataset[0])

        total_elements = sum(
            len(row) for row in dataset
        )

        all_values = [
            value
            for row in dataset
            for value in row
        ]

        display_kwargs(
            data_type="2D List",
            rows=rows,
            columns=columns,
            total_elements=total_elements,
            minimum=min(all_values),
            maximum=max(all_values),
            sum=sum(all_values)
        )

    else:

        display_kwargs(
            data_type="1D List",
            total_elements=len(dataset),
            minimum=min(dataset),
            maximum=max(dataset),
            sum=sum(dataset),
            average=round(
                calculate_average(dataset),
                2
            )
        )


# ============================================================
# 19. DOCUMENTATION DISPLAY
# ============================================================

def display_documentation():
    """
    Display documentation of important functions
    using the __doc__ attribute.
    """

    print("\n" + "=" * 65)
    print("FUNCTION DOCUMENTATION")
    print("=" * 65)

    print("\n1. Built-in Functions:")
    print(display_builtin_summary.__doc__)

    print("\n2. Average Function:")
    print(calculate_average.__doc__)

    print("\n3. Duplicate Function:")
    print(find_duplicates.__doc__)

    print("\n4. *args Function:")
    print(display_args.__doc__)

    print("\n5. **kwargs Function:")
    print(display_kwargs.__doc__)

    print("\n6. Recursion - Factorial:")
    print(factorial.__doc__)

    print("\n7. Recursion - Fibonacci:")
    print(fibonacci.__doc__)

    print("\n8. Lambda Function:")
    print(filter_by_threshold.__doc__)

    print("\n9. Multiple Return Values:")
    print(calculate_statistics.__doc__)

    print("\n10. Sorting:")
    print(sort_1d_data.__doc__)


# ============================================================
# 20. DATASET SUMMARY FOR **KWARGS
# ============================================================

def dataset_characteristics(dataset):
    """
    Display dataset characteristics using **kwargs.
    """

    if not dataset:
        print("\nNo data available.")
        return

    if is_2d_list(dataset):

        rows = len(dataset)
        columns = len(dataset[0])

        values = [
            value
            for row in dataset
            for value in row
        ]

        display_kwargs(
            structure="2D List",
            rows=rows,
            columns=columns,
            total_values=len(values),
            minimum=min(values),
            maximum=max(values),
            total=sum(values)
        )

    else:

        display_kwargs(
            structure="1D List",
            total_values=len(dataset),
            minimum=min(dataset),
            maximum=max(dataset),
            total=sum(dataset),
            average=round(
                calculate_average(dataset),
                2
            )
        )


# ============================================================
# 21. MAIN MENU
# ============================================================

def main_menu():
    """
    Display the main menu and control the program.
    """

    global data

    print("\n" + "=" * 65)
    print("WELCOME TO THE DATA ANALYZER AND TRANSFORMER PROGRAM")
    print("=" * 65)

    while True:

        print("\nMain Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. User-Defined Functions")
        print("4. Calculate Factorial / Fibonacci (Recursion)")
        print("5. Filter Data by Threshold (Lambda Function)")
        print("6. Sort Data")
        print("7. Display Dataset Statistics (Return Multiple Values)")
        print("8. Display Dataset Characteristics (**kwargs)")
        print("9. Demonstrate *args")
        print("10. Display Global Dataset Summary")
        print("11. Display 2D List")
        print("12. Sort 2D List")
        print("13. Demonstrate sort() vs sorted()")
        print("14. Display Function Documentation (__doc__)")
        print("15. Exit Program")

        choice = input("\nPlease enter your choice: ")

        # ----------------------------------------------------
        # OPTION 1 - INPUT DATA
        # ----------------------------------------------------

        if choice == "1":

            input_data()

            # Update global summary
            if data and not is_2d_list(data):
                update_global_summary(data)

        # ----------------------------------------------------
        # OPTION 2 - BUILT-IN FUNCTIONS
        # ----------------------------------------------------

        elif choice == "2":

            if is_2d_list(data):

                print(
                    "\nBuilt-in summary is currently designed "
                    "for 1D data."
                )

                print(
                    "Use option 11 to display the 2D list."
                )

            else:

                display_builtin_summary(data)

        # ----------------------------------------------------
        # OPTION 3 - USER DEFINED FUNCTIONS
        # ----------------------------------------------------

        elif choice == "3":

            if is_2d_list(data):

                print(
                    "\nUDF operations are designed for 1D data."
                )

            else:

                display_udf_results(data)

        # ----------------------------------------------------
        # OPTION 4 - RECURSION
        # ----------------------------------------------------

        elif choice == "4":

            recursive_operations()

        # ----------------------------------------------------
        # OPTION 5 - LAMBDA
        # ----------------------------------------------------

        elif choice == "5":

            if is_2d_list(data):

                print(
                    "\nLambda filtering is designed "
                    "for 1D data."
                )

            else:

                filter_by_threshold(data)

        # ----------------------------------------------------
        # OPTION 6 - SORTING
        # ----------------------------------------------------

        elif choice == "6":

            if is_2d_list(data):

                sort_2d_data(data)

            else:

                sort_1d_data(data)

        # ----------------------------------------------------
        # OPTION 7 - MULTIPLE RETURN VALUES
        # ----------------------------------------------------

        elif choice == "7":

            if is_2d_list(data):

                print(
                    "\nMultiple statistics are designed "
                    "for 1D data."
                )

            else:

                display_multiple_statistics(data)

        # ----------------------------------------------------
        # OPTION 8 - KWARGS
        # ----------------------------------------------------

        elif choice == "8":

            dataset_characteristics(data)

        # ----------------------------------------------------
        # OPTION 9 - ARGS
        # ----------------------------------------------------

        elif choice == "9":

            args_demo()

        # ----------------------------------------------------
        # OPTION 10 - GLOBAL
        # ----------------------------------------------------

        elif choice == "10":

            display_global_summary()

        # ----------------------------------------------------
        # OPTION 11 - DISPLAY 2D
        # ----------------------------------------------------

        elif choice == "11":

            if is_2d_list(data):

                display_2d_list(data)

            else:

                print(
                    "\nCurrent dataset is not a 2D list."
                )

        # ----------------------------------------------------
        # OPTION 12 - SORT 2D
        # ----------------------------------------------------

        elif choice == "12":

            if is_2d_list(data):

                sort_2d_data(data)

            else:

                print(
                    "\nPlease load a 2D list first."
                )

        # ----------------------------------------------------
        # OPTION 13 - SORT VS SORTED
        # ----------------------------------------------------

        elif choice == "13":

            if is_2d_list(data):

                print(
                    "\nsort() vs sorted() demonstration "
                    "is for 1D list."
                )

            else:

                demonstrate_sort_method(data)

        # ----------------------------------------------------
        # OPTION 14 - DOC
        # ----------------------------------------------------

        elif choice == "14":

            display_documentation()

        # ----------------------------------------------------
        # OPTION 15 - EXIT
        # ----------------------------------------------------

        elif choice == "15":

            print(
                "\nThank you for using the "
                "Data Analyzer and Transformer Program."
            )

            print("Goodbye!")

            break

        # ----------------------------------------------------
        # INVALID CHOICE
        # ----------------------------------------------------

        else:

            print(
                "\nInvalid choice. "
                "Please select an option from the menu."
            )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":
    main_menu()