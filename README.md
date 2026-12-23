# sensor-alert-checker

![이광수의 공장 온도 관제판 — 실제 CSV 데이터 기반 미리보기](dashboard-preview.png)

위 그림은 현재 `sensor_log.csv`에서 계산한 웹 대시보드의 미리보기입니다.

센서 온도 기록을 읽어 기준값 58°C를 넘는 기록을 검사하고, 온도 현황을 터미널과 오프라인 웹 대시보드로 확인하는 파이썬 프로젝트입니다. 실습용으로 fork한 저장소입니다.

## 만든 기능

- `checker.py`: 기준값 58°C를 초과하는 온도 기록과 횟수를 출력합니다.
- `dashboard.py`: 기록 수, 평균 온도(소수 첫째 자리), 최고 온도와 측정 시간, 경보 횟수를 계산합니다.
- 터미널 온도 상황판: 시간순으로 45°C 초과 정수 온도 차이만큼 ■를 표시하고, 58°C 초과 기록에는 경보를 표시합니다.
- 웹 대시보드: 보라색 요약 카드, 시간별 온도 막대 그래프(경보는 빨간색), 전체 기록 표를 `report.html`에 생성합니다.

현재 CSV는 8건, 평균 55.5°C, 최고 온도 60.0°C(14:00), 경보 3회를 기록하고 있습니다. 값은 실행할 때 CSV에서 다시 계산합니다.

## 실행 방법

Python 3이 설치되어 있으면 추가 라이브러리 설치 없이 실행할 수 있습니다.

```bash
python checker.py
python dashboard.py
```

`dashboard.py` 실행 후 같은 폴더의 `report.html`을 브라우저에서 엽니다. 인터넷 연결은 필요하지 않습니다.

> 참고: 현재 `checker.py`의 비교 기준은 58°C이지만 출력 제목에 55도가 고정되어 표시되는 문제는 [이슈 #5](https://github.com/LGS22111743/sensor-alert-checker/issues/5) 및 [PR #6](https://github.com/LGS22111743/sensor-alert-checker/pull/6)에서 수정 요청 중입니다.
