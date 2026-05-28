x = float(input(" Please Enter the Actual Product Price: "))
y = float(input(" Please Enter the Sales Amount: "))
if (y > x):
    amount = y - x
    print("Total Profit = {0}".format(amount))
else:
    print("No profit")