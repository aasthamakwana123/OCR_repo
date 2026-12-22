
from app.services.gst_validation import validate_gst

bill_text = """
Spice Villa

Subtotal: 670.00

CGST @ 2.5% = 16.75
SGST @ 2.5% = 16.75

Grand Total: 703.50
"""

result = validate_gst(bill_text)
print("\n ======GST MATHEMATICAL VALIDATION. ======\n")

for key, value in result.items():
    print(f"{key}: {value}")
