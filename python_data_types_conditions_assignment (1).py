## ============================================================
## PYTHON BASICS ASSIGNMENT
## DATA TYPES + CONDITIONAL STATEMENTS
## ============================================================
##
## Student Worksheet
##
## Instructions:
## 1. Complete every question using Python code.
## 2. Write your code below each question.
## 3. Run your program and check your output.
## 4. Use meaningful variable names.
## 5. Do not use loops or functions in this assignment.
## 6. Focus only on the topics covered in the previous lessons.
##
## ============================================================
## PART A - INTEGER (int)
## ============================================================
##
## Q1. Create four integer variables for age, number of courses,
##     number of students, and number of completed projects.
##     Print each value and its data type.
age = 25
courses = 4
students = 120
projects = 8
print(age)
print(courses)
print(students)
print(projects)
print(type(age))
print(type(courses))
print(type(students))
print(type(projects))

##
## Q2. A store sold 150 units on Monday, 180 units on Tuesday,
##     and 220 units on Wednesday.
##     Store these values as integers and calculate the total units sold.
monday_sales=150
tuesday_sales=180
wednesday_sales=220
total_units=(monday_sales+tuesday_sales+wednesday_sales)
print(total_units)
##
## Q3. A company has 500 products in stock and sells 175 products.
##     Calculate how many products are left.
product_in_stock=500
product_sold=175
remaining_stock=(product_in_stock-product_sold)
print(remaining_stock)
       
## ============================================================
## PART B - FLOAT (float)
## ============================================================
##
## Q4. Create float variables for product price, discount,
##     average rating, and temperature.
##     Print each value and its data type.
product_price=50.0
discount=0.6
average_rating=35.5
temperature=40.2
print(product_price)
print(discount)
print(average_rating)
print(temperature)
print(type(product_price))
print(type(discount))
print(type(average_rating))
print(type(temperature))
##
## Q5. A product costs 250.50 and the company sells 4 units.
##     Calculate the total sales amount.
product=250.50
sales=4
total_sales=(product*sales)
print(total_sales)
##
## Q6. A student scored 425 marks out of 500.
##     Calculate the percentage using float values.
marks_scored=425
total_marks=500
percentage=(marks_scored/total_marks*100.0)
print(percentage)
##
## ============================================================
## PART C - STRING (str)
## ============================================================
##
## Q7. Create string variables for customer name, city,
##     product name, and order status.
##     Print each value and its data type.
customer_name="pravz"
city="hyd"
product_name="iphone"
order_status="delivered"
print(customer_name)
print(city)
print(product_name)
print(order_status)
print(type(customer_name))
print(type(city))
print(type(product_name))
print(type(order_status))
##
## Q8. Store the text "python data analytics" in a variable.
##     Print it in uppercase, lowercase, and capitalized form.
text="python data analytics"
print(text.upper())
print(text.lower())
print(text.capitalize())
##
## Q9. Store a customer name with extra spaces before and after it.
##     Remove the extra spaces using a suitable string method.
customer_name="     chinna     "
print(customer_name.strip())
##
## Q10. Create two string variables containing a first name and
##      last name. Combine them to create a full name.
first_name="singaram"
last_name="pravalika"
full_name=first_name+" "+last_name
print(full_name)
##
## ============================================================
## PART D - BOOLEAN (bool)
## ============================================================
##
## Q11. Create two boolean variables:
##      one representing whether a customer is active and
##      one representing whether an order is delivered.
##      Print their values and data types.
customer_active=True
customer_notactive=False
order_delivered=True
order_notdelivered=False
print(customer_active)
print(customer_notactive)
print(order_delivered)
print(order_notdelivered)
print(type(customer_active))
print(type(customer_notactive))
print(type(order_delivered))
print(type(order_notdelivered))


##
## Q12. Create a variable containing a sales amount of 15000.
##      Create a boolean variable that checks whether the sales
##      amount is greater than 10000.
sales=15000
target=10000
target_achieved=sales>target
print(target_achieved)
##
## Q13. Create a boolean expression that checks whether
##      a student's marks are greater than or equal to 40.
##      Print the result.
total_marks=100
student_marks=80
marks_got=student_marks>=40
print(marks_got)


##
## ============================================================
## PART E - LIST (list)
## ============================================================
##
## Q14. Create a list containing the daily sales:
##      120, 150, 180, 200, 175.
##      Print the list and its data type.
daily_sales=[120, 150, 180, 200, 175]
print(daily_sales)
print(type(daily_sales))
##
## Q15. From the sales list, access and print the first element,
##      the last element, and the third element using indexing.
daily_sales=[120, 150, 180, 200, 175]
print(daily_sales[1])
print(daily_sales[4])
print(daily_sales[3])


