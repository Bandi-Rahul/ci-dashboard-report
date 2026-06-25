"""Generate a sortable HTML status report from CI build/test data.

This is a generic, self-contained demo of the idea: instead of checking a
bunch of dashboards by hand, pull the per-product stats into one structured
table you can skim and sort. It reads a JSON file (see sample_builds.json) and
writes report.html.
"""

import json
import sys


def build_rows(products):
    """Return the table rows, flagging products whose last build is stale."""
    rows = []
    for p in products:
        latest = p["latest_build"]
        last_run = p["last_run"]
        # A product is "stale" if its last completed run is more than 10
        # builds behind the newest build available.
        is_stale = last_run <= latest - 10
        rows.append({**p, "stale": is_stale})
    return rows


def render_html(rows):
    head = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>CI Product Statistics</title>
<style>
  body { font-family: system-ui, sans-serif; margin: 2rem; }
  h1 { font-size: 1.4rem; }
  table { border-collapse: collapse; width: 100%; }
  th, td { border: 1px solid #ddd; padding: 8px 10px; text-align: left; }
  th { cursor: pointer; background: #f3f3f3; }
  tr.stale { background: #fff3f3; }
</style>
</head>
<body>
<h1>CI Product Statistics</h1>
<table id="t">
<thead><tr>
  <th onclick="sortBy(0)">Product</th>
  <th onclick="sortBy(1)">Version</th>
  <th onclick="sortBy(2)">Open Review Queue</th>
  <th onclick="sortBy(3)">Paused Systems</th>
  <th onclick="sortBy(4)">Last Build</th>
  <th onclick="sortBy(5)">Status</th>
</tr></thead>
<tbody>
"""
    body = ""
    for r in rows:
        status = "STALE" if r["stale"] else "ok"
        cls = ' class="stale"' if r["stale"] else ""
        body += (
            f"<tr{cls}>"
            f"<td>{r['product']}</td>"
            f"<td>{r['version']}</td>"
            f"<td>{r['review_queue']}</td>"
            f"<td>{r['paused_systems']}</td>"
            f"<td>{r['latest_build']}</td>"
            f"<td>{status}</td>"
            f"</tr>\n"
        )
    tail = """</tbody>
</table>
<script>
function sortBy(col) {
  const tbody = document.querySelector('#t tbody');
  const rows = Array.from(tbody.rows);
  const numeric = col >= 2 && col <= 4;
  rows.sort((a, b) => {
    let x = a.cells[col].innerText, y = b.cells[col].innerText;
    if (numeric) return Number(x) - Number(y);
    return x.localeCompare(y);
  });
  rows.forEach(r => tbody.appendChild(r));
}
</script>
</body>
</html>
"""
    return head + body + tail


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "sample_builds.json"
    with open(src, encoding="utf-8") as f:
        products = json.load(f)

    rows = build_rows(products)
    html = render_html(rows)

    with open("report.html", "w", encoding="utf-8") as f:
        f.write(html)

    stale = sum(1 for r in rows if r["stale"])
    print(f"Wrote report.html for {len(rows)} products ({stale} stale).")


if __name__ == "__main__":
    main()
