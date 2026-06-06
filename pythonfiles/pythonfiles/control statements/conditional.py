buying_cost=1.2
selling_cost=1.5
if selling_cost > buying_cost:
    #print("Profit earned: ", selling_cost - buying_cost)
    #print("Profit earned: " + str(selling_cost - buying_cost))
    print(f"Profit earned: {selling_cost - buying_cost}")
elif selling_cost < buying_cost:
    print("Loss incurred: ", buying_cost - selling_cost)
else:
    print("No profit, no loss.")
 