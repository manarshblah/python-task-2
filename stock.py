import csv

portfolio = {
    "APPL" : 180,
    "TSLA" : 250,
    "ANDROID" : 300,
    "NOKIA": 900,
    "DELL" : 340,
    "HP" : 230,
    }

def main():
    name = input("What's the name ?").upper()
    quantity = int(input("Enter the Quantity you want : "))
    result = calc(name, quantity)
    print("The result is : ", result)
    create_file(name, quantity, result)

def calc(name, quantity):
    result = portfolio.get(name, 0) * quantity
    return result

def create_file(name, quantity, result):
    price = portfolio.get(name, 0)
    with open("portfolio.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock Name", "Price", "Quantity", "Total"])  # رؤوس الأعمدة
        writer.writerow([name, price, quantity, result])

        
main()