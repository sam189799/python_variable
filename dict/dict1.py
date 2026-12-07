#dictionary creation
stock_prices={"company":"qrst",
              "prices":124,
              "branch":"ece"  
                  }
type(stock_prices)
print(stock_prices)

#update in dict value
stock_prices["prices"]=125

#add new element in dict
stock_prices["city"] = "Jaipur"
print(stock_prices)

#print dict
print(stock_prices)

#print dict value
print(stock_prices.values())

#print item
print(stock_prices.items())

#print key
print(stock_prices.keys())

#convert dict into list
list2=list(stock_prices)
list1= list(stock_prices.values())
print(list1)
print(list2)

#all key value clear
stock_prices.clear()
print(stock_prices)