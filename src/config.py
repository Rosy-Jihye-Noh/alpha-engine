# =============================================
# 분석 기간
# =============================================
START_DATE = "2020-01-01"
END_DATE   = "2026-03-31"

# =============================================
# 연도별 S&P500 시가총액 top10
# 출처: finhacker.cz
# 기준: 전년도 마지막 거래일 → 다음 해 1월 첫 거래일 적용
# Look-Ahead Bias 없음
# FB는 yfinance 호환을 위해 META로 통일
# =============================================
ANNUAL_TOP10 = {
    # 2019년 말 기준 → 2020년 보유
    2020: ["AAPL","MSFT","GOOGL","AMZN","META","BRK-B","JPM","V","JNJ","WMT"],
    # 2020년 12월 31일 기준 → 2021년 보유
    2021: ["AAPL","MSFT","AMZN","GOOGL","META","TSLA","BRK-B","V","JNJ","WMT"],
    # 2021년 12월 31일 기준 → 2022년 보유
    2022: ["AAPL","MSFT","GOOGL","AMZN","TSLA","META","NVDA","BRK-B","UNH","JPM"],
    # 2022년 12월 30일 기준 → 2023년 보유
    2023: ["AAPL","MSFT","GOOGL","AMZN","BRK-B","UNH","JNJ","XOM","V","JPM"],
    # 2023년 12월 29일 기준 → 2024년 보유
    2024: ["AAPL","MSFT","GOOGL","AMZN","NVDA","META","TSLA","BRK-B","LLY","V"],
    # 2024년 12월 31일 기준 → 2025년 보유
    2025: ["AAPL","NVDA","MSFT","GOOGL","AMZN","META","TSLA","AVGO","BRK-B","WMT"],
    # 2025년 12월 31일 기준 → 2026년 보유
    2026: ["NVDA","AAPL","GOOGL","MSFT","AMZN","META","AVGO","TSLA","BRK-B","LLY"],
}

# =============================================
# 벤치마크
# =============================================
BENCHMARK_INDEX   = "^GSPC"   # S&P500 지수 (수익률 비교용)
BENCHMARK_ETF_US  = "SPY"     # 미국 상장 ETF
# BENCHMARK_ETF_KR  = "360750.KS"  # TIGER 미국S&P500 (국내 상장)
# TODO: 한국투자 API 연동 시 활성화

# =============================================
# 리밸런싱 설정
# =============================================
REBALANCE_FREQ  = "Y"        # 연간 (매년 1월 첫 거래일)
SIGNAL_PRICE    = "Close"    # 신호 계산 기준
EXECUTE_PRICE   = "Open"     # 체결 기준 (다음 거래일 시가)

# =============================================
# 수수료 설정 (공식 사이트 기반)
# =============================================

# 시나리오 A - 개별주식 직접 매매
# 출처: 국내 증권사 공식 홈페이지 (미래에셋, 한국투자 등)
COMMISSION_STOCK  = 0.0025   # 0.25% 편도
SLIPPAGE_STOCK    = 0.0003   # 0.03% (S&P500 대형주 기준)

# 시나리오 B - SPY (미국 상장 ETF)
# 출처: ssga.com 공식 (Gross Expense Ratio 0.0945%)
COMMISSION_SPY    = 0.0025   # 0.25% 편도
EXPENSE_SPY       = 0.000945 # 0.0945% 연간 운용보수
SLIPPAGE_SPY      = 0.0001   # 0.01%

# 시나리오 C - TIGER 미국S&P500 (국내 상장 ETF)
# 출처: tigeretf.com 공식 (총보수 0.07%)
COMMISSION_TIGER  = 0.0005   # 0.05% 편도
EXPENSE_TIGER     = 0.0007   # 0.07% 연간 운용보수
SLIPPAGE_TIGER    = 0.0002   # 0.02%
TAX_TIGER         = 0.0      # 거래세 면제

# =============================================
# 포트폴리오 설정
# =============================================
INITIAL_CAPITAL   = 100_000  # 초기 투자금 (달러)
WEIGHT_METHOD     = "equal"  # 동일비중 (equal) 또는 시가총액비중 (market_cap)

# =============================================
# 설정 출력 함수
# =============================================
def print_config():
    print("=" * 50)
    print("Alpha Engine - 설정 요약")
    print("=" * 50)
    print(f"분석 기간     : {START_DATE} ~ {END_DATE}")
    print(f"리밸런싱      : 연간 (매년 1월 첫 거래일)")
    print(f"체결 기준     : 전년도 말 신호 → 다음 해 시가 체결")
    print(f"초기 투자금   : ${INITIAL_CAPITAL:,}")
    print(f"비중 방식     : {WEIGHT_METHOD}")
    print()
    print("[연도별 보유 종목]")
    for year, tickers in ANNUAL_TOP10.items():
        print(f"  {year}년: {', '.join(tickers)}")
    print()
    print("[수수료 설정]")
    print(f"  A. 개별주식 : 매매 {COMMISSION_STOCK*100:.2f}% + 슬리피지 {SLIPPAGE_STOCK*100:.2f}%")
    print(f"  B. SPY ETF  : 매매 {COMMISSION_SPY*100:.2f}% + 운용 {EXPENSE_SPY*100:.4f}% + 슬리피지 {SLIPPAGE_SPY*100:.2f}%")
    print(f"  C. TIGER    : 매매 {COMMISSION_TIGER*100:.2f}% + 운용 {EXPENSE_TIGER*100:.2f}% + 슬리피지 {SLIPPAGE_TIGER*100:.2f}%")
    print("=" * 50)

if __name__ == "__main__":
    print_config()
