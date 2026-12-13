from validation import has_invoice_number, invoice_match_key

assert has_invoice_number({"invoice_number": "INV-1042"})
assert not has_invoice_number({"invoice_number": "   "})
assert not has_invoice_number({"invoice_number": None})

original = {"vendor": "Northstar Supply", "invoice_number": "INV-1042"}
same_invoice = {"vendor": " northstar supply ", "invoice_number": "inv-1042"}
different_vendor = {"vendor": "Prairie Electric", "invoice_number": "INV-1042"}

assert invoice_match_key(original) == invoice_match_key(same_invoice)
assert invoice_match_key(original) != invoice_match_key(different_vendor)

print("5 validation tests passed.")