import streamlit as st

st.set_page_config(
    page_title="生詞圖像／影片提示詞生成器",
    page_icon="🖼️",
    layout="centered",
)

st.markdown("""
<style>
.main .block-container {max-width: 920px; padding-top: 2rem; padding-bottom: 3rem;}
div.stButton > button[kind="primary"] {
    background: #49658f; color: white; border: 0; border-radius: 9px;
}
</style>
""", unsafe_allow_html=True)

st.title("🖼️ 生詞圖像／影片提示詞生成器")
st.caption("AI 華語備課助手｜工具 03")
st.write("輸入華語生詞與教學條件，產生適合圖像或短影片生成工具使用的提示詞，協助教師製作詞彙視覺教材。")

with st.form("visual_prompt_form"):
    st.subheader("一、生詞與學習者設定")
    level = st.selectbox(
        "學生程度",
        ["TOCFL A1", "TOCFL A2", "TOCFL B1", "TOCFL B2", "初級（未指定 TOCFL）", "中級（未指定 TOCFL）", "高級（未指定 TOCFL）"],
    )
    words = st.text_area(
        "教學生詞",
        placeholder="例如：市場、買菜、便宜、秤重。每個詞語可用逗號或換行分隔。",
        height=110,
    )
    learner_background = st.text_input(
        "學生背景（選填）",
        placeholder="例如：以英語為母語的成人華語學習者",
    )
    topic = st.text_input(
        "教學主題／生活情境（選填）",
        placeholder="例如：台灣傳統市場、搭乘捷運、餐廳點餐",
    )

    st.subheader("二、視覺素材設定")
    media_type = st.radio("素材類型", ["單張圖像", "連續情境圖（故事分鏡）", "短影片"], horizontal=True)
    col1, col2 = st.columns(2)
    with col1:
        visual_style = st.selectbox(
            "視覺風格",
            ["寫實攝影風格", "溫暖手繪插畫", "簡潔扁平插畫", "兒童繪本風格", "3D 立體動畫風格", "教材資訊圖表風格"],
        )
        aspect = st.selectbox("畫面比例", ["16:9 橫式", "1:1 正方形", "4:3 橫式", "9:16 直式"])
    with col2:
        scene_count = st.selectbox("畫面數量／分鏡數", ["1", "2", "3", "4", "5", "6"], index=2)
        detail = st.selectbox("畫面細節", ["簡單、主體明確", "適中、包含生活背景", "豐富、呈現完整情境"])

    st.subheader("三、教學呈現需求")
    c1, c2 = st.columns(2)
    with c1:
        show_word = st.checkbox("在畫面中呈現繁體中文生詞", value=False)
        show_pinyin = st.checkbox("附上漢語拼音", value=False)
        show_meaning = st.checkbox("附上簡短詞義提示", value=False)
    with c2:
        avoid_translation = st.checkbox("避免直接出現英文翻譯", value=True)
        one_concept = st.checkbox("每個畫面聚焦一個詞義", value=True)
        classroom_safe = st.checkbox("適合一般課堂使用、內容健康", value=True)

    extra = st.text_area(
        "其他需求（選填）",
        placeholder="例如：人物設定為台灣市場攤商與顧客；畫面不要出現簡體字；避免文字變形。",
        height=85,
    )

    submitted = st.form_submit_button("✨ 產生視覺素材提示詞", type="primary", use_container_width=True)

