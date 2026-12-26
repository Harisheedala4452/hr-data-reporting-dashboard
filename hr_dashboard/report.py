import html

def _bar_chart(rows, label_key, value_key, title):
    if not rows:
        return f"<h2>{html.escape(title)}</h2><p>No data.</p>"
    max_v = max(float(r[value_key]) for r in rows) or 1
    bars = []
    y = 10
    for r in rows:
        w = int(420 * float(r[value_key]) / max_v)
        bars.append(
            f'<text x="0" y="{y+14}" font-size="13">{html.escape(str(r[label_key]))}</text>'
            f'<rect x="170" y="{y}" width="{w}" height="18" fill="#2563eb"/>'
            f'<text x="{178+w}" y="{y+14}" font-size="13">{r[value_key]}</text>')
        y += 28
    return (f"<h2>{html.escape(title)}</h2>"
            f'<svg width="720" height="{y+10}" role="img">{"".join(bars)}</svg>')

def _table(rows):
    if not rows:
        return "<p>No data.</p>"
    head = "".join(f"<th>{html.escape(k)}</th>" for k in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in r.values()) + "</tr>" for r in rows)
    return f"<table border='1' cellspacing='0' cellpadding='6'><tr>{head}</tr>{body}</table>"

def render_html(summary, headcount, salaries, hires):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>HR Data Report</title>
<style>body{{font-family:Arial,sans-serif;margin:2rem}}table{{border-collapse:collapse}}</style></head>
<body><h1>HR Data Report</h1>
<p><em>Generated from synthetic sample data for demo purposes.</em></p>
<p>Total employees: <strong>{summary['total']}</strong> |
Active: <strong>{summary['active']}</strong> |
Departed: <strong>{summary['departed']}</strong> |
Average salary: <strong>${summary['avg_salary']:,.2f}</strong></p>
{_bar_chart(headcount, 'department', 'active', 'Active headcount by department')}
<h2>Headcount by department</h2>{_table(headcount)}
<h2>Average active salary by department</h2>{_table(salaries)}
<h2>Hires by year</h2>{_table(hires)}
</body></html>"""
