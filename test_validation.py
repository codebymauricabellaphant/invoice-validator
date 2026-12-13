from validation import has_invoice_number

assert has_invoice_number({"invoice_number": "INV-1042"})
assert not has_invoice_number({"invoice_number": "   "})
assert not has_invoice_number({"invoice_number": None})

print("3 validation tests passed.")