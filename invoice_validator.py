import csv
from validation import has_invoice_number, invoice_match_key

with open("invoices.csv", encoding="utf-8", newline="") as csv_file:
    invoices = list(csv.DictReader(csv_file))


def has_invoice_number(invoice_to_check):
    invoice_number = invoice_to_check.get("invoice_number") or ""
    return invoice_number.strip() != ""

exceptions = []
seen_invoices = {}

for record_number, invoice in enumerate(invoices, start=1):
    reasons = []
    vendor = (invoice.get("vendor") or "").strip()

    if vendor == "":
        reasons.append("Vendor is required.")

    if not has_invoice_number(invoice):
        reasons.append("Invoice number is required.")

    if not reasons:
        match_key = invoice_match_key(invoice)

        if match_key in seen_invoices:
            first_record = seen_invoices[match_key]
            reasons.append(f"Potential duplicate of record {first_record}.")
        else:
            seen_invoices[match_key] = record_number

    if reasons:
        exceptions.append({
            "record_number": record_number,
            "vendor": vendor or "(missing vendor)",
            "reason": " | ".join(reasons),
        })
    else:
        print(f"{vendor}: Passed validation.")

with open("exceptions.csv", "w", encoding="utf-8", newline="") as report_file:
    writer = csv.DictWriter  (report_file, fieldnames=["record_number", "vendor", "reason"])
    writer.writeheader()
    writer.writerows(exceptions)

print(f"Invoices needing review: {len(exceptions)}")