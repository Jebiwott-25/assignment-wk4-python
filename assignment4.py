def process_file(input_filename, output_filename):
    try:
        with open(input_filename, "r") as infile:
            content = infile.read()
        modified_content = content.upper()

        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Success! '{input_filename}' was processed and saved as '{output_filename}'")

    except FileNotFoundError:
        print("❌ Error: The input file was not found. Please check the filename.")
    except PermissionError:
        print("❌ Error: You don’t have permission to access this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Main program
if __name__ == "__main__":
    print("📝 File Handling + Error Handling Program")

    input_filename = input("Enter the name of the input file: ")
    output_filename = input("Enter the name for the output file: ")

    process_file(input_filename, output_filename)

