import sys
from validator import validate_html

args = sys.argv

if not len(args) == 2:
    print("Expected one argument!")
    sys.exit(1)

path = args[-1]
if not path.lower().endswith(".html"):
    print("Enter a valid html file path!")
    sys.exit(1)
   
try:
    with open(path, mode="r", encoding="utf-8") as file:
        content = file.read()
except OSError:
    print("File can't be opened or read!")
    sys.exit(1)
except UnicodeDecodeError:
    print('File contains invalid utf-8!')
    sys.exit(1)
except ValueError:
    print("Invalid file.path!")
    sys.exit(1)

validated = validate_html(content)
if validated:
    print("Valid HTML under the assignment rules")
    sys.exit(0)
else:
    sys.exit(1)