if submitted:
    if not words.strip():
        st.error("請至少輸入一個教學生詞。")
    else:
        word_list = [w.strip() for w in words.replace("，", ",").replace("、", ",").replace("\n", ",").split(",") if w.strip()]
        media_instruction = {
            "單張圖像": "為每個生詞設計清楚、單一且容易辨識的教學圖像。若有多個生詞，請逐詞分開產出，不要把所有詞塞在同一張圖中。",
            "連續情境圖（故事分鏡）": f"設計 {scene_count} 格連續情境分鏡，角色、服裝、場景與物件在各格保持一致；每格呈現清楚的動作或情境，並能協助理解生詞。",
            "短影片": f"設計一段短影片的生成提示詞，建議長度約 5–10 秒，並規劃 {scene_count} 個鏡頭／畫面。描述主體動作、場景、鏡頭變化及結尾畫面，保持角色與物件一致。",
        }[media_type]

        text_options = []
        if show_word:
            text_options.append("若影像工具能穩定生成文字，才在畫面中加入正確的繁體中文生詞；否則保留乾淨留白，供教師後製加字。")
        else:
            text_options.append("畫面不要生成任何文字、字幕、標籤、浮水印或標誌，讓教師能自行加上正確詞語。")
        if show_pinyin:
            text_options.append("如需拼音，請使用正確的漢語拼音與聲調符號；若無法保證文字正確，請留白供教師後製。")
        if show_meaning:
            text_options.append("可預留簡短詞義提示的位置，但不要擅自加入不確定的文字。")
        if avoid_translation:
            text_options.append("不要出現英文翻譯或其他語言文字。")
        if one_concept:
            text_options.append("每個畫面只聚焦一個主要詞義，避免多個概念混在一起。")
        if classroom_safe:
            text_options.append("內容適合一般華語課堂與不同年齡學習者，避免危險、歧視或令人不適的呈現。")

        prompt = f"""# 華語生詞視覺教材生成任務

請扮演熟悉華語文教學、第二語言詞彙習得與教育視覺設計的教材設計師。請根據以下資料，製作能幫助華語學習者理解詞義的視覺素材。

## 一、教學條件
- 學生程度：{level}
- 學生背景：{learner_background.strip() or "一般華語學習者"}
- 教學主題／情境：{topic.strip() or "依各生詞選擇最自然、容易理解的生活情境"}
- 生詞清單：{", ".join(word_list)}
- 素材類型：{media_type}
- 視覺風格：{visual_style}
- 畫面比例：{aspect}
- 畫面細節：{detail}

## 二、素材設計指示
{media_instruction}

## 三、教學設計原則
1. 圖像必須呈現生詞最常見、最適合本程度學習者理解的詞義。
2. 使用具體、可觀察的物件、人物或動作呈現詞義，避免只用抽象符號。
3. 情境應符合台灣常見生活經驗，除非教學主題另有指定。
4. 不要把不同詞義混為一談；若生詞有多種常見意思，請先指出本次採用的意思。
5. 視覺內容應有明確主體、乾淨背景及良好辨識度。
6. 若是連續分鏡或影片，請保持人物外觀、服裝、場景與主要物件一致。
7. 不要為了畫面豐富而加入與詞義無關的物件。

## 四、文字與畫面要求
{chr(10).join("- " + x for x in text_options)}

## 五、請依序輸出
1. 生詞與本次採用詞義的簡短確認。
2. 每個生詞的視覺構想與教學用途。
3. 可直接貼入圖像／影片生成工具的完整提示詞。
4. 建議的負面提示詞（例如：錯字、簡體字、模糊主體、額外肢體、不一致角色、浮水印等）。
5. 教師後製提醒：哪些文字適合另外使用簡報軟體加入。

## 六、其他需求
{extra.strip() or "無"}

請使用繁體中文說明。提示詞要具體、可執行，並確保視覺呈現能支持詞義理解，而不只是裝飾教材。
"""
        st.session_state["visual_prompt"] = prompt

if "visual_prompt" in st.session_state:
    st.divider()
    st.subheader("📄 生成結果")
    st.success("已成功產生視覺素材提示詞！請複製到支援圖像或影片生成的 AI 工具使用。")
    st.text_area("完整提示詞", value=st.session_state["visual_prompt"], height=520)
    st.download_button(
        "⬇️ 下載提示詞 TXT",
        data=st.session_state["visual_prompt"],
        file_name="生詞圖像影片生成提示詞.txt",
        mime="text/plain",
        use_container_width=True,
    )
    st.caption("本工具目前產生可複製、可下載的提示詞，不會直接生成圖像或影片，也不需要 API 金鑰。")

st.divider()
st.caption("AI 華語備課助手｜工具 03。請教師確認圖像與生詞詞義相符，並留意 AI 生成文字可能出現錯誤。")
