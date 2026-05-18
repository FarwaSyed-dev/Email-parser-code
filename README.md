
# Email Parser

A Python code that extracts basic info from a plain text email file.

# What It Does
 Reads a `.txt` file containing an email
 Extracts and prints lines starting with `From:` and `Subject:`
 Prints the last 3 lines as a body preview
 Logs success and errors to `app.log`

# Requirements
 Python 3.14
 No external libraries. Uses only built in modules: `argparse`, `logging`

## How to Run
Open a terminal in the project folder and run:
 
    python email_parser.py email.txt

# Output
Terminal: Prints From, Subject, and a 3-line body preview
app.log: Logs when parsing succeeds or fails
