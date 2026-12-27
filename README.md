# Finance Toolkit

A small, beginner-friendly Python toolkit for common personal-finance and business-finance calculations. It is designed as a learning project: formulas are kept readable, inputs are validated, and examples are included.

## Features

- Simple interest and maturity amount
- Compound interest and maturity amount
- Loan EMI and total repayment
- Present value and future value
- Basic financial ratios: current ratio, debt-to-equity, and net profit margin

## Requirements

- Python 3.9 or newer
- No third-party packages required

## Quick start

Clone the repository, then run Python from the project directory:

```bash
python
```

```python
from finance_toolkit import (
    simple_interest,
    compound_amount,
    loan_emi,
    present_value,
    future_value,
    current_ratio,
    debt_to_equity,
    net_profit_margin,
)

print(simple_interest(10000, 5, 2))       # 1000.0
print(compound_amount(10000, 5, 2))       # 11025.0
print(loan_emi(500000, 8.5, 5))            # monthly EMI
print(present_value(11000, 10, 1))        # 10000.0
print(future_value(10000, 10, 1))          # 11000.0
print(current_ratio(150000, 75000))       # 2.0
print(debt_to_equity(200000, 100000))     # 2.0
print(net_profit_margin(25000, 200000))   # 12.5
```

## Formula notes

- Simple interest: `P × r × t / 100`
- Compound amount: `P × (1 + r / (100 × n)) ** (n × t)`
- EMI: `P × i × (1 + i)^m / ((1 + i)^m - 1)`, where `i` is the monthly interest rate and `m` is the number of monthly payments.
- Present value: `FV / (1 + r / 100) ** t`
- Future value: `PV × (1 + r / 100) ** t`

Rates are entered as percentages. Time is in years unless stated otherwise. EMI tenure is in years and the result is a monthly payment. The toolkit does not provide financial advice; it performs arithmetic based on the inputs supplied.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
finance-toolkit/
├── finance_toolkit.py
├── tests/
│   └── test_finance_toolkit.py
└── README.md
```

## Contributing

Suggestions, bug reports, and improvements are welcome. Please include a short explanation and tests for changes to calculation logic.

## Learning note

This project is intended for educational use. Always check assumptions, units, and rounding before using a result in a real financial decision.
