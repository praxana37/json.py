from a2controller import *

while True:
    rno = int(input('Enter Roll no: '))
    sname = input('Enter Student Name: ')
    m1 = float(input('Enter Mark-1: '))
    m2 = float(input('Enter Mark-2: '))

    if createData({"rno": rno, "sname": sname, "m1": m1, "m2": m2}):

        print('Inserted data')

    if input('Do you want add another data [Y]es[N]o:').upper() != 'Y':
        break

'''
Enter Roll no.: 1002
Enter Student Name: x3
Enter Mark-1: 43
Enter Mark-2: 36.5
Inserted data
Do you want add another data [Y]es[N]o:
'''