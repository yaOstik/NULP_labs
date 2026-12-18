
import pandas as pd
sweets_prices = {
"Ferrero Rocher": 150,
"Lindt Excellence": 120,
"Raffaello": 130,
"KitKat": 25,
"M&M's": 40,
"Snickers": 20,
"Milka": 35,
"Twix": 22,
"Toblerone": 80,
"Skittles": 30,
"Kinder Chocolate": 45,
"Mars": 20,
"Hershey's": 60,
"Bounty": 22,
"Nestlé Aero": 50
}
#Task_1
sweets = pd.Series(sweets_prices, dtype="float")
print(f"Task_1 {sweets}")

#Task_2
sweets=sweets*1.1
print(F'Task_2 {sweets}')

#Task_3
mask = (sweets>=20) & (sweets<=70)
sweets.loc[mask] = sweets.loc[mask]*1.2
print(f'Task_3 {sweets}')

#Task_4
print(f'Task_4 Old {sweets.loc[["Snickers"]]}')
sweets.loc[["Snickers"]] += 100
print(f'Task_4 Updated {sweets.loc[["Snickers"]]}')

#Task_5
top_7=sweets.nlargest(7)
print(f'Task_5 {top_7}')

#Task_6
monday_sale = pd.Series(data = [2, 4, 13, 7, 9]
,index = ["Ferrero Rocher", "Snickers", "Nestlé Aero",
"Raffaello", "Toblerone"])
tuesday_sale = pd.Series(data = [12, 3, 5, 17]
,index = ["Hershey's", "Snickers", "Ferrero Rocher", "Raffaello"])
monday_sale=monday_sale.reindex(top_7.index,fill_value=0)
tuesday_sale=tuesday_sale.reindex(top_7.index,fill_value=0)
sale = monday_sale + tuesday_sale
print(f'Task_6 {monday_sale}')
print(f'Task_6 {tuesday_sale}')
print(f'Task_6 {sale}')

#Task_7
income = sale*top_7
total_income = income.sum()
print(f'Task_7 {income}')
print(f'Task_7 {total_income}')


