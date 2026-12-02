import pandas as pd


def 정제(df: pd.DataFrame) -> pd.DataFrame:
    """명세서 기준으로 성적 데이터를 정제하고 단계별 행 수를 출력한다."""
    print("시작", len(df))

    # 1) 점수가 비어 있는 행 삭제
    df = df.dropna(subset=["점수"])
    print("빈칸 제거", len(df))

    # 2) 모든 열이 완전히 같은 중복 행 제거
    df = df.drop_duplicates()
    print("중복 제거", len(df))

    # 3) 반과 과목 문자열 앞뒤 공백 제거
    df = df.copy()
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()

    # 4) 점수가 0 이상 100 이하인 행만 남기기
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거", len(df))

    return df


def 과목_필터링(df: pd.DataFrame, 과목명: str = "수학") -> pd.DataFrame:
    """특정 과목의 행만 남기고 남은 행 수를 출력한다."""
    filtered = df[df["과목"] == 과목명]
    print(f"{과목명} 행 수", len(filtered))
    return filtered


def 반별평균(df: pd.DataFrame) -> pd.Series:
    """'반'으로 묶어 점수 평균을 계산한다."""
    return df.groupby("반")["점수"].mean()


def 과목_반별평균(df: pd.DataFrame) -> pd.Series:
    """'과목'과 '반' 두 기준으로 묶어 점수 평균을 계산한다."""
    return df.groupby(["과목", "반"])["점수"].mean()


def 반별_통계표(df: pd.DataFrame) -> pd.DataFrame:
    """'반'으로 묶어 개수, 평균, 중앙값, 최댓값을 소수 둘째 자리까지 반올림해 반환한다."""
    summary = df.groupby("반")["점수"].agg(
        개수="count",
        평균="mean",
        중앙값="median",
        최댓값="max",
    )
    return summary.round(2)


if __name__ == "__main__":
    raw_df = pd.read_csv("scores_2026.csv")
    clean_df = 정제(raw_df)

    print("\n[수학 필터링]")
    과목_필터링(clean_df, "수학")

    print("\n[반별 평균]")
    print(반별평균(clean_df))

    print("\n[과목·반별 평균]")
    print(과목_반별평균(clean_df))

    print("\n[반별 통계표]")
    print(반별_통계표(clean_df))

    print("\n[합계 및 개수 검증]")
    print("그룹 합계 총합:", clean_df.groupby("반")["점수"].sum().sum())
    print("전체 점수 합계:", clean_df["점수"].sum())
    print("그룹 개수 총합:", clean_df.groupby("반")["점수"].count().sum())
    print("전체 행 수:", len(clean_df))
