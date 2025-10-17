cement_bags = int(input("How many cement bags? "))
price_per_bag = float(input("price per bag (₹)? "))
total = cement_bags * price_per_bag
print("Total cost: ₹", total)
bricks = int(input("How many bricks? "))
price_per_brick = float(input("price per brick (₹)? "))
print("Grand total: ₹", int(total + bricks * price_per_brick))
