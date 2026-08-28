# Written by zlElo @ GitHub

from scanner import Scanner

# initialise
scan = Scanner()

# start
print("Welcome to duplitector")
directory = input("Please enter a path to your directory you want to scan: ")
print("\nFollowing hash algorithms are supported: (1) SHA256  (2) MD5  (3) SHA1")
algo_number = input("Enter the number of what you want to use: ")

# categorize answer
if str(algo_number) == "1":
    algo = "sha256"
if str(algo_number) == "2":
    algo = "md5"
if str(algo_number) == "3":
    algo = "sha1"

# run scan with given dir
files_to_delete = scan.scan_now(directory, algo)
if files_to_delete:
    deletequ = input('Do you want to delete all duplicates? One file remains. (y/n): ')
    if deletequ:
        scan.delit()
        print("Process done")