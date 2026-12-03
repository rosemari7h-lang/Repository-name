
import pandas as pd


def 정제(df):
    """성적 데이터 정제 함수"""
    # 원본 데이터 복사
    df = df.copy()

    print("시작:", len(df), "행")

    # 빈 점수 삭제
    df = df.dropna(subset=["점수"])
    print("빈 점수 제거:", len(df), "행")

    # 중복 제거
    df = df.drop_duplicates()
    print("중복 제거:", len(df), "행")

    # 반과 과목의 앞뒤 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()

    # 0~100 범위를 벗어난 점수 삭제
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("점수 범위 오류 제거:", len(df), "행")

    return df


def 반별평균(df):
    return df.groupby("반")["점수"].mean()


def 반별통계(df):
    return (
        df.groupby("반")["점수"]
        .agg(["count", "mean", "median", "max"])
        .round(2)
    )


if __name__ == "__main__":

    # 데이터 읽기
    df = pd.read_csv("scores_2026.csv")

    # 데이터 정제
    clean_df = 정제(df)

    # 수학 과목 필터링
    math_df = clean_df[clean_df["과목"] == "수학"]
    print(math_df)
    print("수학 행 수:", len(math_df))

    # 1반이면서 90점 이상
    high_score_df = clean_df[
        (clean_df["반"] == "1반") & (clean_df["점수"] >= 90)
    ]
    print(high_score_df)

    # 반별 평균
    print(clean_df.groupby("반")["점수"].mean())

    # 과목과 반별 평균
    print(clean_df.groupby(["과목", "반"])["점수"].mean())

    # 반별 통계
    print(반별통계(clean_df))

    # 합계 검증
    print(clean_df.groupby("반")["점수"].sum().sum())
    print(clean_df["점수"].sum())

    # 스팟 체크
    spot = clean_df[
        (clean_df["반"] == "1반") &
        (clean_df["과목"] == "수학")
    ]["점수"]

    print("1반 수학 평균:", spot.mean())



import pandas as pd


def 정제(df):
    df = df.copy()

    print("시작:", len(df), "행")

    # 빈 점수 제거
    df = df.dropna(subset=["점수"])
    print("빈 점수 제거:", len(df), "행")

    # 중복 제거
    df = df.drop_duplicates()
    print("중복 제거:", len(df), "행")

    # 앞뒤 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()

    # 점수 범위 0~100 유지
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 오류 제거:", len(df), "행")

    return df


def 반별평균(df):
    return df.groupby("반")["점수"].mean()


def 반별통계(df):
    return df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)


if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv")
    clean_df = 정제(df)

    print("\n[수학 과목]")
    print(clean_df[clean_df["과목"] == "수학"])

    print("\n[1반 90점 이상]")
    print(clean_df[
        (clean_df["반"] == "1반") &
        (clean_df["점수"] >= 90)
    ])

    print("\n[반별 평균]")
    print(반별평균(clean_df))

    print("\n[과목별·반별 평균]")
    print(clean_df.groupby(["과목", "반"])["점수"].mean())

    print("\n[반별 통계]")
    print(반별통계(clean_df))

    print("\n[합계 검증]")
    print(clean_df.groupby("반")["점수"].sum().sum())
    print(clean_df["점수"].sum())
