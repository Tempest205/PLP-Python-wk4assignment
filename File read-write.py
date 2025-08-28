def modify_content(content, choice):
    """
    Modify the content based on user's choice.
    """
    if choice == "1":
        return content.upper()
    elif choice == "2":
        return content.lower()
    elif choice == "3":
        # Add line numbers
        lines = content.splitlines()
        numbered = [f"{i+1}: {line}" for i, line in enumerate(lines)]
        return "\n".join(numbered)
    else:
        return content  # No modification


def main():
    # Ask user for the input filename
    filename = input("Enter the filename to read: ")

    try:
        # Try to read the file
        with open("notes.txt", "r") as f:
          content = f.read()


        # Ask the user how they want to modify the content
        print("\nChoose how to modify the file content:")
        print("1 - Convert to UPPERCASE")
        print("2 - Convert to lowercase")
        print("3 - Add line numbers")
        print("4 - No modification")

        choice = input("Enter your choice (1-4): ")

        # Modify the content
        modified_content = modify_content(content, choice)

        # Write to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"\n Modified content written to {new_filename}")

    except FileNotFoundError:
        print(f" Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f" Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