##
## Q16. Create a list of five product names.
##      Add one more product using append().
product=["laptop","iphone","mixer","fridge","tv"]
product.append("watches")
print(product)

##
## Q17. Create a list of five customer names.
##      Remove one customer using remove().
customer_names=["vams","vali","rohini","chinna","pravz"]
customer_names.remove("pravz")
print(customer_names)
##
## Q18. Create a list of five prices.
##      Update the second price with a new value.
price=[1500,1400,1300,1200,1100]
price[2]=1350
print(price)
##
## Q19. Create a list of monthly sales values.
##      Use slicing to display only the first three values.
sales=[1100,1200,1300,1400,1500]
print(sales[:3])
##
## Q20. Create a list of numbers and calculate its length,
##      total using sum(), highest value using max(),
##      lowest value using min(), and average value.
numbers=[10,20,30,40,50]
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
average=sum(numbers)/len(numbers)
print(average)
##
## ============================================================
## PART F - TUPLE (tuple)
## ============================================================
##
## Q21. Create a tuple containing the four quarters:
##      Q1, Q2, Q3, and Q4.
##      Print the tuple and its data type.
quarters=("q1","q2","q3","q4")
print(quarters)
print(type(quarters))
##
## Q22. Access and print the first and last elements of the tuple
##      using indexing.
months=("jan","feb","mar")
print(months[0])
print(months[2])
##
## Q23. Create a tuple containing repeated values.
##      Use count() to find how many times a particular value appears.
a=(45,66,35,66,42,66)
print(a.count(66))
##
## Q24. Create a tuple containing several product categories.
##      Use index() to find the position of one category.
products=("rice","wheat","salt","sugar","pulses")
print(products.index("salt"))
##
## Q25. Try to change one value inside a tuple.
##      Observe what happens and explain the result in a comment.
months=("jan","feb","mar")
#this will produce an error:
#months[0]="january"
#because tuple is immutable.
##
## ============================================================
## PART G - SET (set)
## ============================================================
##
## Q26. Create a set containing customer city names with
##      some duplicate city names.
##      Print the set and observe what happens to duplicates.
cities={"hyderabad","warangal","odisha","delhi","odisha"}
print(cities)
#duplicate values are removed automatically.



##
## Q27. Create a set of product categories and add a new category
##      using add().
product={"apple","banana","jackfruit","grapes"}
product.add("promagranate")
print(product)
##
## Q28. Create a set of customer IDs and remove one ID using remove().
customer_IDs={1001,1002,1003,1004,1005,1006}
customer_IDs.remove(1006)
print(customer_IDs)
##
## Q29. Create two sets of customer IDs:
##      customers from January and customers from February.
##      Find the customers who appear in both months using intersection().
customers_jan={1001,1002,1003,1004}
customers_feb={1004,1005,1003,1006}
common_customers=customers_jan.intersection(customers_feb)
print(common_customers)

##
## Q30. Using the same two sets, find all unique customers
##      using union().
customers_jan={1001,1002,1003,1004}
customers_feb={1004,1005,1003,1006}
all_customers=customers_jan.union(customers_feb)
print(all_customers)
##
## Q31. Using the same two sets, find customers who were present
##      in January but not in February using difference().
customers_jan={1001,1002,1003,1004}
customers_feb={1004,1005,1003,1006}
lost_customers=customers_jan.difference(customers_feb)
print(lost_customers)

##
## Q32. Create a list containing duplicate values.
##      Convert the list into a set and observe the result.
number=[10,20,10,30,20,40]
print("original list:",number)
my_set=set(number)
print("after converting into set:",my_set)
##
## ============================================================
## PART H - DICTIONARY (dict)
## ============================================================
##
## Q33. Create a dictionary containing information about a product:
##      product name, price, category, and stock quantity.
##      Print the dictionary and its data type.
product={"product_name":"apple","price":"50","category":"delivered","stock_quantity":500}
print(product["product_name"])
print(product["price"])
print(product["category"])
print(product["stock_quantity"])
print(type(product))
##
## Q34. Access and print the product name and price
##      from the dictionary.
product={"product_name":"apple","price":"50","category":"delivered","stock_quantity":500}
print(product["product_name"])
print(product["price"])
##
## Q35. Add a new key called "brand" to the product dictionary.
product={"product_name":"apple","price":"50","category":"delivered","stock_quantity":500}
product["brand"]="apple"
print(product)

##
## Q36. Update the stock quantity in the product dictionary.
product={"product_name":"apple","price":"50","category":"delivered","stock_quantity":500}
product["stock_quantity"]=600
print(product)
##
## Q37. Remove one key-value pair from the dictionary using pop().
product={"product_name":"apple","price":"50","category":"delivered","stock_quantity":500}
product.pop("price")
print(product)
##
## Q38. Print the keys, values, and items of the dictionary
##      using keys(), values(), and items().
customer={"name":"pravz","age":20,"city":"hyd"}
print(customer.keys())
print(customer.values())
print(customer.items())

