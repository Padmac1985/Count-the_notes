
#Write a program to calculate the number of notes in the given amount?

dollar_amount = 515

note100 = dollar_amount // 100

dollar_amount = dollar_amount % 100

note5 = dollar_amount // 5

dollar_amount = dollar_amount % 5

print("Number of $100 bills: ", note100)
print("Number of $5 bills: ", note5)

