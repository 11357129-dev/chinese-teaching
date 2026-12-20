
import streamlit as st

st.set_page_config(
    page_title="AI 華語教案生成器",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI 華語教案生成器")
st.write("協助華語教師快速規劃課程，產生完整教案與教學流程。")

st.info("設定課程條件後，系統會產生可交給 ChatGPT 等 AI 工具使用的教案生成提示詞。")

st.header("一、課程基本資料")

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input(
        "課程主題",
        placeholder="例如：台灣傳統市場、日常購物、交通"
    )

    level = st.selectbox(
        "華語程度",
        ["初級 A1", "初級 A2", "中級 B1", "中級 B2", "高級 C1", "不限"]
    )

    duration = st.selectbox(
        "課程時間",
        ["30 分鐘", "50 分鐘", "60 分鐘", "90 分鐘", "120 分鐘"]
    )

with col2:
    student_count = st.number_input(
        "學生人數",
        min_value=1,
        max_value=50,
        value=10
    )

    student_type = st.selectbox(
        "學生類型",
        [
            "成人華語學習者",
            "兒童華語學習者",
            "青少年華語學習者",
            "大學華語學習者",
            "其他"
        ]
    )

    teaching_mode = st.selectbox(
        "教學方式",
        ["實體課程", "線上課程", "混合式教學"]
    )

st.header("二、教學內容設定")

learning_goal = st.text_area(
    "教學目標",
    placeholder="例如：學生能夠使用中文詢問商品價格，並進行簡單購物對話。"
)

vocabulary = st.text_area(
    "指定生詞（可留空）",
    placeholder="例如：市場、價格、便宜、多少錢"
)

grammar = st.text_area(
    "指定語法點（可留空）",
    placeholder="例如：多少、想要、可以……嗎？"
)

culture = st.text_input(
    "文化教學內容（可留空）",
    placeholder="例如：台灣傳統市場文化"
)

st.header("三、教學活動設定")

activities = st.multiselect(
    "希望包含的教學活動",
    [
        "暖身活動",
        "生詞教學",
        "語法教學",
        "聽力練習",
        "口說練習",
        "閱讀練習",
        "寫作練習",
        "角色扮演",
        "資訊差活動",
        "文化介紹",
        "課堂評量"
    ],
    default=["暖身活動", "生詞教學", "語法教學", "口說練習", "課堂評量"]
)

materials = st.text_input(
    "可使用的教學資源（可留空）",
    placeholder="例如：投影片、圖片、影片、學習單"
)

extra = st.text_area(
    "其他教學需求",
    placeholder="例如：希望活動活潑、有互動性，並且讓學生有充分的口說練習。"
)

st.header("四、產生教案")

if st.button("產生華語教案提示詞", type="primary"):

    if not topic.strip():
        st.error("請先輸入課程主題。")

    else:
        activity_text = "、".join(activities) if activities else "請依照教學目標自行安排"

        prompt = f"""
你是一位具有豐富經驗的華語文教師、課程設計者與教材編寫專家。

請根據以下資料，設計一份完整、實用且可直接用於課堂的華語教學教案。

【一、課程基本資料】
課程主題：{topic}
華語程度：{level}
課程時間：{duration}
學生人數：{student_count}
學生類型：{student_type}
教學方式：{teaching_mode}

【二、教學目標與內容】
教學目標：{learning_goal if learning_goal else "請依課程主題自行設定具體學習目標"}
指定生詞：{vocabulary if vocabulary else "請依程度與主題選擇適合生詞"}
指定語法：{grammar if grammar else "請依程度與主題選擇適合語法"}
文化內容：{culture if culture else "可視課程主題安排適當文化內容"}

【三、教學活動】
指定活動：{activity_text}
教學資源：{materials if materials else "請推薦適合的教學資源"}
其他需求：{extra if extra else "無"}

【四、教案編寫要求】

請依照以下架構產生：

1. 課程基本資料
   - 課程名稱
   - 教學對象
   - 教學時間
   - 教學目標

2. 教學重點
   - 生詞重點
   - 語法重點
   - 溝通功能
   - 文化重點

3. 教學流程表
   請使用表格呈現：
   - 教學階段
   - 教學時間
   - 教師活動
   - 學生活動
   - 教學資源
   - 教學目的

4. 教學活動詳細設計
   - 暖身活動
   - 生詞與語法教學
   - 聽說讀寫練習
   - 溝通活動
   - 綜合應用

5. 教師教學指引
   - 教師引導語
   - 教學注意事項
   - 學生可能遇到的困難
   - 教師回饋方式

6. 學習評量
   - 評量方式
   - 評量標準
   - 學習成果檢核

7. 課後延伸
   - 課後作業
   - 延伸活動
   - 學習建議

【五、重要原則】
- 教學內容必須符合指定華語程度。
- 教學活動應符合學生年齡與學習需求。
- 所有活動時間加總必須符合課程總時間。
- 教學目標必須具體且可以評量。
- 教案應具有實際操作性。
- 請以清楚的表格及分段方式呈現。
- 不要只列出活動名稱，必須提供具體操作步驟。

請產生完整教案。
"""

        st.success("教案生成提示詞已完成！")

        st.subheader("課程設定摘要")
        st.write(f"**主題：** {topic}")
        st.write(f"**程度：** {level}")
        st.write(f"**課程時間：** {duration}")
        st.write(f"**教學方式：** {teaching_mode}")

        st.subheader("完整教案生成提示詞")

        st.text_area(
            "提示詞內容",
            value=prompt,
            height=500
        )

        st.download_button(
            "下載教案提示詞 TXT",
            data=prompt,
            file_name="chinese_lesson_plan_prompt.txt",
            mime="text/plain"
        )

        st.caption(
            "本工具負責整理教學條件並產生提示詞；"
            "完整教案內容需交由 ChatGPT 等 AI 工具生成。"
        )

st.divider()
st.caption("AI 華語備課系統｜工具06 AI 華語教案生成器")
