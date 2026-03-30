# LOAN EMI CALCULATOR

def calculate_emi(principal, annual_rate, tenure_years):
    
    monthly_rate = annual_rate / (12 * 100)
    months = tenure_years * 12

    if monthly_rate != 0:
        emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / \
              ((1 + monthly_rate) ** months - 1)
    else:
        emi = principal / months

    return emi


def main():
    print("========== Loan EMI Calculator ==========")

    try:
        principal = float(input("Enter Principal Amount (₹): "))
        annual_rate = float(input("Enter Annual Interest Rate (%): "))
        tenure_years = float(input("Enter Loan Tenure (years): "))

        emi = calculate_emi(principal, annual_rate, tenure_years)

        print("\n===== EMI Details =====")
        print(f"Principal Amount : ₹{principal:,.2f}")
        print(f"Interest Rate    : {annual_rate}%")
        print(f"Loan Tenure      : {tenure_years} years")
        print(f"Monthly EMI      : ₹{emi:,.2f}")

    except ValueError:
        print("❌ Invalid input! Please enter numeric values only.")


if __name__ == "__main__":
    main()
