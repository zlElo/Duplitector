# Written by zlElo @ GitHub

import hashlib
from files import find_files
from collections import defaultdict
import os

class Scanner:
    def __init__(self):
        pass

    def scan_now(self, directory, algo):
        all_files = find_files(directory)
        print('\nAll files found...')
        hashes = self.hasher(all_files, algo)
        print('Hashed every file, comparison following...')
        self.duplis = self.compare(all_files, hashes)
        print('Processing done\n')

        if not self.duplis == []:
            filepath = self.writer(self.duplis)
            print(f'To ensure a good overview, all duplicates were wrote to this txt file: {filepath}')
            return True
        else:
            print("Gratulations, in this directory are no duplicates!")
            return False

    def hasher(self, all_files_list, algo):
        hashes = []
        if all_files_list != []:
            for file in all_files_list:
                hash_func = hashlib.new(algo)
                with open(file, 'rb') as file:
                    while chunk := file.read(8192):
                        hash_func.update(chunk)
                    hashes.append(hash_func.hexdigest())
            return hashes
        else:
            print("No files in given directory, EXIT")
            exit

    def compare(self, all_files, hashes):
        duplis_indizes = []
        duplis = []
        stepper = []

        index_dict = defaultdict(list)
        for i, item in enumerate(hashes):
            index_dict[item].append(i)

        for indices in index_dict.values():
            if len(indices) > 1:
                duplis_indizes.append(indices)

        for e in duplis_indizes:
            for f in e:
                stepper.append(all_files[f])
            duplis.append(stepper)

        return duplis

    def writer(self, duplicates):
        path = "duplis/duplis.txt"
        if not os.path.exists("duplis"):
            os.makedirs("duplis")

        textfile = open(path, "w")
        for i in duplicates:
            for e in i:
                textfile.write(f'{e}\n')
            textfile.write('\n')
        textfile.close

        return path

    def delit(self):
        filelist = self.duplis

        if self.duplis != []:
            for i in filelist:
                for e in range(len(i)-1):
                    i == i.sort()
                    os.remove(i[e-1])
        else:
            print("No scanning done at this moment, please start a task before deleting! EXIT")
            exit