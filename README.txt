## Program Overview

This Python program demonstrates **file handling with error management** through two tasks:

1. **Read a File and Handle Errors**

   * Tries to open and read the file **`sample.txt`**.
   * If the file exists, it prints each line.
   * If the file is not found, it displays an error message instead of crashing.

2. **Write and Append Data to a File**

   * Asks the user to enter text and writes it to **`output.txt`** (overwrites existing content).
   * Asks for additional input and appends it to the same file.
   * Finally, reads the file again and prints its full content.

---

## How to Run

1. Save the code in a file (e.g., `main.py`).
2. Open a terminal or command prompt.
3. Navigate to the folder where the file is located.
4. Run the program with:

```
python main.py
```

---

## Example Output

### Task 1: Read a File

```
Task 1: Read a File and Handle Errors

Error: The file 'sample.txt' was not found.
```

*(If `sample.txt` exists, its contents will be displayed instead.)*

### Task 2: Write and Append

```
Task 2: Write and Append Data to a File

Enter text to write to the file: Hello World
Data successfully written to output.txt.

Enter additional text to append: Python is fun!
Data successfully appended

Final content of the file:
Hello, Python!
Learning file handling in Python.
```