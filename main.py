string=input("enter a word:")
ch=input("enter a character:")
counter=0
i=0
while i<len(string):
    if (string[i]==ch):
        counter=counter+1
    i=i+1
print(f"the total number of times {ch} has occured in {string} are {counter}")