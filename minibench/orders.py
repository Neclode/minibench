def _split_row(row):
    return [part.strip().strip('"') for part in row.split(",")]


def sum_gross(csv_text):
    """Return total gross sales from CSV text with columns order_id,gross,status."""
    lines = [line for line in csv_text.splitlines() if line.strip()]
    if not lines:
        return 0.0
    header = _split_row(lines[0])
    gross_idx = header.index("gross")
    status_idx = header.index("status")
    total = 0.0
    for row in lines[1:]:
        cols = _split_row(row)
        if len(cols) <= max(gross_idx, status_idx):
            continue
        if cols[status_idx].lower() == "void":
            continue
        total += float(cols[gross_idx] or 0)
    return total

