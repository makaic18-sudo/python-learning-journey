a = "alikhan"
for char in a:
    if a == "u":
        print("u is present")
        break
    else:
        print(f"{char} is not present")
    print("checking next character")
else:
    print("It is not present")
name_list = ["ali", 4, 65, 66]
for char in name_list:
    if char in a:
        print(f"It is present {name_list}")