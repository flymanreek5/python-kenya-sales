import csv

with open("data/kenya_retail_sales.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)   # a list of dictionaries, one per order


#Q1: How many orders are in the dataset?
print("Total orders:", len(rows)) # len() returns the number of items in a list.

#Q2: Print the column names (the keys of the first row).
print("Column names:", list(rows[0].keys())) #rows is a list of dictionaries, so we can access the first dictionary and get its keys. 
                                            #[0] picks the first row.keys() returns the keys of the dictionary, and list() converts the keys to a list for printing.

# Q3: How many UNIQUE counties appear in the data?
unique_counties = set()

for row in rows:
    unique_counties.add(row["county"]) #add() adds an item to a set. Sets automatically handle duplicates, so we only get unique counties.

print("Unique counties:", len(unique_counties))
print("Counties:", unique_counties) #this prints the unique counties as a set.

# Q4: List all the distinct product categories.

categories = []
for row in rows:
    if row["category"] not in categories:
        categories.append(row["category"])
print("Distinct product categories:",categories)

# Q5: What is the TOTAL REVENUE (sum of quantity * unit_price) for all orders?
total_revenue = 0
for row in rows:
    quantity = int(row["quantity"])  # Convert quantity to integer
    unit_price = float(row["unit_price"])  # Convert unit_price to float
    total_revenue += quantity * unit_price  # Calculate revenue for the order and add to total


#Q6: What is the AVERAGE order value?
average_order_value = total_revenue / len(rows) if rows else 0  # Else 0 avoids division by zero if there are no rows
print("Average order value:", average_order_value)


# Q7: How many orders were paid with M-Pesa?
mpesa_orders = 0
for row in rows:
    if row["payment_method"] == "M-Pesa":
        mpesa_orders += 1               # This counts the number of orders paid with M-Pesa by checking the payment_method field in each row and incrementing the counter if it matches "M-Pesa".
print("Orders paid with M-Pesa:", mpesa_orders)

# Q8: How many orders had a quantity of 5 or more?
larger_orders = 0
for row in rows:
    if int(row["quantity"]) >= 5:  # Convert quantity to integer for comparison
        larger_orders += 1
print("Orders with quantity 5 or more:", larger_orders)

# Q9: What is the most expensive single order (by total value), and who made it?
most_expensive_order = 0
for row in rows:
    quantity = int(row["quantity"])
    unit_price = float(row["unit_price"])
    order_value = quantity * unit_price
    if order_value > most_expensive_order:
        most_expensive_order = order_value
        customer_name = row["customer_name"]  # Store the customer name for the most expensive order
print("Most expensive order value:", most_expensive_order, "by", customer_name)


# Q10: Count the number of orders PER COUNTY. (Hint: use a dictionary.)
orders_per_county = {}
for row in rows:
    county = row["county"]
    if county in orders_per_county:
        orders_per_county[county] += 1  # Increment the count for the county if it already exists in the dictionary
    else:
        orders_per_county[county] = 1   # Initialize the count for the county if it doesn't exist in the dictionary

print("Orders per county:", orders_per_county)


# Q11: Count the number of orders PER PAYMENT METHOD.
orders_per_payment_method = {}
for row in rows:
    payment_method = row["payment_method"]
    if payment_method in orders_per_payment_method:
        orders_per_payment_method[payment_method] += 1  # Increment the count for the payment method if it already exists in the dictionary
    else:
        orders_per_payment_method[payment_method] = 1   # Initialize the count for the payment method if it doesn't exist in the dictionary

print("Orders per payment method:", orders_per_payment_method)

# Q12: What is the TOTAL REVENUE PER CATEGORY?
revenue_per_category = {}
for row in rows:
    category = row["category"]
    quantity = int(row["quantity"])
    unit_price = float(row["unit_price"])
    order_value = quantity * unit_price
    if category in revenue_per_category:
        revenue_per_category[category] += order_value  # Add the order value to the existing total for the category
    else:
        revenue_per_category[category] = order_value   # Initialize the total for the category with the order value

print("Total revenue per category:", revenue_per_category)

## Q13: Which PRODUCT was sold the most times (by number of orders)?
product_sold_most = {}
for row in rows:
    product = row["product"]
    if product in product_sold_most:
        product_sold_most[product] += 1  # Increment the count for the product if it already exists in the dictionary
    else:
        product_sold_most[product] = 1   # Initialize the count for the product if it doesn't exist in the dictionary

top_product= ""
top_count = 0
for product in product_sold_most:
    if product_sold_most[product] > top_count:
        top_count = product_sold_most[product]
        top_product = product

print("Product sold the most times:", top_product, "with", top_count, "orders")


# Q14: Write a function revenue_for_category(rows, category) that returns the total revenue for any category. Test it with "Groceries".
def revenue_for_category(rows, category):
    total_revenue = 0
    for row in rows:
        if row["category"] == category:
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            total_revenue += quantity * unit_price
    return total_revenue

print("Total revenue for Groceries:", revenue_for_category(rows, "Groceries"))


# Q15: Count the number of orders PER MONTH (use the 'YYYY-MM' part of order_date). Which month had the most orders?
orders_per_month = {}
for row in rows:
    month = row["order_date"][:7]  # Extract the 'YYYY-MM' part of the order_date
    if month in orders_per_month:
        orders_per_month[month] += 1  # Increment the count for the month if it already exists in the dictionary
    else:
        orders_per_month[month] = 1   # Initialize the count for the month if it doesn't exist in the dictionary

# finding the month with the most orders
top_month = ""
top_count = 0
for month in orders_per_month:
    if orders_per_month[month] > top_count:
        top_count = orders_per_month[month]
        top_month = month

print("Orders per month:", orders_per_month)
print("Month with the most orders:", top_month, "with", top_count, "orders")


