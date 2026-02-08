#take input of a word
string=input("Give me a word: ")
#take input of a charcter
char=input("Give me a character: ")
i=0
count=0 
#loop to find occuruence of char
while ( i<len(string)): 
    if (string[i]==char):
        count=count+1
    i=i+1
print("The character",char,"was counted",count,"times")