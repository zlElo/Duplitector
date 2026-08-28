# Written by zlElo @ GitHub

import os

files = []

def find_files(directory):
    for entry in os.listdir(path=directory):
        full_path = os.path.join(directory, entry)
        if os.path.isdir(full_path):
            find_files(full_path)
        else:
            files.append(full_path)
    
    return files