##
## Q39. Create a list containing three dictionaries.
##      Each dictionary should represent one product with
##      a product name and price.
##      Access the product name and price from one dictionary.
product=[
    
    {"name":"TV","price":50000},
    {"name":"gas","price":40000},
    {"name":"fridge","price":60000},
    
]
print("product_name:",product[1]["name"])
print("product_price:",product[0]["price"])

##
## ============================================================
## PART I - CONDITIONAL STATEMENTS
## ============================================================
##
## Q40. Create a variable called sales.
##      If sales are greater than 10000, print a suitable message.
##
## Q41. Create a variable containing a student's marks.
##      Use if-else to print whether the student passed or failed.
##      Consider 40 as the passing mark.
##
## Q42. Create a variable called sales.
##      Use if-else to check whether the sales target of 50000
##      was achieved.
##
## Q43. Create a variable called marks.
##      Use if-elif-else to classify the result as:
##      "Excellent", "Good", "Average", or "Needs Improvement".
##
## Q44. Create a variable called order_status.
##      If the status is "Delivered", print a suitable message.
##      Otherwise, print a different message.
##
## Q45. Create a variable called age.
##      Use a condition to check whether the person is
##      18 or older.
##
## ============================================================
## PART J - COMPARISON AND LOGICAL OPERATORS
## ============================================================
##
## Q46. Create two numbers and check whether the first number
##      is greater than the second number.


##
## Q47. Create two numbers and check whether they are equal
##      using ==.
##
## Q48. Create a sales variable and a target variable.
##      Use the and operator to check whether sales are greater
##      than 10000 AND the target is greater than 10000.
##
## Q49. Create two boolean conditions:
##      one for a customer being active and one for an order
##      being delivered.
##      Use the and operator to check whether both are true.
##
## Q50. Create two conditions related to sales.
##      Use the or operator to check whether at least one
##      condition is true.
##
## Q51. Create a boolean variable called is_active.
##      Use the not operator to reverse its value.
##
## ============================================================
## PART K - NESTED IF
## ============================================================
##
## Q52. Create variables for marks and attendance.
##      First check whether the student passed the marks requirement.
##      Inside that condition, check whether attendance is at least 75.
##      Print a suitable result for each situation.
##
## Q53. Create variables for sales and customer type.
##      First check whether sales are above 10000.
##      Inside that condition, check whether the customer is
##      "Premium" and print a suitable message.
##
## ============================================================
## PART L - MINI DATA ANALYTICS CHALLENGES
## ============================================================
##
## Q54. A store has daily sales:
##      12000, 15000, 18000, 9000, 22000.
##      Store the values in a list.
##      Find the total sales, highest sales, lowest sales,
##      number of sales values, and average sales.
daily_sales=[12000, 15000, 18000, 9000, 22000.]
print(max(daily_sales))
print(min(daily_sales))
print(sum(daily_sales))
print(len(daily_sales))
average_sales=sum(daily_sales)/len(daily_sales)
print(average_sales)
##
## Q55. A company has two sets of customer IDs:
##      January customers and February customers.
##      Find the common customers, all unique customers,
##      and customers who appeared only in January.
customer_jan={100,200,900,400,600}
customer_feb={600,200,800,900,400}
common_customers=customer_jan.intersection(customer_feb)
unique_customers=customer_jan.union(customer_feb)
lost_customers=customer_jan.difference(customer_feb)
print(common_customers)
print(unique_customers)
print(lost_customers)
##
## Q56. Create a dictionary for a student containing:
##      name, age, marks, and passed.
##      Use a conditional statement to decide whether
##      the student passed based on marks.
student={"name":"roini","age":25,"marks":55,"passed":"pass"}
##
## Q57. Create a dictionary for a product containing:
##      product name, price, stock, and category.
##      Use conditional statements to check whether the product
##      is expensive and whether it is in stock.
##
## ============================================================
## FINAL CHALLENGE
## ============================================================
##
## Q58. Create a small student performance record using
##      appropriate Python data types.
##      Include:
##      - student name
##      - age
##      - marks
##      - subjects
##      - pass/fail status
##      - a tuple of four quarter results
##      - a set of completed subjects
##      - a dictionary containing the student's basic information
##
##      Then use conditional statements to classify the student's
##      performance as Excellent, Good, Average, or Needs Improvement.
##
## ============================================================
## BONUS QUESTION
## ============================================================
##
## Q59. Create your own small data analytics example using
##      at least five of the eight Python data types covered
##      in this course.
##      Use at least one conditional statement to make a decision
##      about the data.
##
## ============================================================
## END OF ASSIGNMENT
## ============================================================
