# Alpha Engine

S&P500 시가총액 Top10 포트폴리오와 벤치마크(^GSPC, SPY)의 수익률을 비교하고, 자동매매 시스템으로 발전시키는 퀀트 프로젝트.

---

## 프로젝트 개요

| 항목 | 내용 |
|------|------|
| 목적 | S&P500 Top10 포트폴리오 vs 지수 수익률 비교 및 자동매매 시스템 구축 |
| 시장 | 미국 (S&P500) |
| 리밸런싱 | 연간 — 전년도 말 시가총액 Top10 기준 |
| Look-Ahead Bias | 제거 적용 (전년도 말 신호 → 다음 해 시가 체결) |
| 벤치마크 | `^GSPC` (S&P500 지수), `SPY` (미국 상장 ETF) |
| 분석 기간 | 2020-01-01 ~ 2026-03-31 |

---

## 기술 스택

| 분류 | 라이브러리 |
|------|-----------|
| 데이터 수집 | `yfinance` |
| 데이터 처리 | `pandas`, `numpy` |
| 시각화 | `plotly`, `matplotlib`, `seaborn` |
| 분석 / 백테스트 | `scipy`, `statsmodels` |
| 실행 환경 | `Python 3.11`, `JupyterLab` |

---

## 프로젝트 구조

```
alpha-engine/
├── data/
│   ├── prices_raw.csv          # 전체 종목 일별 종가 (수집 결과)
│   └── ohlcv/                  # 티커별 OHLCV CSV
│       ├── AAPL.csv
│       └── ...
├── notebooks/
│   └── 01_data_check.ipynb     # 데이터 확인 및 시각화
├── results/                    # 백테스트 결과 저장
├── src/
│   ├── config.py               # 전역 설정 (기간, 종목, 수수료 등)
│   ├── data/
│   │   └── collector.py        # yfinance 데이터 수집
│   ├── strategy/               # 퀀트 전략 (Phase 3)
│   └── backtest/               # 백테스트 엔진 (Phase 3)
├── .env                        # API 키 (git 미포함)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 연도별 Top10 종목

| 연도 | 보유 종목 (전년도 말 시총 기준) |
|------|-------------------------------|
| 2020 | AAPL, MSFT, GOOGL, AMZN, META, BRK-B, JPM, V, JNJ, WMT |
| 2021 | AAPL, MSFT, AMZN, GOOGL, META, TSLA, BRK-B, V, JNJ, WMT |
| 2022 | AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, BRK-B, UNH, JPM |
| 2023 | AAPL, MSFT, GOOGL, AMZN, BRK-B, UNH, JNJ, XOM, V, JPM |
| 2024 | AAPL, MSFT, GOOGL, AMZN, NVDA, META, TSLA, BRK-B, LLY, V |
| 2025 | AAPL, NVDA, MSFT, GOOGL, AMZN, META, TSLA, AVGO, BRK-B, WMT |
| 2026 | NVDA, AAPL, GOOGL, MSFT, AMZN, META, AVGO, TSLA, BRK-B, LLY |

> 출처: [finhacker.cz](https://finhacker.cz) — FB는 yfinance 호환을 위해 META로 통일

---

## 수수료 설정

### 시나리오 A — 개별주식 직접 매매

| 항목 | 수치 |
|------|------|
| 매매 수수료 | 0.25% 편도 |
| 슬리피지 | 0.03% |

> 출처: 국내 증권사 공식 홈페이지 (미래에셋, 한국투자 등)

### 시나리오 B — SPY (미국 상장 ETF)

| 항목 | 수치 |
|------|------|
| 매매 수수료 | 0.25% 편도 |
| 연간 운용보수 | 0.0945% |
| 슬리피지 | 0.01% |

> 출처: [ssga.com](https://www.ssga.com) 공식 (Gross Expense Ratio 0.0945%)

### 시나리오 C — TIGER 미국S&P500 (국내 상장 ETF)

| 항목 | 수치 |
|------|------|
| 매매 수수료 | 0.05% 편도 |
| 연간 운용보수 | 0.07% |
| 슬리피지 | 0.02% |
| 거래세 | 면제 |

> 출처: [tigeretf.com](https://www.tigeretf.com) 공식 (총보수 0.07%)  
> ※ Phase 4에서 한국투자 API 연동 후 활성화 예정

---

## 로드맵

- [x] **Phase 1** — 환경설정 + 데이터 수집 (완료)
- [ ] **Phase 2** — 수익률 비교 분석
- [ ] **Phase 3** — 퀀트 전략 + 백테스트
- [ ] **Phase 4** — 자동매매 시스템 (한국투자 API 연동 예정)

---

## 실행 방법

### 1. 가상환경 설정

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 환경변수 설정

```bash
cp .env.example .env   # .env 파일 생성 후 API 키 입력
```

### 4. 데이터 수집

```bash
python src/data/collector.py
```

### 5. JupyterLab 실행

```bash
jupyter lab
```

`notebooks/01_data_check.ipynb` 에서 데이터 확인 및 시각화를 시작할 수 있습니다.

---

## 주의사항

- `.env` 파일은 `.gitignore`에 포함되어 있습니다. API 키를 절대 커밋하지 마세요.
- `TIGER ETF (360750.KS)` 관련 설정은 Phase 4 한국투자 API 연동 시 활성화 예정입니다.
