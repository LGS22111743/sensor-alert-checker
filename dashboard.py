"""sensor_log.csv의 온도 기록을 요약하는 대시보드."""

import csv
from pathlib import Path

THRESHOLD = 58
CSV_PATH = Path(__file__).with_name("sensor_log.csv")


def main():
    with CSV_PATH.open(newline="", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    print("이광수의 공장 온도 관제판")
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


if __name__ == "__main__":
    main()
