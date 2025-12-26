with open('sample.txt', 'r') as f:
    print(f.read())




"""
Absolutely! Here's a complete set of Python file operation examples for each mode:

🔹 'r' – Read Mode
Reads the contents of an existing file. File must exist.

python
Copy
Edit
# file: read_example.py
with open("example.txt", "r") as f:
    print(f.read())
📌 If example.txt does not exist → FileNotFoundError

🔹 'w' – Write Mode
Creates a new file or overwrites an existing one.

python
Copy
Edit
# file: write_example.py
with open("example.txt", "w") as f:
    f.write("This will overwrite any existing content.\n")
📌 If the file doesn't exist, it's created.

🔹 'a' – Append Mode
Adds data to the end of file without deleting existing content.

python
Copy
Edit
# file: append_example.py
with open("example.txt", "a") as f:
    f.write("This line is appended.\n")
📌 If the file doesn't exist, it will be created.

🔹 'x' – Exclusive Creation
Creates a new file. Fails if the file already exists.

python
Copy
Edit
# file: exclusive_create_example.py
with open("new_file.txt", "x") as f:
    f.write("This file was created using 'x' mode.")
📌 If new_file.txt already exists → FileExistsError

🔹 'b' – Binary Mode
Used for reading or writing binary files (e.g., images, PDFs).

python
Copy
Edit
# Writing binary
with open("binary_file.bin", "wb") as f:
    f.write(b"\x41\x42\x43")  # ABC in binary

# Reading binary
with open("binary_file.bin", "rb") as f:
    data = f.read()
    print(data)  # Output: b'ABC'
🔹 't' – Text Mode
This is the default mode. It reads/writes strings (not bytes).

python
Copy
Edit
with open("text_file.txt", "w") as f:
    f.write("Text mode is the default.\n")

with open("text_file.txt", "r") as f:
    print(f.read())
✅ t is optional: 'rt' == 'r', 'wt' == 'w'

🧪 Bonus: Combine Modes
Mode	Meaning
'rb'	Read binary
'wb'	Write binary
'rt'	Read text
'wt'	Write text
'a+'	Append + Read
'r+'	Read and write (file must exist)
'w+'	Write and read (truncates file)

Example:

python
Copy
Edit
with open("example.txt", "r+") as f:
    content = f.read()
    f.write("\nNew content")
Let me know if you want to test any of these with command-line inputs or file uploads!
"""





#combined operations


#rb -- read binary
#wb - write binary
#r+--read and write
#a+---append and read