
import streamlit as st
import fitz
import docx
import re
from collections import Counter
from io import BytesIO
from datetime import datetime

st.set_page_config(
    page_title="AI 華語教材比對工具",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI 華語教材比對工具")
st.caption("上傳不同華語教材，整理內容並產生教材比較分析提示詞。")

st.info("目前支援文字型 PDF 與 DOCX Word 文件。掃描圖片型 PDF 暫不支援。")

def extract_pdf(file):
    text = ""
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    for page in pdf:
        text += page.get_text() + "\n"
    return text

def extract_docx(file):
    document = docx.Document(BytesIO(file.read()))
    text = "\n".join(p.text for p in document.paragraphs)

    for table in document.tables:
        for row in table.rows:
            text += "\n" + " | ".join(cell.text for cell in row.cells)

    return text

def extract_text(file):
    if file.name.lower().endswith(".pdf"):
        return extract_pdf(file)
    elif file.name.lower().endswith(".docx"):
        return extract_docx(file)
    return ""

def clean_text(text):
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def make_prompt(name1, text1, name2, text2, topics, level, purpose):
    topic_text = "、".join(topics)

    return f"""
# 華語教材比較分析任務

請你扮演一位具有華語文教學與教材評鑑經驗的專業教師。

## 一、分析目的
{purpose}

## 二、教材基本資料
教材一：{name1}
教材二：{name2}
學生程度：{level}

## 三、比較項目
{topic_text}

## 四、教材一內容
{name1}

{text1[:15000]}

## 五、教材二內容
{name2}

{text2[:15000]}

## 六、分析要求

請依照以下方式進行比較：

1. 分別整理兩套教材的內容特色。
2. 依照指定比較項目逐項分析。
3. 找出兩套教材的相同點與差異。
4. 引用教材中實際出現的內容作為分析依據。
5. 如果教材沒有提供相關資訊，請標示「教材中未明確呈現」，不要自行推測。
6. 不要只做表面描述，請說明差異對華語教學可能造成的影響。

## 七、報告格式

一、教材基本資料
二、教材內容概述
三、各項目比較表
四、相同點分析
五、差異分析
六、教學應用與選用建議
七、整體比較結論

請使用繁體中文，採用清楚、客觀、具學術性的表達方式。
"""

st.header("一、上傳教材")

col1, col2 = st.columns(2)

with col1:
    st.subheader("教材一")
    file1 = st.file_uploader(
        "上傳第一份教材",
        type=["pdf", "docx"],
        key="file1"
    )
    name1 = st.text_input(
        "教材一名稱",
        placeholder="例如：當代中文課程第一冊",
        key="name1"
    )

with col2:
    st.subheader("教材二")
    file2 = st.file_uploader(
        "上傳第二份教材",
        type=["pdf", "docx"],
        key="file2"
    )
    name2 = st.text_input(
        "教材二名稱",
        placeholder="例如：時代華語第一冊",
        key="name2"
    )

st.divider()

st.header("二、設定比較條件")

level = st.selectbox(
    "學生程度",
    ["初級", "中級", "高級", "初中級", "中高級", "不限"]
)

topics = st.multiselect(
    "選擇教材比較項目",
    ["生詞", "語法", "課文內容", "文化內容", "練習活動", "教學安排"],
    default=["生詞", "語法", "課文內容", "文化內容"]
)

purpose = st.text_area(
    "比較目的",
    placeholder="例如：比較兩套教材在初級華語教學中的內容安排與適用性。",
    height=100
)

st.divider()

st.header("三、產生教材比較分析提示詞")

if st.button("📊 開始整理教材並產生提示詞", type="primary", use_container_width=True):

    if not file1 or not file2:
        st.error("請先上傳兩份教材。")

    elif not name1.strip() or not name2.strip():
        st.error("請填寫兩份教材的名稱。")

    elif not topics:
        st.error("請至少選擇一項比較項目。")

    else:
        try:
            with st.spinner("正在讀取教材內容……"):
                text1 = clean_text(extract_text(file1))
                text2 = clean_text(extract_text(file2))

            if not text1 or not text2:
                st.error("教材沒有讀取到文字，請確認檔案是否為文字型 PDF 或有效 DOCX。")

            else:
                prompt = make_prompt(
                    name1, text1,
                    name2, text2,
                    topics, level, purpose
                )

                st.session_state["prompt"] = prompt
                st.session_state["text1"] = text1
                st.session_state["text2"] = text2
                st.session_state["name1"] = name1
                st.session_state["name2"] = name2

                st.success("教材讀取成功！已產生比較分析提示詞。")

        except Exception as e:
            st.error(f"讀取教材時發生錯誤：{e}")

if "prompt" in st.session_state:

    st.divider()
    st.header("四、教材整理結果")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            st.session_state["name1"] + " 字元數",
            f"{len(st.session_state['text1']):,}"
        )

    with col2:
        st.metric(
            st.session_state["name2"] + " 字元數",
            f"{len(st.session_state['text2']):,}"
        )

    with st.expander("查看教材一擷取文字"):
        st.text(st.session_state["text1"][:5000])

    with st.expander("查看教材二擷取文字"):
        st.text(st.session_state["text2"][:5000])

    st.header("五、教材比較分析提示詞")

    st.text_area(
        "產生的完整提示詞",
        value=st.session_state["prompt"],
        height=400
    )

    st.download_button(
        "⬇️ 下載教材比較提示詞 TXT",
        data=st.session_state["prompt"],
        file_name="教材比較分析提示詞.txt",
        mime="text/plain",
        use_container_width=True
    )

st.divider()

st.caption("AI 華語備課系統｜第四個工具：教材比對工具")
st.caption("提醒：上傳教材僅在目前操作期間處理，不會永久保存。")
