# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <strong>繁體中文</strong> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <a href="README_ja.md">日本語</a> ·
  <a href="README_ko.md">한국어</a> ·
  <a href="README_es.md">Español</a> ·
  <a href="README_fr.md">Français</a> ·
  <a href="README_de.md">Deutsch</a> ·
  <a href="README_pt-BR.md">Português (BR)</a> ·
  <a href="README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**把任何東西放在畫面最上層，或放到所有東西的後面。**

工作時在角落播一段影片。一個時鐘、一張便利貼、今天的天氣。一隻沿著工作列散步、還有自己的家的寵物。
飄在桌面上的雪、讓眼睛休息的濾鏡、簡報時直接畫在螢幕上的筆。FrontEngine 讓它們一直看得到，
而你的滑鼠點擊仍然會落在底下的視窗上。

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [使用說明](https://frontengine.readthedocs.io/en/latest/docs/Zh/zh_index.html)
 · [觀看示範影片](https://youtu.be/fewogcb3b8Y)

![FrontEngine 視窗](../image/FrontEngine.png)

## 目錄

- [安裝](#安裝)
- [五分鐘上手](#五分鐘上手)
- [可以做什麼](#可以做什麼)
- [快速鍵](#快速鍵)
- [預設集與自動化](#預設集與自動化)
- [隱私](#隱私)
- [Windows、macOS 與 Linux](#windowsmacos-與-linux)
- [擴充內容](#擴充內容)
- [給開發者](#給開發者)

## 安裝

| | |
| --- | --- |
| **Steam** | [Steam 上的 FrontEngine](https://store.steampowered.com/app/2793470/FrontEngine/)，附工作坊 |
| **Windows 免安裝版** | 從 [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases) 下載 `FrontEngine-…-windows-x64.zip`，解壓縮後執行 `FrontEngine.exe` |
| **Python** | `pip install frontengine`，再執行 `frontengine` |

需要 Windows 10 或 11、macOS 13 以上，或 Linux。主要支援 Windows，
[有些功能只有 Windows 能用](#windowsmacos-與-linux)。

用 `pip` 安裝需要 Python 3.11 以上。Python 3.14.0 到 3.14.4 不能用，因為 Qt 在上面可能當掉，請用 3.14.5 以上。
`frontengine --preset "Work"` 會在啟動時套用存好的預設集。

## 五分鐘上手

1. **把檔案拖到視窗中間的縮小版螢幕上。** 圖片、影片或 GIF 會馬上出現在真正的螢幕上，就在你放開的位置。
2. **擺好它。** 在縮小版螢幕裡，拖曳可以移動，拉角落可以縮放；右邊可以調不透明度、音量與速度。真正的螢幕會同時跟著變。
3. **清空畫面。** 視窗右上角有 *關閉所有*；在任何地方按 `Ctrl+Shift+F12` 也一樣。

覆蓋層可以蓋住整個螢幕，包括 FrontEngine 自己的視窗。萬一卡住，按 **`F12` 會立刻結束 FrontEngine**
（Windows 可直接使用，macOS 需先授權）。

找不到東西時，按 `Ctrl+K`，輸入你想做的事。

## 可以做什麼

### 把東西放上畫面

- **[影片](https://frontengine.readthedocs.io/en/latest/docs/Zh/video.html)、[圖片](https://frontengine.readthedocs.io/en/latest/docs/Zh/image.html)、[GIF](https://frontengine.readthedocs.io/en/latest/docs/Zh/gif_and_webp.html)**：不透明度自由調整，放在一個或全部螢幕，
  疊在視窗前面或後面。整個資料夾的圖片可以輪流播放。
- **[網頁](https://frontengine.readthedocs.io/en/latest/docs/Zh/web.html)**：例如聊天室或直播。多個網址可以輪流顯示，當成儀表板。
- **[文字](https://frontengine.readthedocs.io/en/latest/docs/Zh/text.html)**：提醒、時鐘、倒數、天氣，或由別的程式持續更新的檔案內容。
- **[背景聲音](https://frontengine.readthedocs.io/en/latest/docs/Zh/sound.html)**，以及雪花、落葉等 **[粒子效果](https://frontengine.readthedocs.io/en/latest/docs/Zh/particle.html)**。
- **[場景](https://frontengine.readthedocs.io/en/latest/docs/Zh/scene.html)**：把上面這些組合起來。用滑鼠排列圖層、加上動畫、放進 3D 模型，再存成一個檔案。
- **[桌布](https://frontengine.readthedocs.io/en/latest/docs/Zh/wallpaper.html)**：自動更換，每個螢幕可以用不同的資料夾，也可以隨音樂變化。

### 養一隻寵物

- **[桌面寵物](https://frontengine.readthedocs.io/en/latest/docs/Zh/pet.html)**：從六個角色挑一個，牠會沿著工作列散步、爬上螢幕邊緣、坐在視窗上。你可以餵牠、摸牠、
  丟球給牠，用 43 件衣物替牠打扮。牠會記得你，也會和你越來越親近。
- **[寵物家園](https://frontengine.readthedocs.io/en/latest/docs/Zh/pet_home.html)**：寵物自己生活的小房子。牠們會睡覺、吃飯、煮菜、玩耍、交朋友，也會工作賺金幣。
  你可以布置房間、換壁紙、完成委託、送牠們去旅行、招待訪客、看季節變換。家園也能沿著桌面下緣顯示。

### 工作得更舒服

- **[專注](https://frontengine.readthedocs.io/en/latest/docs/Zh/focus.html)**：只留下正在用的視窗，其他變暗；或把讓你分心的地方蓋起來。
- **[護眼](https://frontengine.readthedocs.io/en/latest/docs/Zh/screen_care.html)**：色彩濾鏡、閱讀尺、休息提醒，以及模擬色覺辨認障礙者看到的顏色。
- **[小工具](https://frontengine.readthedocs.io/en/latest/docs/Zh/widgets.html)**：便利貼、可匯入行事曆的待辦清單、系統監控、音樂頻譜、正在播放的歌曲。

### 展示與擷取

- **[簡報](https://frontengine.readthedocs.io/en/latest/docs/Zh/presentation.html)**：在螢幕上畫圖、強調游標、顯示按下的鍵、放大、凍結畫面，或打開無限大的白板。
- **[工具](https://frontengine.readthedocs.io/en/latest/docs/Zh/tools.html)**：取色、量測像素與角度、擷取並標註畫面、複製圖片裡的文字、錄成 GIF 或影片、
  讓別的程式視窗保持在最上層，或把一塊畫面當成攝影機送出去。

### 全部都在掌握之中

**[控制中心](https://frontengine.readthedocs.io/en/latest/docs/Zh/control_center.html)** 列出畫面上的每一樣東西，可以個別調淡、靜音、隱藏或關閉，也可以一次處理全部。
在意電池時，一個開關就能降低所有東西的畫質。

## 快速鍵

不管哪個視窗在前面都有效。可以在 *設定 → 快速鍵設定* 修改。

| 快速鍵 | 作用 |
| --- | --- |
| `Ctrl+Shift+F12` | 關閉所有覆蓋層 |
| `Ctrl+Shift+F11`／`F10` | 隱藏／顯示所有覆蓋層 |
| `Ctrl+Shift+F9` | 全部靜音 |
| `Ctrl+Shift+↑`／`↓` | 提高／降低不透明度 |
| `Ctrl+Shift+L` | 讓覆蓋層接收滑鼠，就能拖動；再按一次恢復穿透 |
| `Ctrl+Shift+→` | 網頁儀表板的下一頁 |
| `Ctrl+Shift+F8` | 在螢幕上顯示這份清單 |
| `Ctrl+Shift+F7` | 凍結畫面，再按一次解除 |
| `Ctrl+Shift+F6`／`F5`／`F4` | 音樂：播放或暫停／下一首／上一首 |
| `Ctrl+Shift+F3` | 把最前面的視窗移到下一個螢幕 |
| `F12` | 立刻結束 FrontEngine |

在 FrontEngine 視窗裡，`Ctrl+K` 搜尋所有頁面與指令，`Ctrl+B` 收合側邊欄。

也可以用手機或 MIDI 控制器操作，見 *設定 → 遙控*。

## 預設集與自動化

**預設集**會用一個名稱記住每一頁的設定，以及畫面上有什麼。可以點一下載入、啟動時載入，或在指定時間載入。
連同媒體一起匯出，就能用一個檔案搬到另一台電腦。

FrontEngine 也能自己動作。以下都在 *設定* 頁：

- 遊戲或影片占滿螢幕時，或使用電池時，自動隱藏覆蓋層
- 某個程式切到前面時套用預設集
- 自訂規則，例如「平日 9 點到 17 點、瀏覽器在最前面時，載入 *Work*」
- 離開一段時間後，把覆蓋層當成螢幕保護程式
- 在長時間開著的螢幕上輪流顯示多個預設集
- 每隔幾分鐘，或在指定時間提醒你

[預設集與設定的完整說明](https://frontengine.readthedocs.io/en/latest/docs/Zh/presets.html)

## 語言

English、繁體中文、简体中文、Deutsch、Русский、Français、Italiano。在
*設定 → 語言* 切換，馬上生效，已經打開的東西都不會關掉。

## 隱私

所有資料都留在你的電腦上，只有這四個功能例外。你沒有使用時，它們都不會動作。

| 功能 | 送出什麼、送到哪裡 |
| --- | --- |
| **讀取文字**：只有翻譯、提問，或在電腦上辨識失敗時 | 你選取的文字或畫面，送到 Anthropic；會先徵求你同意，並使用你自己的 API 金鑰 |
| **和寵物聊天** | 你寫給牠的話，送到 Anthropic，使用你自己的 API 金鑰 |
| **天氣** | 你輸入的地點，送到 Open-Meteo |
| **手機遙控** | 不會離開你家的網路。連線有加密，連結每次都不同 |

- API 金鑰只從環境變數 `ANTHROPIC_API_KEY` 讀取，絕不會存檔。
- 會隨聲音反應的功能只讀取音量。只有頻譜會分析聲音本身，而且只在記憶體裡處理，不會錄音。
- **要分享螢幕嗎？** 會議程式開著時，FrontEngine 可以自動讓別人看不到你的覆蓋層。在
  *設定 → 螢幕分享隱私* 設定（Windows）。這是為了保持畫面整潔，防不了有心人。

## Windows、macOS 與 Linux

沒有列在表裡的功能，三個平台都能用。

| 功能 | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| 隨聲音反應、頻譜、麥克風 | ✅ | 需加裝 | 需要 PulseAudio |
| 移動與排列其他視窗 | ✅ | 需加裝 | X11 |
| 讓別的視窗保持在最上層、調整它的不透明度 | ✅ | — | X11 |
| 別的視窗的即時複本 | ✅ | 需加裝 | — |
| 寵物坐在別的視窗上 | ✅ | 需加裝 | 需要 `wmctrl` |
| 媒體鍵、MIDI 控制器、按 `F12` 結束 | ✅ | 需加裝 | — |
| 正在播放的歌曲 | ✅ | — | — |
| 分享螢幕時隱藏覆蓋層 | ✅ | — | — |
| 留在同一個虛擬桌面 | ✅ | — | — |

- **macOS**：執行 `pip install "frontengine[macos]"` 加裝這些功能。macOS 會詢問是否允許錄製螢幕、使用麥克風與控制電腦。
  這些功能還沒有在 Mac 上實際測試過。
- **Linux**：聲音功能需要 `parec`（套件 `pulseaudio-utils`），PipeWire 也可以用。Wayland 不允許程式移動別的視窗，
  需要這個功能時請使用 X11 工作階段。
- *說明 → 平台能力* 會列出這台電腦能用哪些功能，以及不能用的原因。

## 擴充內容

- **Steam 工作坊**：預設集、場景，以及寵物家園的家具、主題與藍圖。在
  *預設集 → 管理創意工坊* 取得，或發布自己的作品。
- 寵物家園的**家具包**就是放圖片的資料夾。[製作方法](https://frontengine.readthedocs.io/en/latest/docs/Zh/pet_home.html)
- **外掛**可以加入新的頁面。外掛是 Python 程式，權限和 FrontEngine 相同，請只安裝你信任的。預設不會載入，
  打開後每個外掛還要由你同意一次。
- **Puppet 寵物**（`.puppet`）需要尚未公開的 Rigora 執行環境。
  [檔案格式](../docs/formats/interoperability.md)

## 給開發者

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # 不需要螢幕
python -m pyflakes frontengine/ exe/ tests/      # 沒有問題時不會有任何輸出
```

- [開發指南](../docs/development.md)：建置 Windows 程式、在真實螢幕上檢查、把頁面嵌入其他程式、發布流程
- [架構](../architecture_explore.md)：每個模組與彼此的相依關係
- [參與貢獻](../CONTRIBUTING.md)：從 `dev` 開分支，一個合併請求只做一件事

發現安全問題請私下回報：[SECURITY.md](../SECURITY.md)。

## 授權

[MIT](../LICENSE)。也請閱讀[行為準則](../Contributor_Covenant_Code_of_Conduct.md)。
