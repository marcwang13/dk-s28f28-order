# DAKINE S28/F28 經銷線上訂貨

照 SUN DAY RED FW27 訂貨系統的架構做的 Dakine 版本。

- `index.html`：下單頁（商品資料在 `data.js`，款式圖縮圖在 `imgs.js`，大圖在 `big/`）
- `config.js`：收單網址設定（`SUBMIT_URL`）。留空時為「傳單模式」
- `apps-script/Code.gs`：貼到 Google 試算表的 Apps Script，部署成網頁應用程式後收單

商品資料來源：S28_F28_ADVENTURE_LIFESTYLE_TRAVEL_SURF_BIKE 型錄（61 頁，含生活系列、Value Channel、旅行、帽款、衝浪、單車）。
台灣建議售價目前留空，網站顯示「售價待確認」。型錄上的美金價格不放進網站。
