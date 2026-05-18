import argparse
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def parse_email(file_name):

    try:
        with open(file_name, "r") as file:

            content = file.readlines()

        print("\nEmail Summary")
        print("-------------------")

        for line in content:

            if line.startswith("From:"):
                print(line.strip())

            elif line.startswith("Subject:"):
                print(line.strip())

        print("\nBody Preview:")

        body = content[-3:]

        for line in body:
            print(line.strip())

        logging.info("Email parsed successfully.")
 
    except Exception as error:
       print("Error:", error)
       logging.error(error)

parser = argparse.ArgumentParser(description="Email Parser")

parser.add_argument("file", help="Enter email text file")

args = parser.parse_args()

parse_email(args.file)