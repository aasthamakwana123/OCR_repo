import re

from app.services.gst_text_detection import detect_gst_status


# STEP 1: Extract an amount from a line
def extract_amount(line):

    amounts = re.findall(
        r"(?<!\d)(\d[\d,]*\.\d{2})(?!\d)",
        line
    )

    if not amounts:
        return None

    return float(amounts[-1].replace(",", ""))


# STEP 2: Extract Subtotal, Grand Total and GST amounts
def extract_bill_amounts(extracted_text):

    subtotal = None
    grand_total = None
    gst_amounts = []

    for line in extracted_text.splitlines():

        clean_line = line.lower().strip()

        # Extract Subtotal
        if re.search(r"\bsub[\s-]*total\b", clean_line):

            subtotal = extract_amount(line)

        # Extract Grand Total
        elif re.search(r"\bgrand[\s\W_]*total\b", clean_line):

            grand_total = extract_amount(line)

        # Extract GST, CGST, SGST or IGST amounts
        elif re.search(r"\b(cgst|sgst|igst|gst)\b", clean_line):

            amount = extract_amount(line)

            if amount is not None:
                gst_amounts.append(amount)

    return {
        "subtotal": subtotal,
        "grand_total": grand_total,
        "gst_amounts": gst_amounts
    }


# STEP 3: Mathematically validate the bill
def validate_gst(extracted_text):

    # First check explicit GST wording
    explicit_status = detect_gst_status(extracted_text)

    # Extract the numerical values
    bill_data = extract_bill_amounts(extracted_text)

    subtotal = bill_data["subtotal"]
    grand_total = bill_data["grand_total"]
    gst_amounts = bill_data["gst_amounts"]

    result = {
        "explicit_status": explicit_status,
        "subtotal": subtotal,
        "grand_total": grand_total,
        "gst_amounts": gst_amounts,
        "mathematical_status": "NOT_CHECKED",
        "final_status": "NEEDS_REVIEW"
    }

    # Required values must be available
    if subtotal is None or grand_total is None:
        result["mathematical_status"] = "MISSING_AMOUNT"
        return result

    # Calculate the total of separately displayed GST
    total_gst = round(sum(gst_amounts), 2)

    # Expected grand total if GST is added separately
    expected_grand_total = round(subtotal + total_gst, 2)

    # Check explicit wording first
    if explicit_status == "GST_INCLUSIVE":

        result["mathematical_status"] = "EXPLICIT_INCLUSIVE"
        result["final_status"] = "GST_INCLUSIVE"

        return result

    elif explicit_status == "GST_EXTRA":

        result["mathematical_status"] = "EXPLICIT_EXTRA"

        if gst_amounts and abs(expected_grand_total - grand_total) <= 0.01:
            result["final_status"] = "GST_EXTRA"
        else:
            result["final_status"] = "NEEDS_REVIEW"

        return result

    elif explicit_status == "AMBIGUOUS":

        result["mathematical_status"] = "CONFLICTING_KEYWORDS"
        return result

    # STEP 4: Keywords are missing. Use mathematical evidence.

    # Case A: GST is displayed separately
    if gst_amounts:

        result["expected_grand_total"] = expected_grand_total

        if abs(expected_grand_total - grand_total) <= 0.01:

            result["mathematical_status"] = "TOTAL_MATCHES"
            result["final_status"] = "GST_EXTRA_INFERRED"

        else:

            result["mathematical_status"] = "TOTAL_MISMATCH"
            result["final_status"] = "NEEDS_REVIEW"

    # Case B: Subtotal and Grand Total are equal
    elif abs(subtotal - grand_total) <= 0.01:

        result["mathematical_status"] = "SUBTOTAL_EQUALS_GRAND_TOTAL"
        result["final_status"] = "POSSIBLY_INCLUSIVE"

    # Case C: There is a difference, but no GST amount was found
    else:

        result["mathematical_status"] = "UNIDENTIFIED_DIFFERENCE"
        result["difference"] = round(grand_total - subtotal, 2)
        result["final_status"] = "NEEDS_REVIEW"

    return result