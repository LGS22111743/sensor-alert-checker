"""sensor_log.csv를 이용한 공장 온도 관제 요약 대시보드."""

import csv
from pathlib import Path

THRESHOLD = 58
CSV_PATH = Path(__file__).resolve().with_name("sensor_log.csv")


def main():
    with CSV_PATH.open(newline="", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    print("우리 공장 온도 관제판")

    if not records:
        print("기록 수: 0건")
        print("평균 온도: 기록 없음")
        print("가장 높은 온도와 시간: 기록 없음")
        print(f"기준값 {THRESHOLD}도 초과 횟수: 0회")
        return

    temperatures = [float(record["온도"]) for record in records]
    highest_index = max(range(len(records)), key=lambda i: temperatures[i])
    highest = records[highest_index]
    exceeded_count = sum(temperature > THRESHOLD for temperature in temperatures)

    print(f"기록 수: {len(records)}건")
    print(f"평균 온도: {sum(temperatures) / len(temperatures):.1f}도")
    print(f'가장 높은 온도와 시간: {temperatures[highest_index]:g}도 ({highest["시간"]})')
    print(f"기준값 {THRESHOLD}도 초과 횟수: {exceeded_count}회")


if __name__ == "__main__":
    main()
