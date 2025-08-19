def process_file(input_filename, output_filename):
    try:
        # Open input file and read contents
        file = open(input_filename, 'r')
        content = file.read()
        file.close()

        # Modify content
        changed_content = content.upper()

        # Write to output file
        file = open(output_filename, 'w')
        file.write(changed_content)

        print(f"Success! The file '{output_filename} has been created.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist. Please check the filename and try again.")
    except IOError:
        print(f"Error: Could not read the file '{input_filename}' or write to '{output_filename}'. Please check file permissions.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def main():
    input_filename = input("Enter the input filename: ")
    output_filename = 'output.txt'
    process_file(input_filename, output_filename)

if __name__ == "__main__":
    main()
