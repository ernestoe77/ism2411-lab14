# Module 14: Lab 14 -- Clean a Messy Sales CSV
# Author: Ernesto Espinosa

# Reflection Self - Assesment Questions

#1. Of the three cleaning decisions, drop, fill, or flag; fill feels the most ambiguous to me because it calls for investigating values that does not exist on the raw data.
# Additional information that I would want before making that call on real data would be data collection context and the type of pattern the values are in because I would want to know how the data was recorded and if the values are randomly scattered in the dataset or are they in specific places.


#2. If someone who didn't know the dataset read my script, they would understand why I made each decision because I did not just comment what I did or restate the code. 
# I wrote comments that explained what I did and why I did it. 


#3. After running describe(), the most important thing I noticed about the dataset that I did not expect when I first loaded it washow big the maximum quantity sold was.
# It was 9,999 in comparison to the median of only 3. This was very different to what I expected or at least sought normal. THe values just seemed very unrealistic.








import pandas as pd

# Exercise 1
print("--- Exercise 1 ---")

df = pd.read_csv("data/messy_sales.csv")
df.info()

print("Missing values per column:")
print(df.isnull().sum())

print("Percentage of missing values:")
print((df.isnull().mean() * 100).round(2))

# Data Quality Issue Comments
#1. The customer id has 362 missing values which is about 7.54% and this makes it harder to identify some of the customers.
#2. The quantity sold has 94 missing values which is about 1.96%, which alos means that some orders are missing information about the quantities.
#3. The order data has inconsistant date formats that need to be converted or fixed which are invalid.  

# Exercise 2
print("--- Exercise 2 ---")

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())



# Exercise 3
print("--- Exercise 3 ---")

print("Shape before cleaning:", df.shape)

# Drop rows missing order_id or order_date because they are important for being able to track other orders and identify them.

# They're identifiers of the orders.

df = df.dropna(subset=["order_id", "order_date"])

# I filled the missing numerical values with the column mean because it allowed me to keep the rows instead of taking them away.
# The mean values help show an estimate of the missing numeric information.

df["unit_price"] = pd.to_numeric(df["unit_price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False), errors="coerce")

df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")

numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

print("Shape after cleaning:", df.shape)

print("Missing values after cleaning")
print(df.isnull().sum())



# Exercise 4
print("--- Exercise 4 ---")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Dates converted to NaT:", df["order_date"].isna().sum())

df["unit_price"] = (df["unit_price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float))

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("Updated data types:")
print(df.dtypes)



# Exercise 5
print("--- Exercise 5 ---")


print("Number of duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)



# Exercise 6
print("--- Exercise 6 ---")

print(df.describe())

# Suspicious statistics
#1. The maximum quantity sold is unrealistic because 9,999 would not be a normal order.
# This is a placeholder rather than a real customer purchase.
#2. The minimum revenue can be negative, and this could look a little off but the actual data is coming from refunds and returns. It looks suspicious but it's not.
#3. The mean revenue is about 440 while the median is about 145. This shows that there is a large difference between them.
# This can emphasize that big value orders increase the average revenue. 

df = df[df["quantity_sold"] != 9999]

print("Shape after removing placeholder quantities:", df.shape)



# Exercise 7
print("--- Exercise 7 ---")

df.to_csv("data/clean_sales.csv", index=False)
print("Cleaned data saved to data/clean_sales.csv")

df_check = pd.read_csv("data/clean_sales.csv")
print("Information after reloading without parse_dates")
df_check.info()

df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("Information after reloading with parse_dates:")
df_check.info()

print("Final dataset shape:", df_check.shape)
