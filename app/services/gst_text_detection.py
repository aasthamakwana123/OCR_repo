import re


def detect_gst_status(extracted_text):

    text = extracted_text.lower()

    # STEP 1: Explicit GST wording detection

    inclusive_patterns = [
        r"gst\s+inclusive",
        r"gst\s+included",
        r"inclusive\s+of\s+all\s+taxes",
        r"taxes\s+included",
        r"all\s+taxes\s+included"
    ]

    exclusive_patterns = [
        r"gst\s+extra",
        r"gst\s+excluded",
        r"taxes\s+extra",
        r"taxes\s+excluded",
        r"taxes\s+applicable\s+additionally"
    ]

    inclusive_found = any(
        re.search(pattern, text)
        for pattern in inclusive_patterns
    )

    exclusive_found = any(
        re.search(pattern, text)
        for pattern in exclusive_patterns
    )

    if inclusive_found and exclusive_found:
        return "AMBIGUOUS"

    elif inclusive_found:
        return "GST_INCLUSIVE"

    elif exclusive_found:
        return "GST_EXTRA"

    # No explicit wording found
    return "NOT_EXPLICITLY_MENTIONED"


# STEP 2: Invoice structure detection

def detect_gst_structure(extracted_text):

    text = extracted_text.lower()

    cgst_found = bool(re.search(r"\bcgst\b", text))
    sgst_found = bool(re.search(r"\bsgst\b", text))
    igst_found = bool(re.search(r"\bigst\b", text))

    if cgst_found and sgst_found:
        return "GST_SEPARATELY_CHARGED"

    elif igst_found:
        return "GST_SEPARATELY_CHARGED"

    else:
        return "STRUCTURE_NOT_IDENTIFIED"