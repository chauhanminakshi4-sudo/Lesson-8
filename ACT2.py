#Method 1
string = input("Please enter your own String : ")

string2 = ('')
for i in string:
    string2 = i + string2

print("\nThe Original String = ", string)
print("The Reversed String = ", string2) 

#Method 2
a = input("Enter a string :")
print(a[::-1])