# Route Design - 食譜收藏夾 (Recipe Hub)

## 1. 路由總覽表格

| 功能 | HTTP 方法 | URL 路徑 | 對應模板 | 說明 |
| :--- | :--- | :--- | :--- | :--- |
| **首頁列表** | `GET` | `/` | `index.html` | 顯示所有食譜，支援搜尋 |
| **食譜詳情** | `GET` | `/recipe/<int:id>` | `recipe_detail.html` | 顯示單一食譜的材料與步驟 |
| **新增食譜頁面** | `GET` | `/recipe/add` | `recipe_form.html` | 顯示空白表單 |
| **執行新增** | `POST` | `/recipe/add` | — | 儲存食譜，重導向至詳情頁 |
| **編輯食譜頁面** | `GET` | `/recipe/edit/<int:id>` | `recipe_form.html` | 顯示帶有資料的表單 |
| **執行編輯** | `POST` | `/recipe/edit/<int:id>` | — | 更新食譜，重導向至詳情頁 |
| **執行刪除** | `POST` | `/recipe/delete/<int:id>` | — | 刪除食譜，重導向至首頁 |
| **切換最愛** | `POST` | `/recipe/toggle-favorite/<int:id>` | — | 非同步或同步切換最愛狀態 |

---

## 2. 每個路由的詳細說明

### 首頁列表 (index)
- **輸入**: 查詢參數 `q` (可選)
- **邏輯**: 
  1. 若有 `q`，則模糊搜尋食譜標題。
  2. 否則取出所有食譜。
- **輸出**: 渲染 `index.html`
- **錯誤處理**: 無資料時顯示「尚無食譜」提示。

### 食譜詳情 (recipe_detail)
- **輸入**: URL 參數 `id`
- **邏輯**: 
  1. 根據 `id` 查詢食譜。
  2. 同時關連查詢該食譜的材料與步驟。
- **輸出**: 渲染 `recipe_detail.html`
- **錯誤處理**: 若 ID 不存在回傳 404。

### 新增/編輯食譜 (recipe_form)
- **輸入**: 
  - 表單欄位: `title`, `description`, `image_url`, `category_id`, `ingredients[]`, `steps[]`
- **邏輯**: 
  1. 驗證資料是否完整 (標題必填)。
  2. 寫入 `recipes` 表。
  3. 清除舊的 `ingredients` 與 `steps` 並寫入新的（若是編輯）。
- **輸出**: 成功後重導向至詳情頁。
- **錯誤處理**: 欄位缺失時回傳表單並顯示錯誤訊息。

---

## 3. Jinja2 模板清單

| 檔案路徑 | 繼承自 | 說明 |
| :--- | :--- | :--- |
| `base.html` | — | 包含導覽列、搜尋框、靜態資源引入。 |
| `index.html` | `base.html` | 食譜卡片列表。 |
| `recipe_detail.html` | `base.html` | 完整的材料與步驟展示。 |
| `recipe_form.html` | `base.html` | 新增與編輯共用的表單頁面。 |

---

## 4. 路由骨架程式碼規劃

- `app/routes/main.py`: 處理通用頁面。
- `app/routes/recipe.py`: 處理食譜 CRUD。
