import sys
import os

# 프로젝트 루트를 sys.path에 추가
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import yfinance as yf
import pandas as pd

from src.config import (
    START_DATE,
    END_DATE,
    ANNUAL_TOP10,
    BENCHMARK_INDEX,
    BENCHMARK_ETF_US,
)

# =============================================
# 수집할 전체 티커 목록 구성
# =============================================
def get_all_tickers() -> list[str]:
    stock_tickers = set()
    for tickers in ANNUAL_TOP10.values():
        stock_tickers.update(tickers)

    benchmarks = [BENCHMARK_INDEX, BENCHMARK_ETF_US]
    all_tickers = sorted(stock_tickers) + benchmarks
    return all_tickers


# =============================================
# yfinance로 OHLCV 다운로드
# =============================================
def download_data(tickers: list[str]) -> pd.DataFrame:
    print(f"\n[다운로드 시작]")
    print(f"  기간  : {START_DATE} ~ {END_DATE}")
    print(f"  종목수: {len(tickers)}개")
    print(f"  티커  : {', '.join(tickers)}\n")

    raw = yf.download(
        tickers=tickers,
        start=START_DATE,
        end=END_DATE,
        auto_adjust=True,
        progress=True,
    )
    return raw


# =============================================
# 저장
# =============================================
def save_data(raw: pd.DataFrame, tickers: list[str]):
    data_dir = os.path.join(os.path.dirname(__file__), "..", "..", "data")
    ohlcv_dir = os.path.join(data_dir, "ohlcv")
    os.makedirs(ohlcv_dir, exist_ok=True)

    # 1) prices_raw.csv: 전체 종목 일별 종가
    close = raw["Close"] if "Close" in raw.columns.get_level_values(0) else raw
    prices_path = os.path.join(data_dir, "prices_raw.csv")
    close.to_csv(prices_path)
    print(f"[저장] prices_raw.csv  →  {prices_path}")

    # 2) 티커별 OHLCV CSV
    saved, failed = [], []
    for ticker in tickers:
        try:
            # MultiIndex: (field, ticker)
            ticker_df = raw.xs(ticker, axis=1, level=1)
            out_path = os.path.join(ohlcv_dir, f"{ticker.replace('^', '')}.csv")
            ticker_df.to_csv(out_path)
            saved.append(ticker)
        except KeyError:
            failed.append(ticker)

    print(f"[저장] ohlcv/ 개별 CSV → {ohlcv_dir}")
    if failed:
        print(f"  [경고] 저장 실패 티커: {', '.join(failed)}")

    return close


# =============================================
# 수집 요약 출력
# =============================================
def print_summary(close: pd.DataFrame, tickers: list[str]):
    print("\n" + "=" * 55)
    print("수집 요약")
    print("=" * 55)
    print(f"수집 기간 : {close.index[0].date()} ~ {close.index[-1].date()}")
    print(f"총 거래일 : {len(close)}일\n")

    print(f"{'티커':<12} {'행수':>6}  {'결측치':>6}  {'시작가':>10}  {'종료가':>10}")
    print("-" * 55)

    missing_tickers = []
    for ticker in tickers:
        col = ticker if ticker in close.columns else None
        if col is None:
            print(f"{ticker:<12} {'N/A':>6}")
            missing_tickers.append(ticker)
            continue

        series = close[col]
        n_rows = series.count()
        n_missing = series.isna().sum()
        first_valid = series.dropna().iloc[0] if n_rows > 0 else float("nan")
        last_valid  = series.dropna().iloc[-1] if n_rows > 0 else float("nan")

        missing_flag = "  *** 결측 있음" if n_missing > 0 else ""
        print(
            f"{ticker:<12} {n_rows:>6}  {n_missing:>6}  "
            f"{first_valid:>10.2f}  {last_valid:>10.2f}{missing_flag}"
        )
        if n_missing > 0:
            missing_tickers.append(ticker)

    print("=" * 55)
    if missing_tickers:
        print(f"[주의] 결측치 존재 종목: {', '.join(missing_tickers)}")
    else:
        print("[OK] 모든 종목 결측치 없음")
    print("=" * 55)


# =============================================
# 메인
# =============================================
def main():
    tickers = get_all_tickers()
    raw     = download_data(tickers)
    close   = save_data(raw, tickers)
    print_summary(close, tickers)


if __name__ == "__main__":
    main()
