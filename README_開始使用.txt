AI 華語備課助手｜第一階段 starter 專案

本專案包含：
- index.html：GitHub Pages 整合首頁
- assets/style.css：首頁樣式
- app01_vocabulary/app.py：生詞簡報製作提示詞生成器
- requirements.txt：Python 套件清單

A. 上傳 GitHub
1. 登入 GitHub，建立 Repository，建議名稱 ai-chinese-teaching。
2. 將本資料夾內所有檔案與資料夾上傳至 Repository 根目錄。
3. 確認 index.html 位於最外層。

B. 部署首頁 GitHub Pages
1. Repository -> Settings -> Pages。
2. Source 選 Deploy from a branch。
3. Branch 選 main，資料夾選 /(root)，按 Save。
4. 等待發布，網址格式通常是 https://你的帳號.github.io/ai-chinese-teaching/

C. 部署第一個 Streamlit 工具
1. 開啟 https://share.streamlit.io/，使用 GitHub 登入。
2. 點 Create app，選擇你的 Repository 與 main 分支。
3. Main file path 輸入 app01_vocabulary/app.py。
4. 點 Deploy。

D. 設定 AI API（可以稍後再做）
沒有 API 金鑰時，工具仍可產生可複製的提示詞。
若要直接由 AI 生成簡報內容，需設定可用的 API 金鑰與帳務。
在 Streamlit App 設定的 Secrets 中加入：
OPENAI_API_KEY = "你的API金鑰"
OPENAI_MODEL = "gpt-6.3-astra"
請勿將真正的 API 金鑰寫進程式碼或公開 GitHub，也不要貼在聊天訊息中。

E. 更新首頁工具連結
部署 Streamlit 後，複製工具網址。在 index.html 搜尋
https://YOUR-APP01-URL.streamlit.app
換成實際網址，再更新 GitHub 上的 index.html。

目前另外七個工具只是規劃卡片，尚未完成，不可當成已完成的應用程式。
遇到錯誤時，可提供錯誤畫面協助排除；請先遮住金鑰及個人資訊。
