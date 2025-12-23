import pandas as pd
import random

# ---------------------------------------------------------
# 1. 데이터 재료 준비 (Seed Data)
# ---------------------------------------------------------

locations = ["강릉", "부산", "제주", "서울", "여수", "경주", "속초", "전주", "가평", "양양", "포항", "남해"]
hotel_types = ["호텔", "펜션", "리조트", "게스트하우스", "모텔", "풀빌라", "캠핑장"]

# 긍정적 키워드 (평점 4~5점용)
pos_adjectives = ["깨끗한", "친절한", "뷰가 멋진", "조용한", "가성비 좋은", "넓은", "아늑한", "감성적인"]
pos_features = ["침구가 편해요", "조식이 맛있어요", "직원들이 친절해요", "바다가 바로 보여요", "다시 오고 싶어요", "힐링했어요", "역이랑 가까워요"]

# 부정적 키워드 (평점 1~2점용)
neg_adjectives = ["더러운", "불친절한", "시끄러운", "좁은", "오래된", "비싼", "냄새나는", "관리가 안 된"]
neg_features = ["방음이 안 돼요", "청소가 안 되어 있어요", "벌레가 나왔어요", "사진이랑 달라요", "위치가 별로예요", "주차가 불편해요", "직원이 불친절해요"]


# 호텔 이름 생성기
def make_hotel_name():
    loc = random.choice(locations)
    type_ = random.choice(hotel_types)
    name_suffix = random.choice(["스테이", "호텔", "리조트", "민박", "하우스", "펜션", "빌리지"])
    # 예: 강릉 오션 스테이, 제주 힐링 하우스
    return f"{loc} {random.choice(pos_adjectives).split()[0]} {name_suffix}", loc


# ---------------------------------------------------------
# 2. 데이터 생성 로직
# ---------------------------------------------------------

data = []
num_data = 12000  # 12,000개 생성
num_users = 1000  # 유저 1000명 가정
num_hotels = 200  # 호텔 200개 가정

# 호텔 DB 미리 생성 (호텔 ID와 이름 고정)
hotel_db = {}
for i in range(1, num_hotels + 1):
    name, loc = make_hotel_name()
    hotel_db[i] = {"name": name, "location": loc}

print(f"{num_data}개의 학습 데이터 생성을 시작합니다...")

for i in range(num_data):
    user_id = random.randint(1, num_users)
    hotel_id = random.randint(1, num_hotels)
    hotel_info = hotel_db[hotel_id]

    # 70% 확률로 긍정 리뷰, 30% 확률로 부정 리뷰 생성 (데이터 불균형 시뮬레이션 or 반반)
    is_positive = random.random() > 0.3

    if is_positive:
        # 긍정 데이터 (4~5점)
        rating = random.randint(4, 5)
        adj = random.choice(pos_adjectives)
        feat = random.choice(pos_features)
        loc = hotel_info['location']

        # 리뷰 텍스트 조합
        review = f"{loc} 여행하면서 묵었는데 {adj} 숙소였어요. {feat}. 특히 뷰가 정말 좋았습니다."

    else:
        # 부정 데이터 (1~2점)
        rating = random.randint(1, 2)
        adj = random.choice(neg_adjectives)
        feat = random.choice(neg_features)
        loc = hotel_info['location']

        # 리뷰 텍스트 조합
        review = f"{loc} 숙소 실망이네요. 너무 {adj} 느낌이 들었습니다. {feat}. 추천하지 않습니다."

    # 데이터 적재
    # 업로드하신 파일 포맷과 호환되도록 구성
    data.append([user_id, hotel_id, hotel_info['name'], review, rating])

# ---------------------------------------------------------
# 3. CSV 저장
# ---------------------------------------------------------

# 컬럼명은 업로드하신 review_data.csv와 recommendation.py가 읽는 방식에 맞춰야 합니다.
# 일반적인 추천 시스템 컬럼명으로 지정했습니다.
columns = ['user_id', 'hotel_id', 'hotel_name', 'review', 'rating']

df = pd.DataFrame(data, columns=columns)

# 셔플 (순서 섞기)
df = df.sample(frac=1).reset_index(drop=True)

# 파일 저장
file_name = 'large_review_data.csv'
df.to_csv(file_name, index=False, encoding='utf-8-sig')

print(f"완료! '{file_name}' 파일이 생성되었습니다.")
print(df.head())