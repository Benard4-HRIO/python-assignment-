def main():
    filename = input("Enter the filename to open: ")

    try:
        # Read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (make it uppercase)
        modified = content.upper()

        # Write to a new file
        with open("output.txt", "w") as f:
            f.write(modified)

        print("File has been read, modified, and written to 'output.txt'")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    main()
