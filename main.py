dictionary = {'name':4,'codingal':8,'shreyansh':2,'pizza':5,'food':5}
num = 0
f = int(input("Enter the frequency: "))
for key in dictionary:
    if dictionary[key] == f:
        num+=1
print(f"the word with {5} frequency been repeted {num} times")
