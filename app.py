# AMAK Technologies
# AI Business Assistant - First Prototype

def analyze_sales(sales):
    if not sales:
        print("No sales data available.")
        return

    total_sales = sum(sales)
    average_sales = total_sales / len(sales)
    highest_sale = max(sales)
    lowest_sale = min(sales)

    print("\n" + "=" * 35)
    print("       AMAK BUSINESS ANALYTICS")
    print("=" * 35)

    print(f"Total Sales:   ${total_sales:,.2f}")
    print(f"Average Sale:  ${average_sales:,.2f}")
    print(f"Highest Sale:  ${highest_sale:,.2f}")
    print(f"Lowest Sale:   ${lowest_sale:,.2f}")

    print("=" * 35)


# Sample data for testing
# These are illustrative values, not real business data.

sales_data = [1200, 2500, 1800, 3200, 2100]

analyze_sales(sales_data)
