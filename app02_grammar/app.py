import streamlit as st

st.set_page_config(page_title="語法點簡報製作提示詞生成器", page_icon="📘", layout="centered")

st.markdown("""
<style>
.main .block-container {max-width: 920px; padding-top: 2rem;}
div.stButton > button[kind="primary"] {background:#49658f;color:white;border:0;border-radius:9px;}
</style>
""", unsafe_allow_html=True)

st.title("📘 語法點簡報製作提示詞生成器")
st.caption("AI 華語備課助手｜工具 02")
st.write("結合教師備課分析與學生學習簡報，將華語語法點轉化為清楚、循序且生活化的教學內容。")

with st.form("grammar_form"):
    st.subheader("一、學習者與課程設定")
    level = st.selectbox("學生程度", ["TOCFL A1", "TOCFL A2", "TOCFL B1", "TOCFL B2", "初級（未指定 TOCFL）", "中級（未指定 TOCFL）", "高級（未指定 TOCFL）"])
    background = st.text_input("學生背景（選填）", placeholder="例如：以英語為母語的成人學習者")
    topic = st.text_input("課程主題／情境（選填）", placeholder="例如：租房、日常生活、台灣傳統市場")
    grammar = st.text_area("要教學的語法點", placeholder="例如：結果補語「完」、經驗助詞「過」、把字句", height=100)
    st.subheader("二、教學規劃")
    c1, c2 = st.columns(2)
    with c1:
        duration = st.selectbox("課程時間", ["15 分鐘", "30 分鐘", "45 分鐘", "50 分鐘", "60 分鐘", "90 分鐘"])
        slides = st.slider("簡報頁數", 5, 20, 10)
    with c2:
        language = st.selectbox("教學語言", ["以中文為主", "中文搭配英文輔助", "以英文解釋、中文示例"])
        difficulty = st.selectbox("內容難度", ["符合學生程度", "稍有挑戰、適度延伸", "複習與統整"])
    st.subheader("三、希望包含的內容")
    a, b = st.columns(2)
    with a:
        teacher = st.checkbox("教師備課分析（目標、先備知識、教學步驟）", True)
        form = st.checkbox("語法形式與句型結構", True)
        meaning = st.checkbox("語法意義與使用情境", True)
        errors = st.checkbox("常見錯誤與易混淆比較", True)
    with b:
        examples = st.checkbox("分級例句與情境對話", True)
        practice = st.checkbox("理解、替換及產出練習", True)
        assessment = st.checkbox("課堂檢核與學習評量", True)
        homework = st.checkbox("課後延伸或作業", False)
    extra = st.text_area("其他需求（選填）", placeholder="例如：使用繁體中文、例句貼近台灣生活、避免超出 A2 程度的詞彙。")
    submitted = st.form_submit_button("✨ 產生完整備課提示詞", type="primary", use_container_width=True)

if submitted:
    if not grammar.strip():
        st.error("請至少輸入一個要教學的語法點。")
    else:
        items = []
        choices = [
            (teacher, "教師備課分析：教學目標、先備知識、教學流程與時間分配"),
            (form, "語法形式與句型結構：語序、句型公式及必要限制"),
            (meaning, "語法意義與使用情境：語用功能、使用場合及相近形式差異"),
            (errors, "常見錯誤與易混淆比較：錯誤例句、修正方式及說明"),
            (examples, "分級例句與情境對話：自然且符合學生程度"),
            (practice, "理解、替換及產出練習：由控制式練習逐步進入溝通任務，附參考答案"),
            (assessment, "課堂檢核與學習評量：可觀察的檢核題或評量規準"),
            (homework, "課後延伸或作業：可在真實生活中完成的延伸任務"),
        ]
        for enabled, label in choices:
            if enabled:
                items.append("- " + label)
        prompt = f"""# AI 華語語法教學簡報與教師備課設計任務

請扮演具備第二語言習得、華語文教學及教材編寫經驗的華語教師培訓專家，設計一份同時服務「教師備課」與「學生學習」的華語語法教學簡報。

## 一、課程基本資料
- 學生程度：{level}
- 學生背景：{background or "未指定，請以一般華語學習者設計"}
- 課程主題／情境：{topic or "請依語法點設計貼近生活的情境"}
- 教學語法點：{grammar}
- 課程時間：{duration}
- 簡報頁數：約 {slides} 頁
- 教學語言：{language}
- 內容難度：{difficulty}

## 二、設計原則
1. 語法解釋、例句、詞彙與練習必須符合指定程度。
2. 使用繁體中文，說明清楚，避免只堆疊學術術語。
3. 兼顧語法形式、意義與語用功能，指出必要的使用限制。
4. 例句自然、正確，符合台灣常見語境，避免翻譯腔。
5. 易混淆語法請以表格或對照方式說明。
6. 不確定的規則請標示需教師確認，不要編造規則或來源。

## 三、需要包含的內容
{chr(10).join(items) if items else "- 基本語法說明、例句與簡短練習"}

## 四、簡報輸出格式
請逐頁列出簡報內容，每頁包含：
- 頁碼與頁面標題
- 學生看得到的精簡簡報文字
- 教師備課備註（講解重點、引導問題或教學提醒）
- 建議的例句、情境或視覺呈現方式

建議安排：課程導入、學習目標、語法形式、語法意義、例句觀察、引導歸納、控制式練習、溝通任務、學習檢核與總結。請依語法點特性調整。

## 五、練習題要求
題目須有清楚指示且符合程度，可包含選擇、填空、句子重組、情境回應或口語任務；請提供參考答案及簡短解析。

## 六、其他需求
{extra or "無"}

## 七、品質檢查
請檢查語法解釋是否正確、例句是否自然、程度是否一致、頁數是否合理，以及教師備註與學生簡報內容是否清楚區分。
"""
        st.session_state["grammar_prompt"] = prompt

if "grammar_prompt" in st.session_state:
    st.divider()
    st.subheader("📄 生成結果")
    st.success("已成功產生語法教學提示詞！可複製內容，貼到支援 AI 的聊天工具中使用。")
    st.text_area("完整提示詞", value=st.session_state["grammar_prompt"], height=520)
    st.download_button("⬇️ 下載提示詞 TXT", st.session_state["grammar_prompt"], "語法點簡報備課提示詞.txt", "text/plain", use_container_width=True)
    st.caption("本工具目前產生可複製、可下載的 AI 提示詞；不需要 API 金鑰。")

st.divider()
st.caption("AI 華語備課助手｜工具 02。請教師於使用前檢查語法說明、例句及答案的正確性。")
