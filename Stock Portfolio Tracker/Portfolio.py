def create_portfolio():
    """Prompts the user to dynamically build their stock portfolio."""
    print("="*35)
    print("   STOCK PORTFOLIO TRACKER")
    print("="*35)
    
    portfolio = {}
    
    while True:
        ticker = input("\nEnter the stock ticker (or type 'done' to finish): ").strip().upper()
        if ticker == 'DONE':
            break
            
        try:
            price = float(input(f"Enter the current price per share for {ticker}: $"))
            quantity = float(input(f"Enter the number of shares you own for {ticker}: "))
            
            portfolio[ticker] = {'price': price, 'quantity': quantity}
        except ValueError:
            print("Invalid input. Please enter numerical values for the price and quantity.")
            
    return portfolio

def calculate_and_save(portfolio):
    """Calculates total investment and exports the result to a text file."""
    if not portfolio:
        print("\nNo stocks were entered. Exiting program.")
        return

    total_investment = 0
    report_lines = ["\n" + "-"*35, "      PORTFOLIO SUMMARY", "-"*35]
    
    for ticker, data in portfolio.items():
        asset_value = data['price'] * data['quantity']
        total_investment += asset_value
        
        line = f"{ticker}: {data['quantity']} shares @ ${data['price']:.2f} = ${asset_value:.2f}"
        report_lines.append(line)
        print(line)
        
    summary_line = f"\nTOTAL INVESTMENT VALUE: ${total_investment:.2f}"
    report_lines.append(summary_line)
    print(summary_line)
    
    filename = "portfolio_summary.txt"
    try:
        with open(filename, "w") as file:
            file.write("\n".join(report_lines))
        print(f"\n Success! Your portfolio summary has been saved to '{filename}'.")
    except Exception as e:
        print(f"\n An error occurred while saving the file: {e}")

if __name__ == "__main__":
    user_portfolio = create_portfolio()
    
    calculate_and_save(user_portfolio)