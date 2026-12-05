# Stock Exchange Management System
**Subject:** Informatics Practices (Class XII)
**Submitted by:** yashvardhan chahar | **Roll No.:** 40 | **School:** st.clare's sen. sec. school
 **Session:** 2026-27

---

## 1. About the Project

This project is a menu-driven Python program that stores and analyses stock market data for a small set of companies. It reads company details from a CSV file, uses **Pandas** to calculate and summarise the data, and uses **Matplotlib** to draw graphs.

The program works like a small stock exchange information system. The user picks an option from a menu and the program displays the result, such as company details, price changes, market summary or a chart.

> **Note:** All company prices and trading volumes are **fictional sample data** created for learning. They are not real NSE or BSE prices.

---

## 2. Objectives

1. To understand the basic concept of a stock exchange.
2. To store data in a CSV file and read it into a Pandas DataFrame.
3. To analyse data using Pandas (calculated columns, aggregation, grouping, sorting).
4. To search and display records.
5. To present data visually using Matplotlib.
6. To write a structured program using functions, loops and conditions.

---

## 3. Files in the Project

| File | Purpose |
|------|---------|
| `stock_data.csv` | Stores the data of 10 companies |
| `stock_exchange.py` | The complete Python program |

Both files must be in the same folder, and the program must be run from that folder.

### Structure of the CSV file

| Column | Meaning |
|--------|---------|
| Company | Full name of the company |
| Symbol | Short trading symbol |
| Sector | Business sector (IT, Banking, etc.) |
| Opening_Price | Price at the start of the day |
| Closing_Price | Price at the end of the day |
| Volume | Number of shares traded |

Two extra columns are calculated by the program:

- `Price_Change = Closing_Price - Opening_Price`
- `Percentage_Change = (Price_Change / Opening_Price) x 100`

---

## 4. Libraries Used

| Library | Use in this project |
|---------|---------------------|
| **Pandas** | Reading the CSV, DataFrame operations, filtering, `groupby`, `nlargest`, `nsmallest` |
| **Matplotlib (pyplot)** | Bar graph, line graph, histogram and pie chart |

---

## 5. Menu Options and What Each One Does

| No. | Option | What it does |
|-----|--------|--------------|
| 1 | Stock Exchange Information | Shows basic information about the project and exchanges (NSE, BSE) |
| 2 | Display All Companies | Prints the full DataFrame |
| 3 | Search a Company | Finds a company by name or symbol (not case sensitive) |
| 4 | Stock Price Details | Shows opening price, closing price, price change and percentage change |
| 5 | Market Summary | Total companies, average opening and closing price, total volume, highest and lowest closing price |
| 6 | Highest Stock Price | Company with the highest closing price |
| 7 | Lowest Stock Price | Company with the lowest closing price |
| 8 | Bar Graph | Closing price of every company |
| 9 | Line Graph | Opening price vs closing price for every company |
| 10 | Histogram | Distribution of closing prices |
| 11 | Sector Pie Chart | Share of companies in each sector |
| 12 | Top and Bottom Performers | 3 best and 3 weakest companies by percentage change |
| 13 | Sector Analysis | Number of companies, average closing price and total volume per sector |
| 14 | Exit | Ends the program |

---

## 6. How the Program Works

1. The CSV file is read into a DataFrame with `pd.read_csv("stock_data.csv")`.
2. The `Price_Change` and `Percentage_Change` columns are added using column arithmetic.
3. `main_menu()` runs inside a `while True` loop and shows the options.
4. The user's choice is checked with `if / elif / else`, and the matching function is called.
5. Choosing 14 uses `break` to leave the loop and end the program. An invalid choice shows an error message and the menu appears again.

### Key Pandas techniques used

| Technique | Where it is used |
|-----------|------------------|
| `pd.read_csv()` | Loading the data |
| Arithmetic on columns | Price change and percentage change |
| Boolean filtering with `str.contains()` | Searching a company |
| `mean()`, `sum()`, `max()`, `min()`, `len()` | Market summary |
| `idxmax()`, `idxmin()` with `loc` | Highest and lowest stock |
| `nlargest()`, `nsmallest()` | Top and bottom performers |
| `groupby()` with `agg()` | Sector analysis |
| `value_counts()` | Pie chart data |

### Key Matplotlib techniques used

| Graph | Function | Purpose |
|-------|----------|---------|
| Bar graph | `plt.bar()` | Compare closing prices across companies |
| Line graph | `plt.plot()` | Compare opening and closing prices |
| Histogram | `plt.hist()` | See how closing prices are spread |
| Pie chart | `plt.pie()` | Show sector-wise share of companies |

Every graph uses a title, axis labels and `plt.show()`.

---

## 7. Sample Results (from the program)

**Market Summary (Option 5)**

| Item | Value |
|------|-------|
| Total Companies | 10 |
| Average Opening Price | 1475.0 |
| Average Closing Price | 1522.0 |
| Total Trading Volume | 347000 |
| Highest Closing Price | 3600 |
| Lowest Closing Price | 470 |

**Other findings**

- Highest stock price: **Tata Consultancy Services (TCS)**, closing at 3600.
- Lowest stock price: **ITC Limited**, closing at 470.
- Best performer by percentage: **Tata Motors**, up 6.25%.
- **Bharti Airtel** is the only company whose price fell (-1.54%).
- The IT sector has the most companies (3) and the highest total volume (98000).

---

## 8. How to Run the Program

1. Put `stock_data.csv` and `stock_exchange.py` in one folder.
2. Install the libraries:
   ```
   python3 -m pip install pandas matplotlib
   ```
3. Open a terminal in the project folder and run:
   ```
   python3 stock_exchange.py
   ```
4. Type a number from 1 to 14 and press Enter. Close a graph window to return to the menu.

---

## 9. Conclusion

The project shows how Python can be used to manage and analyse tabular data. It covers CSV file handling, data analysis with Pandas and data visualisation with Matplotlib, together with functions, loops and conditional statements. Because the program is menu-driven, it is easy to use and can be extended with more companies or new features.

---

