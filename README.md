# 📊 Data Analyzer and Transformer

A menu-driven Python program designed to analyze and transform **1D and 2D list-based data**.

This project demonstrates important Python programming concepts such as built-in functions, user-defined functions, `*args`, `**kwargs`, recursion, lambda functions, global variables, multiple return values, and sorting techniques.

---

## 📌 Project Overview

The **Data Analyzer and Transformer** is a console-based Python application that allows users to enter, analyze, transform, and sort numerical datasets.

The program supports:

* 📋 1D Lists
* 📊 2D Lists / Matrices
* 📈 Data Analysis
* 🔄 Data Transformation
* 🔢 Sorting
* 🧠 Python Programming Concepts

---

## ✨ Features

* Enter 1D numerical data manually
* Load sample 1D data
* Enter 2D data manually
* Load sample 2D data
* Calculate total number of elements
* Find minimum and maximum values
* Calculate sum and average
* Find duplicate values
* Find unique values
* Filter values using a threshold
* Transform values using `map()`
* Use `lambda` functions
* Calculate factorial using recursion
* Calculate Fibonacci numbers using recursion
* Sort 1D lists in ascending order
* Sort 1D lists in descending order
* Sort 2D lists
* Demonstrate `sort()` vs `sorted()`
* Demonstrate `*args`
* Demonstrate `**kwargs`
* Demonstrate global variables
* Display function documentation using `__doc__`
* Handle invalid user input using exception handling

---

## 🛠️ Technologies Used

* Python 3
* Python Lists
* Functions
* Lambda Functions
* Recursion
* Built-in Functions
* `map()`
* `filter()`
* List Comprehension
* Exception Handling
* Console Input/Output

---

## 📚 Python Concepts Demonstrated

### 1. Built-in Functions

The project uses Python's built-in functions:

```python
len()
sum()
min()
max()
```

These functions are used to calculate basic statistics of the dataset.

---

### 2. User-Defined Functions

The project contains several user-defined functions such as:

```python
calculate_average()
find_duplicates()
find_unique_values()
calculate_statistics()
```

These functions perform specific operations on the dataset.

---

### 3. `*args`

The `*args` concept allows a function to accept multiple positional arguments.

Example:

```python
def display_args(*values):
    for value in values:
        print(value)
```

---

### 4. `**kwargs`

The `**kwargs` concept allows a function to accept multiple key-value pairs.

Example:

```python
def display_kwargs(**details):
    for key, value in details.items():
        print(key, value)
```

---

### 5. Global Keyword

The project uses a global variable to store dataset statistics.

```python
dataset_summary = {
    "total_elements": 0,
    "sum": 0,
    "mean": 0
}
```

The `global` keyword is used to update this variable from inside a function.

---

### 6. Returning Multiple Values

Python allows a function to return multiple values.

Example:

```python
def calculate_statistics(dataset):
    minimum = min(dataset)
    maximum = max(dataset)
    total = sum(dataset)
    average = total / len(dataset)

    return minimum, maximum, total, average
```

The returned values are stored in multiple variables:

```python
minimum, maximum, total, average = calculate_statistics(data)
```

---

### 7. Recursion

The project demonstrates recursion using **Factorial** and **Fibonacci**.

#### Factorial

```python
def factorial(number):
    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)
```

Example:

```text
Factorial of 5 = 120
```

#### Fibonacci

```python
def fibonacci(number):
    if number <= 0:
        return 0

    if number == 1:
        return 1

    return fibonacci(number - 1) + fibonacci(number - 2)
```

---

### 8. Lambda Functions

Lambda functions are used with `filter()` and `map()`.

#### Filtering Data

```python
filtered_data = list(
    filter(lambda x: x >= threshold, dataset)
)
```

#### Transforming Data

```python
transformed_data = list(
    map(lambda x: x * 2, filtered_data)
)
```

Example:

```text
Original Data:
[10, 20, 30, 40, 50]

Threshold:
30

Filtered Data:
[30, 40, 50]

Transformed Data:
[60, 80, 100]
```

---

### 9. Sorting 1D Data

The project supports:

* Ascending order
* Descending order

Example:

```python
sorted_data = sorted(dataset)
```

Descending:

```python
sorted_data = sorted(dataset, reverse=True)
```

---

### 10. `sort()` vs `sorted()`

The project demonstrates the difference between `sort()` and `sorted()`.

#### `sorted()`

`sorted()` creates a new sorted list.

```python
new_list = sorted(data)
```

The original list remains unchanged.

#### `sort()`

`sort()` modifies the original list.

```python
data.sort()
```

---

### 11. Sorting 2D Lists

The project can sort rows of a 2D list based on the first value.

Example:

```python
data = [
    [34, 12, 56],
    [78, 43, 21],
    [90, 15, 65]
]
```

Sorting is performed using:

```python
sorted(
    matrix,
    key=lambda row: row[0]
)
```

---

## 📋 Main Menu

When the program starts, the following menu is displayed:

```text
=================================================================
WELCOME TO THE DATA ANALYZER AND TRANSFORMER PROGRAM
=================================================================

Main Menu:

1. Input Data
2. Display Data Summary (Built-in Functions)
3. User-Defined Functions
4. Calculate Factorial / Fibonacci (Recursion)
5. Filter Data by Threshold (Lambda Function)
6. Sort Data
7. Display Dataset Statistics (Return Multiple Values)
8. Display Dataset Characteristics (**kwargs)
9. Demonstrate *args
10. Display Global Dataset Summary
11. Display 2D List
12. Sort 2D List
13. Demonstrate sort() vs sorted()
14. Display Function Documentation (__doc__)
15. Exit Program
```

---

## 🧪 Sample Dataset

### 1D Sample Data

```python
[34, 12, 56, 78, 43, 21, 90]
```

### 2D Sample Data

```python
[
    [34, 12, 56],
    [78, 43, 21],
    [90, 15, 65]
]
```

---

## 💻 Example Output

```text
Data Summary:
- Total elements: 7
- Minimum value: 12
- Maximum value: 90
- Sum of all values: 334
- Average value: 47.71
```

---

## 🚀 How to Run

### Step 1: Install Python

Make sure Python 3 is installed on your computer.

Check the version:

```bash
python --version
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/your-username/data-analyzer-and-transformer.git
```

### Step 3: Open the Project Folder

```bash
cd data-analyzer-and-transformer
```

### Step 4: Run the Program

Replace `data_analyzer.py` with your actual Python filename if it is different.

```bash
python data_analyzer.py
```

---

## 📂 Project Structure

```text
Data-Analyzer-and-Transformer/
│
├── data_analyzer.py
└── README.md
```

---

## 🎯 Learning Objectives

This project helps in understanding:

* 1D and 2D lists
* Python functions
* Built-in functions
* User-defined functions
* `*args`
* `**kwargs`
* Global variables
* Recursion
* Lambda functions
* `map()` and `filter()`
* Multiple return values
* Sorting
* List comprehension
* Exception handling
* Function documentation using `__doc__`
* Menu-driven Python applications

---

## 🔮 Future Improvements

Possible improvements for future versions:

* Add data visualization using Matplotlib
* Add CSV import/export
* Add JSON support
* Add median and mode calculations
* Add searching functionality
* Add file-based data storage
* Add GUI using Tkinter
* Add database integration
* Improve performance for large datasets

---

## 👨‍💻 Author

**Dipen Patni**

IT Engineering Graduate | Graphic Designer | UI/UX Designer

---

## 📄 License

This project is created for **educational and learning purposes**.

You are free to study, modify, and improve the code.
