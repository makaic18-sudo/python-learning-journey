number = 3234
number1 = 3424
number2 = 12
number3 = 55
if number1 > number2:#
    print("Done")
elif number2 < number1:
    print("Complete")
else:
    print("Failed")

if number2 == number3:
    print("Done")
if number3 < number2:
    print("Complete")
else:
    print("Failed")

if number <= number3:
    print("Done")
if number2 == number2:
   print("Complete")
else:
    print("Fails")
demo_string = "we are learning Python"
if "we       " in demo_string:
    print("we are pesent")
else:
    print("not present")
demo_strings = "We are learning"
if demo_strings:
   print("String is empty")
else:
   print("String is not empty")
demo = "We are here right"
if "We" in demo:
    print("Done")
elif "ar" in demo:
    print("Correct")
else:
    print("Wrong")
demos = "We are the best"
if "We" in demos or "ar" in demos:
    print("This is correct")
else:
    print("This is incorrect")
dune = "Hey everyone we are here"#
if "eve" in dune or "here" in dune:
    print("Correct")
else:
    print("Wrong")
varia = "Dont do this please"
if "do" in varia and "dfsfs" in varia:
    print("Done")
else:
    print("Not done")
ali = "Here we go again"
if "Her" in ali and "so" in ali:
    print("Correct")
elif "sada" in ali or "fsdfsd" in ali:
    print("Done")
else:
    print("All wrong")#
ali_lists = ["Ali", "Babar", "Junaid", "Khan"]
if "Virat" in ali_lists:
    print("Correct")
else:
    print("Wrong")
john = 65645
khan = 5646546
print("Correct") if john > khan else print("This is correct")
length = input("Enter the number:")
breadth = input("Enter another number:")
print(type(length))
if length.digit() == int and breadth.digit() == int:
    if length == breadth:
        print("It is square")
    else:
        print("It is not a square")
else:
    print("Wrong please enter an integer")
for item in ["ali", 55, 66]:
    print(item)
for variable in [34, 56, "John"]:
    print(variable)
ali = "Khan"
for item in range(10, 33, 55):
    print(ali)
khan = "ali"
for variable in range(10, 44, 55):
    print(variable)
junu = "Babar"
for char in junu:
    if char == "ali":
        print("ali is present")
for key, value in demo_dict.items():
    if type(value) == dict:
    for key2, value2 in value.items():
    print(key)
    continue
    print(f'{key} and {value}')