工作坊、內容包與外掛
--------------------

可以加入別人做的東西：場景、預設集、寵物家園的家具與主題，以及外掛。

Steam 工作坊
============

需要 Steam 版的 FrontEngine，而且 Steam 要開著。

1. 在 *預設集* 選單選 *管理創意工坊* ，再按 *連線 Steam* 。
2. 在 Steam 訂閱的內容會列在 *訂閱內容* 。選一項，按 *載入／匯入選定內容* 。
3. 到它所屬的頁面啟動。家具與主題在下次啟動 FrontEngine 後就會出現在寵物家園。

如果你改過下載的內容，而新版本來了，FrontEngine 會問你要留哪一個。

想分享自己的作品，在同一個視窗填寫 *發布／更新* ：檔案、1 MB 以下的預覽圖、標題。一開始是不公開的，可以先在 Steam 上看看。

分享的內容只能有圖片、影片、聲音、模型與設定。含有程式或網頁檔的項目，FrontEngine 會拒收；網址可以用。
發布時會拿掉指向你電腦裡檔案的路徑。

沒有 Steam 的話， *匯入創意工坊內容* 可以讀取你已經有的資料夾。

家具包
======

在 :doc:`pet_home` 的 *設定* 分頁按 *開啟家具包資料夾* ，把家具包的資料夾放進去，下次啟動後商店裡就有。
家具包有問題時，同一個分頁會說明原因。移除家具包後，它的家具會留在存檔裡，等它回來。

家具包只有圖片與說明，不可能執行任何東西。 `如何製作家具包（英文） <https://github.com/JeffreyChen-SteamProjects/FrontEngine/blob/main/docs/formats/home-pack-v1.md>`_ 。

外掛
====

外掛是程式，FrontEngine 能做的它都能做，所以只使用你信任的人寫的外掛。

1. 把它放進設定旁邊的 ``plugins`` 資料夾。
2. 開啟 *載入外掛（進階）* ，重新啟動 FrontEngine。
3. FrontEngine 會顯示外掛說它需要什麼，並問你要不要載入。外掛的程式一改變就會再問一次。

*撤銷外掛授權* 會收回所有權限。 `如何寫外掛（英文） <https://github.com/JeffreyChen-SteamProjects/FrontEngine/blob/main/docs/development.md#plugins>`_ 。
