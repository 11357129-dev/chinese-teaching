
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Information Gap 工作單生成器",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Information Gap 工作單生成器")
st.write("製作華語課堂資訊差活動，讓學生透過提問與交流完成任務。")

st.info(
    "本工具會依照教師設定產生 A、B 兩份資訊不同的工作單，"
    "並提供教師版答案與 AI 活動設計提示詞。"
)

st.header("一、活動基本設定")

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input(
        "活動主題",
        placeholder="例如：週末計畫、購物、問路、餐廳點餐"
    )

    level = st.selectbox(
        "華語程度",
        ["初級 A1", "初級 A2", "中級 B1", "中級 B2", "高級 C1", "不限"]
    )

    activity_time = st.selectbox(
        "活動時間",
        ["10 分鐘", "15 分鐘", "20 分鐘", "30 分鐘", "40 分鐘"]
    )

with col2:
    student_count = st.selectbox(
        "分組方式",
        ["兩人一組", "三人一組", "四人一組"]
    )

    language = st.selectbox(
        "工作單語言",
        ["繁體中文", "簡體中文", "中文＋英文提示"]
    )

    question_count = st.slider(
        "預計需要交換的資訊數量",
        min_value=3,
        max_value=12,
        value=6
    )

st.header("二、語言與活動內容")

grammar = st.text_input(
    "指定語法點（可留空）",
    placeholder="例如：想、要、可以、正在……"
)

vocabulary = st.text_input(
    "指定生詞（可留空）",
    placeholder="例如：星期、時間、地點、交通工具"
)

activity_type = st.selectbox(
    "活動類型",
    [
        "資訊表格填空",
        "尋找不同",
        "行程安排",
        "人物資料交換",
        "地圖資訊交換",
        "日常生活情境對話",
        "自由設計"
    ]
)

extra_requirements = st.text_area(
    "其他活動要求",
    placeholder="例如：希望學生練習詢問時間，並使用完整句子回答。"
)

st.header("三、產生工作單")

if st.button("產生 Information Gap 工作單", type="primary"):

    if not topic.strip():
        st.error("請先輸入活動主題。")

    else:
        prompt = f"""
你是一位專業的華語文教師與教材設計者。

請依照以下條件，設計一份 Information Gap（資訊差）教學活動。

【活動設定】
活動主題：{topic}
華語程度：{level}
活動時間：{activity_time}
分組方式：{student_count}
工作單語言：{language}
活動類型：{activity_type}
資訊交換數量：{question_count}

【語言要求】
指定語法：{grammar if grammar else "請依程度自行選擇合適語法"}
指定生詞：{vocabulary if vocabulary else "請依主題自行選擇合適生詞"}
其他要求：{extra_requirements if extra_requirements else "無"}

【製作要求】

一、活動說明
1. 說明活動目標。
2. 說明學生如何進行活動。
3. 提供必要的提問句型。

二、學生 A 工作單
1. 提供學生 A 專屬資訊。
2. 部分資訊必須留白。
3. 不可直接提供學生 B 才知道的資訊。

三、學生 B 工作單
1. 提供學生 B 專屬資訊。
2. 留白位置必須與學生 A 不同。
3. 不可直接提供學生 A 才知道的資訊。

四、教師答案
1. 提供完整資訊表格。
2. 列出所有正確答案。
3. 說明學生應該交換哪些資訊。

五、教學建議
1. 提供活動流程。
2. 提供教師引導語。
3. 提供常見錯誤與修正建議。

【重要原則】
- A、B 工作單必須存在真正的資訊差。
- 學生必須透過互相詢問才能完成任務。
- 不可讓 A、B 兩份工作單出現完全相同的資訊。
- 語言難度必須符合指定程度。
- 內容應自然、實用，適合華語課堂。
- 請以清楚的表格呈現工作單。

請直接產生完整教材。
"""

        st.success("已成功產生活動設計提示詞！")

        st.subheader("活動設定")
        st.write(f"**主題：** {topic}")
        st.write(f"**程度：** {level}")
        st.write(f"**活動類型：** {activity_type}")

        st.subheader("AI 工作單生成提示詞")
        st.text_area(
            "完整提示詞",
            value=prompt,
            height=450
        )

        st.download_button(
            label="下載 TXT 提示詞",
            data=prompt,
            file_name="information_gap_prompt.txt",
            mime="text/plain"
        )

        st.caption(
            "提示：目前版本負責產生完整教材設計提示詞。"
            "將提示詞交給 ChatGPT 等 AI 工具，即可進一步產生 A、B 工作單與教師答案。"
        )

st.divider()
st.caption("AI 華語備課系統｜工具05 Information Gap 工作單生成器")
