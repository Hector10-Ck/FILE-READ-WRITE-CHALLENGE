# file_challenge.py
# 🖋️ File Read & Write Challenge + 🧪 Error Handling Lab

def modify_content(text):
    """Modify the text (e.g., convert to uppercase)."""
    return text.upper()  # You can change this to any modification you like

def main():
    filename = input("Enter the filename to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as file:
            content = file.read()
            print("✅ File read successfully!")

        # Modify the content
        modified_content = modify_content(content)

        # Create a new output filename
        new_filename = "modified_" + filename

        # Write the modified content to a new file
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)
            print(f"📝 Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: File not found! Please check the name and try again.")
    except PermissionError:
        print("🚫 Error: Permission denied! You can't read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
