def has_invoice_number(invoice_to_check):
    invoice_number = invoice_to_check.get("invoice_number") or ""
    return invoice_number.strip() != ""

def invoice_match_key(invoice):
    vendor = (invoice.get("vendor") or "").strip().casefold()
    invoice_number = (invoice.get("invoice_number") or "").strip().casefold()
    return (vendor, invoice_number)