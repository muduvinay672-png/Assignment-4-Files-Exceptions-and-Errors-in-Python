# Task 1: Read a File and Handle Errors
print("\nTask 1: Read a File and Handle Errors\n")
try:
    with open("sample.txt", "r") as file:
        for line in file:
            print(line.strip())
        
except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")



# Task 2: Write and Append Data to a File

print("\nTask 2: Write and Append Data to a File")
user_Input = input("\nEnter text to write to the file: ")

try:
    with open("output.txt", "w") as file:
        file.write(user_Input + "\n")
    print("Data successfully written to output.txt.")

    additioal_input = input("\nEnter additional text to append: ")
    with open("output.txt", "a") as file:
        file.write(additioal_input + "\n")
    print("Data successfully appended")

    print("\nFinal content of the file:")
    with open("output.txt", "r") as file:
        for line in file:
            print(line.strip())

except Exception as e:
    print(f"An error occurred: {e}")