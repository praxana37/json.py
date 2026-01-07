from a2controller import *

ud = updateData(rno:=1004, {"m1":41, "m2": 38.5})
print(ud)

ud = updateData(rno:=4001, {"m1":0, "m2": 0})
print(ud)

'''
Updated 1004 data 
True

4001 data not found
False
'''