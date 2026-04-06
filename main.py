# write your code here
import csv
import sqlite3
from pathlib import Path

def main():
    print("Welcome to the Investor Program!\n")
    file_path = Path("investor.db")
    if not file_path.exists():
        companies = companies_read()
        finance = finance_read()
        create_db(companies, finance)
    main_menu()

def main_menu():
    while True:
        print("""MAIN MENU
0 Exit
1 CRUD operations
2 Show top ten companies by criteria
Enter an option:""")
        choice_main = input()
        if choice_main == "0":
            print("Have a nice day!")
            break
        elif choice_main == "1":
            crud_menu()
        elif choice_main == "2":
            top_menu()
        else:
            print("Invalid option!\n")
def crud_menu():
    while True:
        print("""CRUD MENU
0 Back
1 Create a company
2 Read a company
3 Update a company
4 Delete a company
5 List all companies

Enter an option:""")
        choice_crud = input()
        if choice_crud == "0":
            break
        if choice_crud == "1":
            create_company()
            break
        elif choice_crud == "2":
            read_company()
            break
        elif choice_crud == "3":
            update_company()
            break
        elif choice_crud == "4":
            delete_company()
            break
        elif choice_crud == "5":
            list_company()
            break
        else:
            print("Invalid option!\n")
def top_menu():
    while True:
        print("""TOP TEN MENU
0 Back
1 List by ND/EBITDA
2 List by ROE
3 List by ROA

Enter an option:""")
        choice_top = input()
        if choice_top == "0":
            break
        elif choice_top == "1":
            list_nd()
            break
        elif choice_top == "2":
            list_roe()
            break
        elif choice_top == "3":
            list_roa()
            break
        else:
            print("Invalid option!")
            break

