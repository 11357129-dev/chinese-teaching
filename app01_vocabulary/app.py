import streamlit as st
from textwrap import dedent

st.set_page_config(page_title="生詞簡報製作提示詞生成器", page_icon="📚", layout="centered")
st.title("📚 生詞簡報製作提示詞生成器")
st.caption("AI 華語備課助手｜工具 01")
st.write("輸入教學條件，產生華語生詞簡報的完整提示詞。若已設定 AI API，也可以直接生成簡報內容。")

with st.form("vocabulary_form"):
    level = st.selectbox("學生程度", ["TOCFL A1", "TOCFL A2", "TOCFL B1", "TOCFL B2", "自訂程度"])
    custom_level = st.text_input("請輸入自訂程度") if level == "自訂程度" else ""
    topic = st.text_input("教學主題", placeholder="例如：台灣傳統市場")
    words = st.text_area("生詞（每個詞語以逗號或換行分隔）", placeholder="例如：攤販、蔬菜、價錢、便宜、購買", height=120)
    slide_count = st.slider("簡報頁數", 5, 20, 10)
    include_pinyin = st.checkbox("加入漢語拼音", value=True)
    include_examples = st.checkbox("每個生詞提供生活化例句", value=True)
    include_exercises = st.checkbox("加入課堂練習", value=True)
    use_ai = st.checkbox("使用 AI 直接生成簡報內容（需要設定 API 金鑰）", value=False)
    submitted = st.form_submit_button("產生教學內容", type="primary", use_container_width=True)

def make_prompt(level_value, topic_value, word_list, count, pinyin, examples, exercises):
    words_text = "、".join(word_list)
    return dedent(f'''
    你是一位具有華語文教學專業知識的教師，請協助製作一份華語生詞教學簡報。
    【教學設定】
    - 學生程度：{level_value}
    - 教學主題：{topic_value}
    - 生詞：{words_text}
    - 簡報頁數：約 {count} 頁
    - 是否加入漢語拼音：{"是" if pinyin else "否"}
    - 是否提供生活化例句：{"是" if examples else "否"}
    - 是否加入課堂練習：{"是" if exercises else "否"}
    【製作要求】
    1. 使用繁體中文，內容符合指定學生程度。
    2. 每個生詞說明詞性、適合該程度的詞義及使用情境。
    3. 例句自然、正確，並符合台灣華語使用情境。
    4. 建議每頁簡報的標題、文字內容及圖片方向。
    5. 教學順序由簡單到複雜。
    6. 若詞語有多種意思，請指出適合本課教授的意思，不要自行假設課文語境。
    7. 最後提供簡短複習或課堂活動。
    【輸出格式】
    逐頁列出投影片標題、投影片文字、教師講解建議、圖片／視覺素材建議。
    最後附上教師檢核提醒，標示需要教師確認的詞義或例句。
    ''').strip()

if submitted:
    level_value = custom_level.strip() if level == "自訂程度" else level
    word_list = [w.strip() for w in words.replace("，", ",").replace("\n", ",").split(",") if w.strip()]
    if not topic.strip():
        st.error("請先填寫教學主題。")
    elif not word_list:
        st.error("請至少輸入一個生詞。")
    elif not level_value:
        st.error("請填寫學生程度。")
    else:
        prompt = make_prompt(level_value, topic.strip(), word_list, slide_count, include_pinyin, include_examples, include_exercises)
        st.session_state["vocab_prompt"] = prompt
        st.session_state["vocab_ai_result"] = ""
        if use_ai:
            try:
                from openai import OpenAI
                api_key = st.secrets.get("OPENAI_API_KEY", "")
                model = st.secrets.get("OPENAI_MODEL", "gpt-6.3-astra")
                if not api_key:
                    st.warning("尚未設定 OPENAI_API_KEY。先顯示可複製的提示詞；完成 Secrets 設定後即可使用 AI 生成。")
                else:
                    client = OpenAI(api_key=api_key)
                    with st.spinner("AI 正在整理生詞教學簡報，請稍候……"):
                        response = client.responses.create(model=model, instructions="你是專業的台灣華語教師與教材設計者。請嚴謹完成任務；不確定的資訊要標示，不可捏造教材來源。", input=prompt)
                    st.session_state["vocab_ai_result"] = response.output_text
            except Exception as exc:
                st.error("AI 生成時發生問題。請確認 API 金鑰、模型設定及 API 帳務狀態。")
                st.caption(f"錯誤資訊：{exc}")

if st.session_state.get("vocab_prompt"):
    st.divider()
    st.subheader("① 可複製的 AI 提示詞")
    st.text_area("提示詞內容", st.session_state["vocab_prompt"], height=360)
    st.download_button("下載提示詞 TXT", st.session_state["vocab_prompt"], "生詞簡報提示詞.txt", "text/plain")

if st.session_state.get("vocab_ai_result"):
    st.divider()
    st.subheader("② AI 生成的簡報內容")
    st.markdown(st.session_state["vocab_ai_result"])
    st.download_button("下載生成內容 TXT", st.session_state["vocab_ai_result"], "生詞教學簡報內容.txt", "text/plain")

st.divider()
st.info("教學提醒：AI 生成內容是備課初稿，請教師確認詞義、詞性、拼音、例句及學生程度是否正確。")
