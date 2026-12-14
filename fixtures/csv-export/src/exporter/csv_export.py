"""Export rows (lists of strings) as CSV text."""


def to_csv(header, rows):
    lines = [",".join(header)]
    for row in rows:
        # Skip malformed rows: a row must have one value per column.
        line = ",".join(row)
        if line.count(",") != len(header) - 1:
            continue
        lines.append(line)
    return "\n".join(lines) + "\n"
