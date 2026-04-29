# Flowchart - 食譜收藏夾 (Recipe Hub)

## 1. 使用者流程圖 (User Flow)

這張圖描述了使用者從進入首頁到執行各項功能的完整路徑。

```mermaid
flowchart LR
    Start([使用者開啟網頁]) --> Home[首頁 - 食譜列表]
    Home --> Search{搜尋/篩選}
    Search -->|輸入關鍵字| Home
    
    Home --> Detail[查看食譜詳細內容]
    Detail -->|點擊編輯| EditForm[編輯食譜表單]
    EditForm -->|提交變更| Detail
    Detail -->|點擊刪除| DeleteConfirm{確認刪除？}
    DeleteConfirm -->|是| Home
    
    Home --> Add[新增食譜]
    Add --> AddForm[填寫食譜表單]
    AddForm -->|提交| Home
    
    Detail -->|點擊收藏| Favorite[標記為最愛]
    Favorite --> Detail
```

---

## 2. 系統序列圖 (Sequence Diagram)

這張圖描述了「新增食譜」時，資料如何在系統各元件之間流動。

```mermaid
sequenceDiagram
    actor User as 使用者
    participant Browser as 瀏覽器
    participant Flask as Flask Route
    participant Model as SQLAlchemy/Model
    participant DB as SQLite

    User->>Browser: 填寫食譜名稱、材料、步驟
    Browser->>Flask: POST /recipes/add
    Flask->>Model: 驗證資料並建立 Recipe 物件
    Model->>DB: INSERT INTO recipes (...)
    DB-->>Model: 回傳成功與 ID
    Model-->>Flask: 回傳物件
    Flask-->>Browser: Redirect to / (首頁)
    Browser->>User: 顯示更新後的食譜列表
```

---

## 3. 功能清單與路徑對照表

| 功能 | URL 路徑 | HTTP 方法 | 說明 |
| :--- | :--- | :--- | :--- |
| **首頁列表** | `/` | `GET` | 顯示所有食譜，支援關鍵字搜尋。 |
| **食譜詳情** | `/recipe/<id>` | `GET` | 顯示單一食譜的詳細內容、材料與步驟。 |
| **新增頁面** | `/recipe/add` | `GET` | 顯示新增食譜的空白表單。 |
| **執行新增** | `/recipe/add` | `POST` | 接收表單資料並寫入資料庫。 |
| **編輯頁面** | `/recipe/edit/<id>` | `GET` | 顯示包含舊資料的編輯表單。 |
| **執行編輯** | `/recipe/edit/<id>` | `POST` | 更新資料庫中的食譜資訊。 |
| **執行刪除** | `/recipe/delete/<id>` | `POST` | 從資料庫中移除該食譜。 |
| **切換最愛** | `/recipe/toggle-favorite/<id>` | `POST` | 切換食譜的收藏狀態。 |

---
