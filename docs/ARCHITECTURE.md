# Architecture - 食譜收藏夾 (Recipe Hub)

## 1. 技術架構說明

本專案採用 **Monolithic Architecture (單體架構)**，前端頁面與後端邏輯整合在同一個 Flask 應用程式中。

### 選用技術
- **Framework**: Flask (Python) — 輕量、靈活，適合快速開發中小型應用。
- **Template Engine**: Jinja2 — Flask 內建，能輕鬆將後端數據嵌入 HTML。
- **Database**: SQLite — 檔案型資料庫，無需額外安裝伺服器，適合本練習專案。

### MVC 模式說明
- **Model (模型)**：負責與 SQLite 資料庫溝通，定義食譜、材料、分類等資料結構。
- **View (視圖)**：使用 Jinja2 撰寫的 HTML 模板，負責將資料呈現給使用者。
- **Controller (控制器)**：Flask 的路由函式 (Routes)，負責處理 HTTP 請求、呼叫 Model 並回傳 View。

---

## 2. 專案資料夾結構

```text
recipe_hub/
├── app/
│   ├── __init__.py        # 初始化 Flask App 與資料庫連線
│   ├── models/            # 資料庫模型 (定義資料表結構)
│   │   ├── recipe.py      # 食譜相關資料模型
│   │   └── category.py    # 分類標籤資料模型
│   ├── routes/            # 路由處理 (Controller)
│   │   ├── main.py        # 首頁與搜尋
│   │   └── recipe.py      # 食譜新增、編輯、刪除
│   ├── templates/         # HTML 模板 (View)
│   │   ├── base.html      # 共用外框 (導覽列、頁尾)
│   │   ├── index.html     # 食譜列表頁
│   │   └── recipe_detail.html # 食譜詳細內容頁
│   └── static/            # 靜態資源
│       ├── css/           # 自訂 CSS 樣式
│       └── js/            # 客戶端 JS (如刪除確認)
├── docs/                  # 專案文件
├── instance/              # 存放 SQLite 資料庫檔案 (不進 git)
├── app.py                 # 應用程式啟動點
├── requirements.txt       # 套件清單
└── README.md              # 專案說明
```

---

## 3. 元件關係圖

```mermaid
graph TD
    User((使用者/瀏覽器)) -->|HTTP Request| Routes[Flask Routes / Controller]
    Routes -->|查詢/存取| Models[Models / SQL Alchemy]
    Models -->|CRUD| DB[(SQLite Database)]
    DB -->|回傳資料| Models
    Models -->|傳遞數據| Routes
    Routes -->|渲染渲染數據| Templates[Jinja2 Templates / View]
    Templates -->|HTML| User
```

---

## 4. 關鍵設計決策

1. **模組化路由 (Blueprints)**：將不同功能的路由分開（如 `main` 和 `recipe`），讓程式碼更易於維護與分工。
2. **共用模板 (Template Inheritance)**：使用 `base.html` 統一導覽列與樣式，確保所有頁面的視覺一致性，並減少重複程式碼。
3. **SQLite 預寫日誌 (WAL Mode)**：雖然是單機使用，但開啟 WAL 模式可提升併發讀寫效能。
4. **CSS 隔離**：儘量使用 CSS 變數定義主題色，以便未來更換配色。

---
