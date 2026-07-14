# Daaraz found that their top electronic gadget buyer's are ram, shyam, sita, hari. Cosmetic buyers are hari, sita, gita, rita. Top grocery buyer's are ram, hari, gita and rabi. Find:

gadget_buyer = {'ram', 'shyam', 'sita', 'hari'}
cosmetic_buyer = {'hari', 'sita', 'gita', 'rita'}
grocery_buyer = {'ram', 'hari', 'gita', 'rabi'}

# Customers are top buyers of all electronics, cosmetics and groceries
common_buyer = gadget_buyer & cosmetic_buyer & grocery_buyer
print(f"Top buyers of all electronics, cosmetics and groceries are: {common_buyer}")

# Customers who are top buyer of single category only
single_category = (gadget_buyer - cosmetic_buyer - grocery_buyer) | (cosmetic_buyer - gadget_buyer - grocery_buyer) | (grocery_buyer - cosmetic_buyer - gadget_buyer)
print(f"Top buyers of single category are: {single_category}")

# Customers who are top buyers of exactly two categories
two_category = ((gadget_buyer & cosmetic_buyer) | (gadget_buyer & grocery_buyer) |(cosmetic_buyer & grocery_buyer)) - (gadget_buyer & grocery_buyer & cosmetic_buyer)
print(f"Customers who are top buyers of exactly two categories are: {two_category}")

# All unique customers who are top buyers of at least one category
unique_customer = gadget_buyer | cosmetic_buyer | grocery_buyer
print(f"Customers who are top buyers of at least one category is: {unique_customer}")

# Customers who are top buyers of electronics but not cosmetics
top_buyers_electronics = gadget_buyer - cosmetic_buyer
print(f"Customers who are top buyers of electronics but not cosmetics are: {top_buyers_electronics}")