def has_invoice_number(invoice_to_check):
    invoice_number = invoice_to_check.get("invoice_number") or ""
    return invoice_number.strip() != ""