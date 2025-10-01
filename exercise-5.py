row1 = ["☑️","☑️","☑️"]
row2 = ["☑️","☑️","☑️"]
row3 = ["☑️","☑️","☑️"]

map = [row1,row2,row3]
print(f"{row1}\n{row2}\n{row3}")
position = input("where do you want the treasure? ")

split =list(position)

first_num = int(split[0])
second_num = int(split[1])

map[first_num - 1][second_num - 1] = "❌"
print(f"{row1}\n{row2}\n{row3}")