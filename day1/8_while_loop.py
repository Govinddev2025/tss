#for while loop practice
i = 0
while i < 5:
    print(i)
    i += 1

print("while loop with break #################################################################")
i = 0
while i < 5:
    print(i)
    if i == 3:
        break
    i += 1

print("while loop with continue #################################################################")
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)

print ("while loop with else #################################################################")
i = 0
while i < 5:
    print(i)
    i += 1
else:
    print("Loop completed without break")

print("while loop with break and else #################################################################")
i = 0
while i < 5:
    print(i)
    if i == 3:
        break
    i += 1
else:
    print("Loop completed without break")

print("while loop with list #################################################################")
my_list = [1, 2, 3, 4, 5]
i = 0
while i < len(my_list):
    print(my_list[i])
    i += 1
    