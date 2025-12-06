import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('test.csv')

print(df.dropna(subset=['mileage', 'price']), '\n')

all_cars = df.sort_values("price", ascending=False).head(5)
print("Top 5 most expensive cars - \n", all_cars, '\n')

avg = df.groupby("year")["price"].mean()
print("Average price by year - \n", avg, '\n')

plt.figure(figsize=(10, 6))
plt.scatter(df["year"], df["price"])
plt.title("Price distribution by year")
plt.xlabel("Year")
plt.ylabel("Price")
plt.grid(True)
plt.show()


# SELECT * FROM cars
# WHERE year >= 2018 AND price > (SELECT AVG(price) FROM cars);