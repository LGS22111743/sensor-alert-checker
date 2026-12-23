"""sensor_log.csv의 온도 기록을 요약하는 대시보드."""

import csv
from html import escape
from pathlib import Path

THRESHOLD = 58
TITLE = "이광수의 공장 온도 관제판"
CSV_PATH = Path(__file__).with_name("sensor_log.csv")


def write_report(records):
    """외부 파일 없이 브라우저에서 열 수 있는 HTML 보고서를 만든다."""
    rows = sorted(records, key=lambda row: row["시간"])
    temperatures = [float(row["온도"]) for row in rows]
    alerts = sum(temperature > THRESHOLD for temperature in temperatures)
    average = f"{sum(temperatures) / len(temperatures):.1f}°C" if rows else "—"
    highest = max(rows, key=lambda row: float(row["온도"])) if rows else None
    peak = f'{escape(highest["온도"])}°C' if highest else "—"
    peak_time = f'{escape(highest["시간"])} 측정' if highest else "기록 없음"

    # 0도와 모든 측정값을 포함하는 공통 척도로 막대 길이를 계산한다.
    low = min([0] + temperatures)
    high = max([THRESHOLD, 1] + temperatures)
    span = high - low
    zero = -low / span * 100
    chart_rows = []
    table_rows = []
    for row, temperature in zip(rows, temperatures):
        time = escape(row["시간"])
        value = escape(row["온도"])
        alert = temperature > THRESHOLD
        status = "경보" if alert else "정상"
        color = "alert" if alert else "normal"
        position = (temperature - low) / span * 100
        left = min(zero, position)
        width = abs(position - zero)
        chart_rows.append(
            f'<div class="chart-row"><span>{time}</span>'
            f'<div class="track"><div class="bar {color}" '
            f'style="left:{left:.6f}%;width:{width:.6f}%"></div></div>'
            f'<span class="reading">{value}°C</span></div>'
        )
        table_rows.append(
            f'<tr><td>{time}</td><td>{value}°C</td>'
            f'<td><span class="status {color}">{status}</span></td></tr>'
        )

    chart = "\n".join(chart_rows) if rows else '<p class="empty">기록 없음</p>'
    table = "\n".join(table_rows) if rows else '<tr><td colspan="3">기록 없음</td></tr>'
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(TITLE)}</title>
<style>
:root {{
    color-scheme: light;
    --purple: #6d28d9;
    --purple-light: #ede9fe;
    --red: #b91c1c;
    --ink: #261944;
    --muted: #625a73;
    --line: #e7e0f1;
    font-family: system-ui, -apple-system, "Malgun Gothic", sans-serif;
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #f7f5fc; color: var(--ink); }}
header {{ background: #4c1d95; color: white; padding: 30px 24px; }}
header .inner, main {{ max-width: 1100px; margin: auto; }}
h1 {{ font-size: clamp(1.5rem, 4vw, 2.25rem); margin: 0; letter-spacing: -.04em; }}
header p {{ margin: 10px 0 0; color: #ede9fe; }}
main {{ padding: 24px; }}
.summary {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }}
.card, section {{ background: white; border: 1px solid var(--line); border-radius: 16px; }}
.card {{ padding: 20px; min-width: 0; border-top: 4px solid var(--purple); }}
.card h2 {{ color: var(--muted); font-size: .9rem; margin: 0 0 10px; font-weight: 600; }}
.metric {{ font-size: clamp(1.5rem, 3vw, 2.1rem); font-weight: 750; color: var(--purple); margin: 0; font-variant-numeric: tabular-nums; }}
.card small {{ display: block; margin-top: 6px; color: var(--muted); }}
.card.warning {{ border-top-color: var(--red); }}
.card.warning .metric {{ color: var(--red); }}
section {{ margin-top: 20px; padding: 24px; }}
section h2 {{ font-size: 1.2rem; margin: 0 0 14px; }}
.legend {{ display: flex; gap: 18px; flex-wrap: wrap; font-size: .85rem; color: var(--muted); margin-bottom: 20px; }}
.legend span {{ display: inline-flex; align-items: center; gap: 7px; }}
.swatch {{ width: 12px; height: 12px; border-radius: 3px; background: var(--purple); }}
.swatch.alert {{ background: var(--red); }}
.chart-row, .chart-scale {{ display: grid; grid-template-columns: 66px minmax(0, 1fr) 78px; gap: 12px; align-items: center; font-variant-numeric: tabular-nums; }}
.chart-row {{ margin: 12px 0; font-size: .95rem; }}
.track {{ height: 18px; background: #f0edf6; border-radius: 5px; position: relative; overflow: hidden; }}
.bar {{ position: absolute; top: 0; bottom: 0; background: var(--purple); border-radius: 4px; }}
.bar.alert {{ background: var(--red); }}
.reading {{ text-align: right; font-weight: 650; }}
.chart-scale .axis {{ display: flex; justify-content: space-between; color: var(--muted); font-size: .8rem; }}
.table-wrap {{ overflow-x: auto; }}
table {{ width: 100%; border-collapse: collapse; text-align: left; font-variant-numeric: tabular-nums; }}
th, td {{ padding: 12px 10px; border-bottom: 1px solid var(--line); white-space: nowrap; }}
th {{ background: #f5f1fc; color: var(--purple); font-size: .85rem; }}
tbody tr:last-child td {{ border-bottom: 0; }}
.status {{ display: inline-block; border-radius: 6px; padding: 4px 9px; background: var(--purple-light); color: #5b21b6; font-weight: 650; font-size: .85rem; }}
.status.alert {{ background: #fee2e2; color: var(--red); }}
.empty {{ color: var(--muted); padding: 12px 0; }}
@media (max-width: 760px) {{ .summary {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
@media (max-width: 420px) {{
    main {{ padding: 12px; }} header {{ padding: 24px 16px; }}
    .summary {{ gap: 10px; }} .card {{ padding: 12px; }} section {{ padding: 14px; }}
    .chart-row, .chart-scale {{ grid-template-columns: 46px minmax(0, 1fr) 64px; gap: 6px; }}
}}
</style>
</head>
<body>
<header><div class="inner"><h1>{escape(TITLE)}</h1><p>온도 경보 기준: {THRESHOLD}°C 초과</p></div></header>
<main>
<div class="summary" aria-label="온도 요약">
  <article class="card"><h2>기록 수</h2><p class="metric">{len(rows)}건</p></article>
  <article class="card"><h2>평균 온도</h2><p class="metric">{average}</p></article>
  <article class="card"><h2>가장 높은 온도와 시간</h2><p class="metric">{peak}</p><small>{peak_time}</small></article>
  <article class="card warning"><h2>경보 수</h2><p class="metric">{alerts}회</p></article>
</div>
<section aria-labelledby="chart-title">
  <h2 id="chart-title">시간별 온도</h2>
  <div class="legend"><span><i class="swatch"></i>{THRESHOLD}°C 이하</span><span><i class="swatch alert"></i>{THRESHOLD}°C 초과</span></div>
  {chart}
  <div class="chart-scale"><span></span><div class="axis"><span>{low:g}°C</span><span>{high:g}°C</span></div><span></span></div>
</section>
<section aria-labelledby="table-title">
  <h2 id="table-title">전체 기록</h2>
  <div class="table-wrap"><table><thead><tr><th scope="col">시간</th><th scope="col">온도</th><th scope="col">상태</th></tr></thead><tbody>{table}</tbody></table></div>
</section>
</main>
</body>
</html>
"""
    CSV_PATH.with_name("report.html").write_text(html, encoding="utf-8")


def main():
    with CSV_PATH.open(newline="", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    write_report(records)

    print(TITLE)
    print(f"기록 수: {len(records)}건")

    if not records:
        print("평균 온도: 기록 없음")
        print("최고 온도와 시간: 기록 없음")
        print(f"기준값 {THRESHOLD}도 초과 횟수: 0회")
        return

    temperatures = [float(row["온도"]) for row in records]
    highest = max(records, key=lambda row: float(row["온도"]))
    exceeded_count = sum(temperature > THRESHOLD for temperature in temperatures)

    print(f"평균 온도: {sum(temperatures) / len(temperatures):.1f}도")
    print(f'최고 온도와 시간: {highest["온도"]}도 ({highest["시간"]})')
    print(f"기준값 {THRESHOLD}도 초과 횟수: {exceeded_count}회")


    print("\n온도 상황판")
    for row in sorted(records, key=lambda row: row["시간"]):
        temperature = float(row["온도"])
        bar = "■" * max(0, int(temperature - 45))
        line = f'{row["시간"]} {row["온도"]}도'
        if bar:
            line += f" {bar}"
        if temperature > THRESHOLD:
            line += " 경보"
        print(line)


if __name__ == "__main__":
    main()
