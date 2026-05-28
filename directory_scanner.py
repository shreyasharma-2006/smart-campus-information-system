import os

def scan_directory(path):

    try:

        if not os.path.exists(path):
            raise FileNotFoundError

        for root, dirs, files in os.walk(path):

            print(root)

            for file in files:
                print("   ", file)

    except FileNotFoundError:
        print("Invalid directory")