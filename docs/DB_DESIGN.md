# Database Design - 食譜收藏夾 (Recipe Hub)

## 1. ER 圖 (Entity-Relationship Diagram)

```mermaid
erDiagram
    RECIPE ||--o{ INGREDIENT : contains
    RECIPE ||--o{ STEP : has
    RECIPE }|--o| CATEGORY : belongs_to

    RECIPE {
        int id PK
        string title
        string description
        string image_url
        boolean is_favorite
        int category_id FK
        datetime created_at
        datetime updated_at
    }

    CATEGORY {
        int id PK
        string name
    }

    INGREDIENT {
        int id PK
        int recipe_id FK
        string name
        string amount
    }

    STEP {
        int id PK
        int recipe_id FK
        int step_number
        text instruction
    }
```

---

## 2. 資料表詳細說明

### RECIPE (食譜表)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | 主鍵，自動遞增 | 是 |
| title | TEXT | 食譜名稱 | 是 |
| description | TEXT | 簡短介紹 | 否 |
| image_url | TEXT | 食譜圖片連結 | 否 |
| is_favorite | BOOLEAN | 是否收藏為最愛 (0/1) | 是 |
| category_id | INTEGER | 所屬分類 ID (外鍵) | 否 |
| created_at | DATETIME | 建立時間 | 是 |
| updated_at | DATETIME | 最後更新時間 | 是 |

### CATEGORY (分類表)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | 主鍵，自動遞增 | 是 |
| name | TEXT | 分類名稱 (如：中式、甜點) | 是 |

### INGREDIENT (材料表)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | 主鍵，自動遞增 | 是 |
| recipe_id | INTEGER | 所屬食譜 ID (外鍵) | 是 |
| name | TEXT | 材料名稱 | 是 |
| amount | TEXT | 份量 (如：100g、一匙) | 是 |

### STEP (步驟表)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | 主鍵，自動遞增 | 是 |
| recipe_id | INTEGER | 所屬食譜 ID (外鍵) | 是 |
| step_number | INTEGER | 步驟序號 (1, 2, 3...) | 是 |
| instruction | TEXT | 步驟操作說明 | 是 |

---

## 3. SQL 建表語法

儲存於 `database/schema.sql`：

```sql
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    image_url TEXT,
    is_favorite BOOLEAN DEFAULT 0,
    category_id INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS ingredients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recipe_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    amount TEXT NOT NULL,
    FOREIGN KEY (recipe_id) REFERENCES recipes (id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS steps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recipe_id INTEGER NOT NULL,
    step_number INTEGER NOT NULL,
    instruction TEXT NOT NULL,
    FOREIGN KEY (recipe_id) REFERENCES recipes (id) ON DELETE CASCADE
);
```
