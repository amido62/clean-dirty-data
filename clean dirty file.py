import pandas as pd
dirty_products=pd.read_csv("dirty_products.csv")

print(f"first 5 rows :\n{dirty_products.head()}")

print(f"\nsize of the table : {dirty_products.shape}")

print(f"\nthe types of data are:\n{dirty_products.dtypes}")



print(f"\nnumber of empty value in whole data {dirty_products.isnull().sum()}")

print(50*"=")#space
#price_coloumn
null_price=dirty_products["price"].isnull()

print(f"\nnumber of empty in price column :{(null_price==True).sum()}")
print(f"\nname of product that has null price {dirty_products.loc[null_price,"product_name"]}")
price_null_index=dirty_products.loc[null_price].index.tolist()

print(f"index of null price: {price_null_index}")

print(50*"=")#space

#quantity_coloumn
null_quantity=dirty_products["quantity"].isnull()
print(f"\nnumber of empty in quantity column :{(null_quantity==True).sum()}")

print(f"\nname of product that has null quantity {dirty_products.loc[null_quantity,"product_name"]}")

quantity_null_index=dirty_products.loc[null_quantity].index.tolist()

print(f"index of null quantity: {quantity_null_index}")
print(50*"=")#space

print(f"rows with null values:\n{dirty_products.loc[dirty_products.isnull().any(axis=1)]}")

print(50*"=")#space

print(f"show if rows have duplicated values or no {dirty_products.duplicated()}\n")

print(f"number duplicated {dirty_products.duplicated().sum()}\n")
print(f"rows that have duplicated values:\n{dirty_products.loc[dirty_products.duplicated()]}\n")

#make a new dataframe without duplicates
clean_product = dirty_products.drop_duplicates().copy()
print(clean_product)
print(clean_product.shape)

print(50*"=")#space

#make a new dataframe with delete null
products_without_nulls=clean_product.dropna().copy()
print(products_without_nulls)

#make a new dataframe with filling the null
temp=clean_product.copy()
##calculate mean of price
print(50*"=")#space
positive_prices=(temp["price"] >= 0)
price_mean=(temp.loc[positive_prices,"price"]).mean()
print(price_mean)
##calculate mean of quantity
print(50*"=")#space
positive_quantity=(temp["quantity"] >= 0)
quantity_mean=(temp.loc[positive_quantity,"quantity"]).mean()
print(quantity_mean)
#before filling the null
print(clean_product)
print(50*"=")#space
#fill null 
clean_product["price"]=clean_product["price"].fillna(price_mean)
clean_product["quantity"]=clean_product["quantity"].fillna(quantity_mean)
print(clean_product)
print(50*"=")#space

#remove negative values
negative_rows = (clean_product["price"] < 0) | (clean_product["quantity"] < 0)
final_clean_products = clean_product.loc[~negative_rows].copy()
print(final_clean_products)
final_clean_products=final_clean_products.reset_index(drop=True)
print(50*"=")#space
print(final_clean_products)
#Tests
print(50*"=")#space
print("Tests:\nnumber of nulls:")
print(final_clean_products.isnull().sum())
print("number of duplicates: ")
print(final_clean_products.duplicated().sum())

negative_prices=final_clean_products["price"] < 0

print(f"number of negative values in price{(final_clean_products.loc[negative_prices,"price"]).sum()}")
negative_quantity=final_clean_products["quantity"] < 0
print(f"number of negative values in quantity{(final_clean_products.loc[negative_quantity,"quantity"]).sum()}")

final_clean_products.to_csv("final_clean_products.csv")

