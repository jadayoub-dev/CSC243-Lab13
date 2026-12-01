# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 19:29:16 2026

@author: Jad.ayoub
"""

def main():
    sold = {}
    kinds = {}
    count = 0
    try:
        with open('snacks.txt', 'r') as file:
            line = file.readline().rstrip('\n')
            while line != '':
                line = line.split(',')
                name = line[0]
                snack = line[1]
                try:
                    amount = int(line[2])
                except ValueError:
                    line = file.readline().rstrip('\n')
                    continue
                count += 1
                if name not in sold:
                    sold[name] = amount
                if snack in kinds:
                    kinds[snack].append(name)
                else:
                    kinds[snack] = [name]
                line = file.readline().rstrip('\n')
            print(count)
            print('Sold:', sold)
            print('Kinds:', kinds)
            l = [kinds[i] for i in kinds if i == 'chips']
            print(len(l[0]))
            
    except FileNotFoundError:
        print("File not found.")
    newfile = open('big.txt', 'w')
    for i in sold:
        if sold[i] >= 3:
            newfile.write(str(i) + '\n')
    newfile.close()
main()

        
    