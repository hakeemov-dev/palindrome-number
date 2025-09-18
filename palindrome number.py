#Created on Thu Sep 18 09:59:44 2025
#@author: hakeemov-dev

son= int(input ("Enter number:\n>>>"))
asl_son=son
teskari=0
while son>0:
    o_r=son%10
    teskari=teskari*10+o_r
    son=son//10
    
if teskari==asl_son:
    print("Palindrome")
else:
    print("not Palindrome")