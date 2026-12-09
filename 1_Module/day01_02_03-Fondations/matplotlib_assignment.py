import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [12000, 15000, 14000, 18000, 22000, 25000]

products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
product_sales = [50000, 10000, 15000, 30000]

study_hours = [1, 2, 3, 4, 5, 6, 7]
scores = [35, 40, 50, 60, 68, 80, 92]

employee_salaries = [22000, 25000, 25000, 28000, 30000,32000, 35000, 35000, 40000, 45000]

plt.plot(months, revenue, label="Revenue")
plt.title("Monthly Revenue")
plt.xlabel("Months")
plt.ylabel("Revenue")
plt.grid(True)
plt.legend()
plt.show()

plt.bar(products, product_sales)
plt.title("Product sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

plt.scatter(study_hours, scores)
plt.title('Study hours vs Scores')
plt.xlabel("Study Hours")
plt.ylabel('Scores')
plt.show()

plt.hist(employee_salaries, bins=5, edgecolor="black")
plt.title("Employee Salaries")
plt.xlabel('Salaries')
plt.ylabel("Frequency")
plt.show()

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(months, revenue)
axes[0].set_title("Products")
axes[0].set_xlabel("Months")
axes[0].set_ylabel("Revenue")


axes[1].bar(products, product_sales)
axes[1].set_title('Product Revenue')
axes[1].set_xlabel('Products')
axes[1].set_ylabel('Sales')

plt.tight_layout()
plt.show()