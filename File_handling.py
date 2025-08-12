#We will first create a file named demofile.txt
with open("demofile.txt", "a") as f:
  f.write("This is our first file for the week 3 assignement on reading and writing files\n")
  
#Now let's add some content into our file

with open("demofile.txt", "a") as f:
    f.write("Python language is an interesting one.\n")
    f.write("With consistency and practise you can build very complex applications eventually.\n")
    
#Let's ask user for a file name and handle the input with a try-except block

filename = input("Enter the filename: ")

try:
    with open(filename, 'r') as file:
        content = file.read()
        print("File content:\n", content)
except FileNotFoundError:
    print(f"The file '{filename}' does not exist.")
except Exception as e:
    print(f"Error: {e}")

