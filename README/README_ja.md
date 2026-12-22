# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <strong>日本語</strong> ·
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

**何でも画面のいちばん上に。あるいは、すべての後ろに。**

作業中、画面の隅で動画を流す。時計、メモ、天気。タスクバーを散歩し、自分の家も持っているペット。デスクトップに降る雪、
目を休めるフィルター、発表中に画面へ直接描けるペン。FrontEngine はそのすべてを見えるところに置いておき、クリックは
これまでどおり下のウィンドウに届きます。

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [ドキュメント（英語）](https://frontengine.readthedocs.io/en/latest/docs/Eng/eng_index.html)
 · [デモ動画を見る](https://youtu.be/fewogcb3b8Y)

![FrontEngine のウィンドウ](../image/FrontEngine.png)

## 目次

- [インストール](#インストール)
- [最初の五分](#最初の五分)
- [できること](#できること)
- [ショートカットキー](#ショートカットキー)
- [プリセットと自動化](#プリセットと自動化)
- [プライバシー](#プライバシー)
- [Windows、macOS、Linux](#windowsmacoslinux)
- [追加コンテンツ](#追加コンテンツ)
- [開発者向け](#開発者向け)

## インストール

| | |
| --- | --- |
| **Steam** | [Steam の FrontEngine](https://store.steampowered.com/app/2793470/FrontEngine/)（ワークショップ対応） |
| **Windows、インストール不要** | [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases) から `FrontEngine-…-windows-x64.zip` をダウンロードして展開し、`FrontEngine.exe` を起動 |
| **Python** | `pip install frontengine` のあと `frontengine` |

Windows 10 / 11、macOS 13 以降、または Linux が必要です。中心となるのは Windows で、
[Windows でしか使えない機能](#windowsmacoslinux)もあります。

`pip` で入れるには Python 3.11 以降が必要です。Python 3.14.0 から 3.14.4 は、その上で Qt がクラッシュすることがあるため
使えません。3.14.5 以降を使ってください。`frontengine --preset "Work"` で、保存したプリセットを使って起動します。

画面は日本語に対応していないため、ここではボタンの名前を画面どおり英語で書いています。

## 最初の五分

1. **ウィンドウ中央の縮小画面にファイルをドロップします。** 画像、動画、GIF が、離した場所から実際の画面にすぐ現れます。
2. **配置します。** 縮小画面の中でドラッグすると移動し、角を引くと大きさが変わります。不透明度、音量、速度は右側に
   あります。実際の画面も同時に変わります。
3. **画面を片付けます。** ウィンドウの右上に *Close all* があります。どこからでも `Ctrl+Shift+F12` で同じことができます。

オーバーレイは、FrontEngine 自身のウィンドウを含めて画面全体を覆うことがあります。どうにもならなくなったら、**`F12` で
FrontEngine がすぐに終了します**（Windows。macOS では許可が必要です）。

探しものは `Ctrl+K` を押して、やりたいことを入力してください。

## できること

### 画面に置く

- **[動画](https://frontengine.readthedocs.io/en/latest/docs/Eng/video.html)、[画像](https://frontengine.readthedocs.io/en/latest/docs/Eng/image.html)、[GIF](https://frontengine.readthedocs.io/en/latest/docs/Eng/gif_and_webp.html)**：好きな不透明度で、一つの画面にもすべての画面にも、
  ウィンドウの前にも後ろにも。画像のフォルダーはスライドショーになります。
- **[ウェブページ](https://frontengine.readthedocs.io/en/latest/docs/Eng/web.html)**：チャットや配信など。複数のアドレスを順に切り替えるダッシュボードにもできます。
- **[文字](https://frontengine.readthedocs.io/en/latest/docs/Eng/text.html)**：メモ、時計、カウントダウン、天気、ほかのプログラムが更新し続けるファイルの中身。
- 背景の **[音](https://frontengine.readthedocs.io/en/latest/docs/Eng/sound.html)** と、雪や落ち葉のような **[パーティクル](https://frontengine.readthedocs.io/en/latest/docs/Eng/particle.html)**。
- **[シーン](https://frontengine.readthedocs.io/en/latest/docs/Eng/scene.html)**：これらを組み合わせたもの。マウスでレイヤーを並べ、動きをつけ、3D モデルを加え、一つのファイルに
  保存できます。
- **[壁紙](https://frontengine.readthedocs.io/en/latest/docs/Eng/wallpaper.html)**：自動で切り替わり、画面ごとに別のフォルダーを使え、音楽に合わせて動かすこともできます。

### ペットと暮らす

- **[デスクトップペット](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet.html)**：六つのキャラクターから一つ選ぶと、タスクバーを散歩し、画面の端を登り、ウィンドウの上に
  座ります。餌をやり、なで、ボールを投げ、43 点の衣装から着せ替えられます。ペットはあなたを覚えていて、少しずつ
  なついていきます。
- **[ペットの家](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)**：ペットたちが自分で暮らす小さな家です。眠り、食べ、料理し、遊び、友だちを作り、働いてコインを
  稼ぎます。あなたは部屋に家具を置き、壁紙を選び、注文をこなし、旅行に送り出し、お客さんを迎え、季節の移り変わりを眺めます。家はデスクトップの下端にも置けます。

### 快適に作業する

- **[集中](https://frontengine.readthedocs.io/en/latest/docs/Eng/focus.html)**：使っているウィンドウ以外を暗くする、または気が散るところを隠す。
- **[目のケア](https://frontengine.readthedocs.io/en/latest/docs/Eng/screen_care.html)**：色のフィルター、読書用の定規、休憩の合図、色覚特性のある人に見える色の確認。
- **[ウィジェット](https://frontengine.readthedocs.io/en/latest/docs/Eng/widgets.html)**：付箋、カレンダーを取り込めるやることリスト、システムモニター、音楽スペクトラム、再生中の曲。

### 見せる・取り込む

- **[発表](https://frontengine.readthedocs.io/en/latest/docs/Eng/presentation.html)**：画面に描く、ポインターを目立たせる、押したキーを表示する、拡大する、画面を止める、
  果てのないホワイトボードを開く。
- **[ツール](https://frontengine.readthedocs.io/en/latest/docs/Eng/tools.html)**：色を拾う、ピクセルや角度を測る、範囲を取り込んで書き込む、画像の中の文字をコピーする、GIF や動画に
  録画する、ほかのプログラムのウィンドウを最前面に保つ、画面の一部をウェブカメラとして送る。

### まとめて操作する

**[Control Center](https://frontengine.readthedocs.io/en/latest/docs/Eng/control_center.html)** には、画面にあるものがすべて並びます。一つずつでも全部まとめてでも、薄くする、
消音する、隠す、閉じることができます。バッテリーが気になるときは、スイッチ一つで全体の画質を下げられます。

## ショートカットキー

どのウィンドウが前にあっても効きます。変更は *Settings → Hotkeys* で行います。

| キー | 動作 |
| --- | --- |
| `Ctrl+Shift+F12` | すべてのオーバーレイを閉じる |
| `Ctrl+Shift+F11` / `F10` | すべてのオーバーレイを隠す / 表示する |
| `Ctrl+Shift+F9` | すべて消音 |
| `Ctrl+Shift+↑` / `↓` | オーバーレイを濃く / 薄くする |
| `Ctrl+Shift+L` | オーバーレイがマウスを受け取り、ドラッグできる。もう一度押すとクリックが通り抜ける |
| `Ctrl+Shift+→` | ウェブダッシュボードの次のページ |
| `Ctrl+Shift+F8` | この一覧を画面に表示 |
| `Ctrl+Shift+F7` | 画面を止める / 解除する |
| `Ctrl+Shift+F6` / `F5` / `F4` | 音楽：再生・一時停止 / 次へ / 前へ |
| `Ctrl+Shift+F3` | 前面のウィンドウを次のモニターへ移す |
| `F12` | FrontEngine をすぐに終了 |

FrontEngine のウィンドウでは、`Ctrl+K` がすべてのページとコマンドを検索し、`Ctrl+B` がサイドバーをたたみます。

スマートフォンや MIDI コントローラーでも操作できます。*Settings → Remote control* を見てください。

## プリセットと自動化

**プリセット**は、全ページの設定と画面に出ているものを一つの名前で覚えておくものです。クリック一つで、起動時に、または決まった時刻に
読み込めます。メディアごと書き出せば、一つのファイルで別のパソコンへ移せます。

FrontEngine は自分でも動きます。どれも *Settings* ページにあります。

- ゲームや映画が画面いっぱいのとき、またはバッテリー使用中はオーバーレイを隠す
- あるプログラムが前面に来たらプリセットを適用する
- 「平日の 9 時から 17 時、ブラウザーが前面なら *Work* を読み込む」のような自分のルールを動かす
- 席を離れたらオーバーレイをスクリーンセーバーとして表示する
- つけっぱなしの画面で複数のプリセットを順に切り替える
- 何分かごとに、または決まった時刻に知らせる

[プリセットと設定のすべて](https://frontengine.readthedocs.io/en/latest/docs/Eng/presets.html)

## 言語

画面の言語は English、繁體中文、简体中文、Deutsch、Русский、Français、Italiano です。
*Settings → Language* で切り替えるとすぐに反映され、開いているものは閉じません。

## プライバシー

次の四つを除き、すべてはあなたのパソコンの中にとどまります。どれも、使うまでは動きません。

| 機能 | 何をどこへ送るか |
| --- | --- |
| **文字の読み取り**（翻訳、質問、またはパソコン上で読み取れなかったときだけ） | 選んだ文字や画像を Anthropic へ。同意を得たうえで、あなた自身の API キーを使います |
| **ペットとの会話** | あなたが書いた言葉を Anthropic へ。あなた自身の API キーを使います |
| **天気** | 入力した場所を Open-Meteo へ |
| **スマートフォンからの操作** | 家のネットワークの外には出ません。接続は暗号化され、リンクは毎回変わります |

- API キーは環境変数 `ANTHROPIC_API_KEY` から読むだけで、保存することはありません。
- 音に反応する機能が読むのは音量だけです。音そのものを見るのはスペクトラムだけで、メモリー上で処理し、録音はしません。
- **画面を共有しますか？** 会議のプログラムが開いているあいだ、ほかの人に見える映像から自動でオーバーレイを外せます。
  *Settings → Screen-sharing privacy* で設定します（Windows）。画面をすっきり見せるためのもので、
  どうしても見ようとする人を防ぐものではありません。

## Windows、macOS、Linux

この表にないものは、三つすべてで使えます。

| 機能 | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| 音への反応、スペクトラム、マイク | ✅ | 追加が必要 | PulseAudio が必要 |
| ほかのウィンドウの移動と整列 | ✅ | 追加が必要 | X11 |
| ほかのウィンドウを最前面に保つ、不透明度を変える | ✅ | — | X11 |
| ほかのウィンドウのライブコピー | ✅ | 追加が必要 | — |
| ペットがほかのウィンドウに座る | ✅ | 追加が必要 | `wmctrl` が必要 |
| メディアキー、MIDI コントローラー、`F12` で終了 | ✅ | 追加が必要 | — |
| 再生中の曲 | ✅ | — | — |
| 画面共有のときオーバーレイを隠す | ✅ | — | — |
| 一つの仮想デスクトップにとどまる | ✅ | — | — |

- **macOS**：`pip install "frontengine[macos]"` でこれらの機能が加わります。画面の収録、マイク、コンピューターの制御の許可を
  求められます。Mac の実機ではまだ確認していません。
- **Linux**：音には `parec`（`pulseaudio-utils` パッケージ）が必要で、PipeWire でも動きます。Wayland ではほかのウィンドウを
  動かせないため、その機能には X11 セッションを使ってください。
- *Help → Platform capabilities* に、このパソコンで使える機能と、使えない理由が表示されます。

## 追加コンテンツ

- **Steam ワークショップ**：プリセット、シーン、ペットの家の家具・テーマ・設計図。入手も公開も
  *Presets → Manage Workshop* から。
- ペットの家の**家具パック**は、画像を入れたただのフォルダーです。[作り方](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)
- **プラグイン**は独自のページを加えます。FrontEngine と同じ権限で動く Python コードなので、信頼できるものだけを入れて
  ください。有効にするまで読み込まれず、プラグインごとに一度ずつ承認します。
- **Puppet ペット**（`.puppet`）には、まだ公開されていない Rigora ランタイムが必要です。
  [ファイル形式](../docs/formats/interoperability.md)

## 開発者向け

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # 画面がなくても動きます
python -m pyflakes frontengine/ exe/ tests/      # 問題がなければ何も出ません
```

- [開発ガイド](../docs/development.md)：Windows プログラムのビルド、実際の画面での確認、ほかのアプリへのページの
  組み込み、リリース
- [アーキテクチャ](../architecture_explore.md)：すべてのモジュールと依存関係
- [貢献するには](../CONTRIBUTING.md)：`dev` からブランチを切り、一つのプルリクエストに一つの機能

セキュリティの問題を見つけたら、非公開でお知らせください：[SECURITY.md](../SECURITY.md)。

## ライセンス

[MIT](../LICENSE)。[行動規範](../Contributor_Covenant_Code_of_Conduct.md)もお読みください。
