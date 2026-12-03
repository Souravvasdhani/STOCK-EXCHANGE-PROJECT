import os
import pandas as pd
import matplotlib.pyplot as plt

# Reading CSV file (works from any location)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "stock_data.csv"))

# Calculating price change
df["Price_Change"] = df["Closing_Price"] - df["Opening_Price"]
df["Percentage_Change"] = ((df["Price_Change"] / df["Opening_Price"]) * 100).round(2)


def exchange_info():
    print("\n====================================")
    print("       STOCK EXCHANGE INFORMATION")
    print("====================================")
    print("Project: Stock Exchange Management")
    print("Stock Exchanges: NSE and BSE")
    print("Country: India")
    print("Purpose: Educational Stock Data Analysis")
    print("Note: All data is fictional sample data")
    print("====================================")


def display_stocks():
    print("\n========== ALL COMPANY DETAILS ==========")
    print(df.to_string(index=False))


def search_company():
    name = input("\nEnter Company Name or Symbol: ")
    result = df[
        (df["Company"].str.contains(name, case=False, na=False, regex=False)) |
        (df["Symbol"].str.contains(name, case=False, na=False, regex=False))
    ]
    if len(result) > 0:
        print("\nCompany Found:")
        print(result.to_string(index=False))
    else:
        print("\nCompany Not Found!")


def price_details():
    print("\n========== STOCK PRICE DETAILS ==========")
    print(df[["Company", "Opening_Price", "Closing_Price",
              "Price_Change", "Percentage_Change"]].to_string(index=False))


def market_summary():
    print("\n========== MARKET SUMMARY ==========")
    print("Total Companies:", len(df))
    print("Average Opening Price:", round(df["Opening_Price"].mean(), 2))
    print("Average Closing Price:", round(df["Closing_Price"].mean(), 2))
    print("Total Trading Volume:", df["Volume"].sum())
    print("Highest Closing Price:", df["Closing_Price"].max())
    print("Lowest Closing Price:", df["Closing_Price"].min())


def highest_stock():
    result = df.loc[df["Closing_Price"].idxmax()]
    print("\n========== HIGHEST STOCK PRICE ==========")
    print("Company:", result["Company"])
    print("Symbol:", result["Symbol"])
    print("Closing Price:", result["Closing_Price"])


def lowest_stock():
    result = df.loc[df["Closing_Price"].idxmin()]
    print("\n========== LOWEST STOCK PRICE ==========")
    print("Company:", result["Company"])
    print("Symbol:", result["Symbol"])
    print("Closing Price:", result["Closing_Price"])


def bar_graph():
    plt.figure(figsize=(11, 6))
    plt.bar(df["Company"], df["Closing_Price"])
    plt.title("Company-wise Closing Stock Prices")
    plt.xlabel("Companies")
    plt.ylabel("Closing Price")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def line_graph():
    plt.figure(figsize=(10, 5))
    plt.plot(df["Symbol"], df["Opening_Price"], marker="o", label="Opening")
    plt.plot(df["Symbol"], df["Closing_Price"], marker="s", label="Closing")
    plt.title("Opening vs Closing Price")
    plt.xlabel("Company Symbol")
    plt.ylabel("Price")
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.show()


def histogram():
    plt.figure(figsize=(8, 5))
    plt.hist(df["Closing_Price"], bins=5, edgecolor="black")
    plt.title("Distribution of Closing Stock Prices")
    plt.xlabel("Closing Price")
    plt.ylabel("Number of Companies")
    plt.tight_layout()
    plt.show()


def sector_pie_chart():
    sector_count = df["Sector"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(sector_count, labels=sector_count.index,
            autopct="%1.1f%%", startangle=90)
    plt.title("Company Distribution by Sector")
    plt.show()


def gainers_losers():
    print("\n========== TOP GAINERS ==========")
    print(df.nlargest(3, "Percentage_Change")[["Company", "Percentage_Change"]].to_string(index=False))
    print("\n========== TOP LOSERS ==========")
    print(df.nsmallest(3, "Percentage_Change")[["Company", "Percentage_Change"]].to_string(index=False))


def sector_analysis():
    print("\n========== SECTOR-WISE ANALYSIS ==========")
    result = df.groupby("Sector").agg(
        Companies=("Company", "count"),
        Avg_Closing=("Closing_Price", "mean"),
        Total_Volume=("Volume", "sum")
    ).round(2)
    print(result)


def main_menu():
    while True:
        print("\n==========================================")
        print("       STOCK EXCHANGE MANAGEMENT")
        print("==========================================")
        print("1. Stock Exchange Information")
        print("2. Display All Companies")
        print("3. Search a Company")
        print("4. Stock Price Details")
        print("5. Market Summary")
        print("6. Highest Stock Price")
        print("7. Lowest Stock Price")
        print("8. Bar Graph")
        print("9. Line Graph")
        print("10. Histogram")
        print("11. Sector Pie Chart")
        print("12. Top Gainers and Losers")
        print("13. Sector Analysis")
        print("14. Exit")
        print("==========================================")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            exchange_info()
        elif choice == "2":
            display_stocks()
        elif choice == "3":
            search_company()
        elif choice == "4":
            price_details()
        elif choice == "5":
            market_summary()
        elif choice == "6":
            highest_stock()
        elif choice == "7":
            lowest_stock()
        elif choice == "8":
            bar_graph()
        elif choice == "9":
            line_graph()
        elif choice == "10":
            histogram()
        elif choice == "11":
            sector_pie_chart()
        elif choice == "12":
            gainers_losers()
        elif choice == "13":
            sector_analysis()
        elif choice == "14":
            print("\nThank You for Using Stock Exchange Management!")
            break
        else:
            print("\nInvalid Choice! Please Try Again.")


main_menu()