def create_company():
    print("Enter ticker (in the format 'MOON'):")
    ticker = input()
    print("Enter company (in the format 'Moon Corp'):")
    name = input()
    print("Enter industries (in the format 'Technology'):")
    sector = input()
    print("Enter ebitda (in the format '987654321'):")
    ebitda = int(input())
    print("Enter sales (in the format '987654321'):")
    sales = int(input())
    print("Enter net profit (in the format '987654321'):")
    net_profit = int(input())
    print("Enter market price (in the format '987654321'):")
    market_price = int(input())
    print("Enter net debt (in the format '987654321'):")
    net_debt = int(input())
    print("Enter assets (in the format '987654321'):")
    assets = int(input())
    print("Enter equity (in the format '987654321'):")
    equity = int(input())
    print("Enter cash equivalents (in the format '987654321'):")
    cash_equivalents = int(input())
    print("Enter liabilities (in the format '987654321'):")
    liabilities = int(input())
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    cursor.execute("""INSERT INTO companies(ticker, name, sector) VALUES(?, ?, ?)""", (ticker, name, sector))
    cursor.execute("""INSERT INTO financial(ticker, ebitda, sales, net_profit, market_price,
        net_debt, assets, equity, cash_equivalents, liabilities) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", (ticker, ebitda, sales, net_profit, market_price,
        net_debt, assets, equity, cash_equivalents, liabilities))
    con.commit()
    cursor.close()
    con.close()
    print("Company created successfully!")

def read_company():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    print("Enter company name:")
    name = input()
    cursor.execute("""SELECT ticker, name FROM companies WHERE name LIKE (?)""", (f"%{name}%",))
    all_rows = cursor.fetchall()
    if not all_rows:
        print("Company not found!")
        return ""
    for index, row in enumerate(all_rows):
        print(index, row[1])
    print("Enter company number:")
    number = int(input())
    ticker_req = all_rows[number][0]
    cursor.execute("""SELECT ebitda, sales, net_profit, market_price,
        net_debt, assets, equity, liabilities FROM financial WHERE ticker LIKE (?)""", (ticker_req,))
    company_row = cursor.fetchone()
    ebitda = company_row[0]
    sales = company_row[1]
    net_profit = company_row[2]
    market_price = company_row[3]
    net_debt = company_row[4]
    assets = company_row[5]
    equity = company_row[6]
    liabilities = company_row[7]
    print(all_rows[number][0], all_rows[number][1])
    print("P/E =", round(market_price / net_profit, 2))
    print("P/S =", round(market_price / sales, 2))
    print("P/B =", round(market_price / assets, 2))
    print("ND/EBITDA =", round(net_debt / ebitda, 2) if ebitda != None else None)
    print("ROE =", round(net_profit / equity, 2))
    print("ROA =", round(net_profit / assets, 2))
    print("L/A =", round(liabilities / assets, 2))

    cursor.close()
    con.close()

def update_company():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    print("Enter company name:")
    name = input()
    cursor.execute("""SELECT ticker, name FROM companies WHERE name LIKE (?)""", (f"%{name}%",))
    all_rows = cursor.fetchall()
    if not all_rows:
        print("Company not found!")
        return ""
    for index, row in enumerate(all_rows):
        print(index, row[1])
    print("Enter company number:")
    number = int(input())
    ticker_req = all_rows[number][0]
    print("Enter ebitda (in the format '987654321'):")
    ebitda = int(input())
    print("Enter sales (in the format '987654321'):")
    sales = int(input())
    print("Enter net profit (in the format '987654321'):")
    net_profit = int(input())
    print("Enter market price (in the format '987654321'):")
    market_price = int(input())
    print("Enter net debt (in the format '987654321'):")
    net_debt = int(input())
    print("Enter assets (in the format '987654321'):")
    assets = int(input())
    print("Enter equity (in the format '987654321'):")
    equity = int(input())
    print("Enter cash equivalents (in the format '987654321'):")
    cash_equivalents = int(input())
    print("Enter liabilities (in the format '987654321'):")
    liabilities = int(input())
    cursor.execute("""UPDATE financial SET ebitda = ?, sales = ?, net_profit = ?, market_price = ?,
            net_debt = ?, assets = ?, equity = ?, cash_equivalents = ?, liabilities = ? WHERE ticker LIKE (?)""", (ebitda, sales, net_profit, market_price,
        net_debt, assets, equity, cash_equivalents, liabilities, ticker_req))
    con.commit()
    cursor.close()
    con.close()
    print("Company updated successfully!\n")

def delete_company():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    print("Enter company name:")
    name = input()
    cursor.execute("""SELECT ticker, name FROM companies WHERE name LIKE (?)""", (f"%{name}%",))
    all_rows = cursor.fetchall()
    if not all_rows:
        print("Company not found!")
        return ""
    for index, row in enumerate(all_rows):
        print(index, row[1])
    print("Enter company number:")
    number = int(input())
    ticker_req = all_rows[number][0]
    cursor.execute("""DELETE FROM companies WHERE ticker LIKE (?)""", (ticker_req,))
    cursor.execute("""DELETE FROM financial WHERE ticker LIKE (?)""", (ticker_req,))
    con.commit()
    cursor.close()
    con.close()
    print("Company deleted successfully!\n")

def list_company():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    print("COMPANY LIST")
    cursor.execute("""SELECT ticker, name, sector FROM companies ORDER BY ticker ASC""")
    all_rows = cursor.fetchall()
    for row in all_rows:
        print(row[0], row[1], row[2])
    cursor.close()
    con.close()

def companies_read():
    with open("test/companies.csv", newline='') as csv_companies:
        file_reader = csv.reader(csv_companies, delimiter=",")
        next(file_reader)# Create a reader object
        return [
            [value if value != '' else None for value in row]
            for row in file_reader]

def finance_read():
    with open("test/financial.csv", newline='') as csv_finance:
        file_reader = csv.reader(csv_finance, delimiter=",")
        next(file_reader)# Create a reader object
        return [
            [value if value != '' else None for value in row]
            for row in file_reader]

def create_db(companies, finance):
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS companies(
        ticker TEXT PRIMARY_KEY,
        name TEXT,
        sector TEXT
        );""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS financial(
            ticker TEXT,
            ebitda Float,
            sales Float,
            net_profit Float,
            market_price Float,
            net_debt Float,
            assets Float,
            equity Float,
            cash_equivalents Float,
            liabilities Float
            );""")
    cursor.execute("DELETE FROM companies")
    cursor.execute("DELETE FROM financial")
    cursor.executemany("INSERT INTO companies VALUES (?,?,?)", companies)
    cursor.executemany("INSERT INTO financial VALUES (?,?,?,?,?,?,?,?,?,?)", finance)
    con.commit()
    cursor.close()
    con.close()
    # print("Database created successfully!")

def list_nd():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    cursor.execute("""SELECT ticker, net_debt, ebitda FROM financial ORDER BY net_debt/ebitda DESC""")
    all_rows = cursor.fetchall()
    print("TICKER ND/EBITDA")
    for row in all_rows[:10]:
        print(row[0], round(row[1] / row[2], 2) if row[2] != None else None)
    cursor.close()
    con.close()
def list_roe():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    cursor.execute("""SELECT ticker, net_profit, equity FROM financial ORDER BY net_profit/equity DESC""")
    all_rows = cursor.fetchall()
    print("TICKER ROE")
    for row in all_rows[:10]:
        print(row[0], round(row[1] / row[2], 2) if row[2] != None else None)
    cursor.close()
    con.close()
def list_roa():
    con = sqlite3.connect('investor.db')
    cursor = con.cursor()
    cursor.execute("""SELECT ticker, net_profit, assets FROM financial ORDER BY net_profit/assets DESC""")
    all_rows = cursor.fetchall()
    print("TICKER ROA")
    for row in all_rows[:10]:
        print(row[0], round(row[1] / row[2], 2) if row[2] != None else None)
    cursor.close()
    con.close()
if __name__ == '__main__':
    main()