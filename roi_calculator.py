"""Simple ROI calculator for managed network / telecom services proposals.

Usage: python roi_calculator.py
Enter current monthly spend, proposed monthly spend, one-time costs,
and estimated monthly savings from consolidation/automation.
"""

def roi(current_monthly, proposed_monthly, one_time_cost, other_monthly_savings=0):
    monthly_saving = (current_monthly - proposed_monthly) + other_monthly_savings
    annual_saving = monthly_saving * 12
    payback_months = one_time_cost / monthly_saving if monthly_saving > 0 else float("inf")
    three_year_net = annual_saving * 3 - one_time_cost
    return {
        "monthly_saving": monthly_saving,
        "annual_saving": annual_saving,
        "payback_months": payback_months,
        "three_year_net": three_year_net,
    }

if __name__ == "__main__":
    print("=== Managed Services ROI Calculator ===")
    current = float(input("Current monthly spend ($): "))
    proposed = float(input("Proposed monthly spend ($): "))
    one_time = float(input("One-time implementation cost ($): "))
    other = float(input("Other monthly savings, e.g. staff time ($, 0 if none): ") or 0)
    r = roi(current, proposed, one_time, other)
    print(f"\nMonthly saving:   ${r['monthly_saving']:,.2f}")
    print(f"Annual saving:    ${r['annual_saving']:,.2f}")
    print(f"Payback period:   {r['payback_months']:.1f} months")
    print(f"3-year net value: ${r['three_year_net']:,.2f}")
