# Invoice Validator

A Python tool that checks sample ERP invoice data for missing vendor names
and invoice numbers. It writes an exceptions report with the source record
number and all validation messages for each invoice that needs review.

## Run the project on Windows

From the project folder in PowerShell:

```powershell
py test_validation.py
py invoice_validator.py
```

The included `invoices.csv` uses fictional data. The sample run produces
`exceptions.csv` with two records that need review.

## Engineering note

A CSV row with a missing invoice number field returned None, which caused .strip() to raise an AttributeError. I updated the validator to treat the missing value as an empty string so it could flag the invoice for review and continue processing the batch. I added an automated test for the None case.