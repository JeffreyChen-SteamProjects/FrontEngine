# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <strong>简体中文</strong> ·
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

**把任何东西放在屏幕最上层，或放到所有东西的后面。**

工作时在角落播一段视频。一个时钟、一张便签、今天的天气。一只沿着任务栏散步、还有自己的家的宠物。
飘在桌面上的雪、让眼睛休息的滤镜、演示时直接画在屏幕上的笔。FrontEngine 让它们一直看得到，
而你的鼠标点击仍然会落在底下的窗口上。

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [使用说明](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/zhcn_index.html)
 · [观看演示视频](https://youtu.be/fewogcb3b8Y)

![FrontEngine 窗口](../image/FrontEngine.png)

## 目录

- [安装](#安装)
- [五分钟上手](#五分钟上手)
- [可以做什么](#可以做什么)
- [快捷键](#快捷键)
- [预设与自动化](#预设与自动化)
- [隐私](#隐私)
- [Windows、macOS 与 Linux](#windowsmacos-与-linux)
- [扩展内容](#扩展内容)
- [给开发者](#给开发者)

## 安装

| | |
| --- | --- |
| **Steam** | [Steam 上的 FrontEngine](https://store.steampowered.com/app/2793470/FrontEngine/)，附创意工坊 |
| **Windows 免安装版** | 从 [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases) 下载 `FrontEngine-…-windows-x64.zip`，解压后运行 `FrontEngine.exe` |
| **Python** | `pip install frontengine`，再运行 `frontengine` |

需要 Windows 10 或 11、macOS 13 以上，或 Linux。主要支持 Windows，
[有些功能只有 Windows 能用](#windowsmacos-与-linux)。

用 `pip` 安装需要 Python 3.11 以上。Python 3.14.0 到 3.14.4 不能用，因为 Qt 在上面可能崩溃，请用 3.14.5 以上。
`frontengine --preset "Work"` 会在启动时应用存好的预设。

## 五分钟上手

1. **把文件拖到窗口中间的缩小版屏幕上。** 图片、视频或 GIF 会马上出现在真正的屏幕上，就在你松开的位置。
2. **摆好它。** 在缩小版屏幕里，拖动可以移动，拉角落可以缩放；右边可以调不透明度、音量与速度。真正的屏幕会同时跟着变。
3. **清空屏幕。** 窗口右上角有 *关闭所有*；在任何地方按 `Ctrl+Shift+F12` 也一样。

覆盖层可以盖住整个屏幕，包括 FrontEngine 自己的窗口。万一卡住，按 **`F12` 会立刻退出 FrontEngine**
（Windows 可直接使用，macOS 需先授权）。

找不到东西时，按 `Ctrl+K`，输入你想做的事。

## 可以做什么

### 把东西放上屏幕

- **[视频](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/video.html)、[图片](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/image.html)、[GIF](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/gif_and_webp.html)**：不透明度自由调整，放在一个或全部屏幕，
  叠在窗口前面或后面。整个文件夹的图片可以轮流播放。
- **[网页](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/web.html)**：例如聊天室或直播。多个网址可以轮流显示，当成仪表盘。
- **[文字](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/text.html)**：提醒、时钟、倒计时、天气，或由别的程序持续更新的文件内容。
- **[背景声音](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/sound.html)**，以及雪花、落叶等 **[粒子效果](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/particle.html)**。
- **[场景](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/scene.html)**：把上面这些组合起来。用鼠标排列图层、加上动画、放进 3D 模型，再存成一个文件。
- **[壁纸](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/wallpaper.html)**：自动更换，每个屏幕可以用不同的文件夹，也可以随音乐变化。

### 养一只宠物

- **[桌面宠物](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/pet.html)**：从六个角色挑一个，它会沿着任务栏散步、爬上屏幕边缘、坐在窗口上。你可以喂它、摸它、
  丢球给它，用 43 件衣物替它打扮。它会记得你，也会和你越来越亲近。
- **[宠物家园](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/pet_home.html)**：宠物自己生活的小房子。它们会睡觉、吃饭、做菜、玩耍、交朋友，也会工作赚金币。
  你可以布置房间、换壁纸、完成委托、送它们去旅行、招待访客、看季节变换。家园也能沿着桌面下缘显示。

### 工作得更舒服

- **[专注](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/focus.html)**：只留下正在用的窗口，其他变暗；或把让你分心的地方盖起来。
- **[护眼](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/screen_care.html)**：色彩滤镜、阅读尺、休息提醒，以及模拟色觉障碍者看到的颜色。
- **[小工具](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/widgets.html)**：便签、可导入日历的待办清单、系统监控、音乐频谱、正在播放的歌曲。

### 展示与截取

- **[演示](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/presentation.html)**：在屏幕上画图、强调光标、显示按下的键、放大、冻结画面，或打开无限大的白板。
- **[工具](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/tools.html)**：取色、测量像素与角度、截取并标注画面、复制图片里的文字、录成 GIF 或视频、
  让别的程序窗口保持在最上层，或把一块画面当成摄像头送出去。

### 全部都在掌握之中

**[控制中心](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/control_center.html)** 列出屏幕上的每一样东西，可以单独调淡、静音、隐藏或关闭，也可以一次处理全部。
在意电池时，一个开关就能降低所有东西的画质。

## 快捷键

不管哪个窗口在前面都有效。可以在 *设置 → 快捷键* 修改。

| 快捷键 | 作用 |
| --- | --- |
| `Ctrl+Shift+F12` | 关闭所有覆盖层 |
| `Ctrl+Shift+F11`／`F10` | 隐藏／显示所有覆盖层 |
| `Ctrl+Shift+F9` | 全部静音 |
| `Ctrl+Shift+↑`／`↓` | 提高／降低不透明度 |
| `Ctrl+Shift+L` | 让覆盖层接收鼠标，就能拖动；再按一次恢复穿透 |
| `Ctrl+Shift+→` | 网页仪表盘的下一页 |
| `Ctrl+Shift+F8` | 在屏幕上显示这份列表 |
| `Ctrl+Shift+F7` | 冻结画面，再按一次解除 |
| `Ctrl+Shift+F6`／`F5`／`F4` | 音乐：播放或暂停／下一首／上一首 |
| `Ctrl+Shift+F3` | 把最前面的窗口移到下一个屏幕 |
| `F12` | 立刻退出 FrontEngine |

在 FrontEngine 窗口里，`Ctrl+K` 搜索所有页面与命令，`Ctrl+B` 收起侧边栏。

也可以用手机或 MIDI 控制器操作，见 *设置 → 手机遥控*。

## 预设与自动化

**预设**会用一个名称记住每一页的设置，以及画面上有什么。可以点一下载入、启动时载入，或在指定时间载入。
连同媒体一起导出，就能用一个文件搬到另一台电脑。

FrontEngine 也能自己动作。以下都在 *设置* 页：

- 游戏或影片占满屏幕时，或使用电池时，自动隐藏覆盖层
- 某个程序切到前面时应用预设
- 自定义规则，例如「工作日 9 点到 17 点、浏览器在最前面时，载入 *Work*」
- 离开一段时间后，把覆盖层当成屏幕保护程序
- 在长时间开着的屏幕上轮流显示多个预设
- 每隔几分钟，或在指定时间提醒你

[预设与设置的完整说明](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/presets.html)

## 语言

English、繁體中文、简体中文、Deutsch、Русский、Français、Italiano。在
*设置 → 语言* 切换，马上生效，已经打开的东西都不会关掉。

## 隐私

所有数据都留在你的电脑上，只有这四个功能例外。你没有使用时，它们都不会动作。

| 功能 | 送出什么、送到哪里 |
| --- | --- |
| **读取文字**：只有翻译、提问，或在电脑上识别失败时 | 你选取的文字或画面，送到 Anthropic；会先征求你同意，并使用你自己的 API 密钥 |
| **和宠物聊天** | 你写给它的话，送到 Anthropic，使用你自己的 API 密钥 |
| **天气** | 你输入的地点，送到 Open-Meteo |
| **手机遥控** | 不会离开你家的网络。连接有加密，链接每次都不同 |

- API 密钥只从环境变量 `ANTHROPIC_API_KEY` 读取，绝不会存档。
- 会随声音反应的功能只读取音量。只有频谱会分析声音本身，而且只在内存里处理，不会录音。
- **要共享屏幕吗？** 会议程序开着时，FrontEngine 可以自动让别人看不到你的覆盖层。在
  *设置 → 屏幕分享隐私* 设置（Windows）。这是为了保持画面整洁，防不了有心人。

## Windows、macOS 与 Linux

没有列在表里的功能，三个平台都能用。

| 功能 | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| 随声音反应、频谱、麦克风 | ✅ | 需加装 | 需要 PulseAudio |
| 移动与排列其他窗口 | ✅ | 需加装 | X11 |
| 让别的窗口保持在最上层、调整它的不透明度 | ✅ | — | X11 |
| 别的窗口的实时副本 | ✅ | 需加装 | — |
| 宠物坐在别的窗口上 | ✅ | 需加装 | 需要 `wmctrl` |
| 媒体键、MIDI 控制器、按 `F12` 退出 | ✅ | 需加装 | — |
| 正在播放的歌曲 | ✅ | — | — |
| 共享屏幕时隐藏覆盖层 | ✅ | — | — |
| 留在同一个虚拟桌面 | ✅ | — | — |

- **macOS**：运行 `pip install "frontengine[macos]"` 加装这些功能。macOS 会询问是否允许录制屏幕、使用麦克风与控制电脑。
  这些功能还没有在 Mac 上实际测试过。
- **Linux**：声音功能需要 `parec`（软件包 `pulseaudio-utils`），PipeWire 也可以用。Wayland 不允许程序移动别的窗口，
  需要这个功能时请使用 X11 会话。
- *帮助 → 平台能力* 会列出这台电脑能用哪些功能，以及不能用的原因。

## 扩展内容

- **Steam 创意工坊**：预设、场景，以及宠物家园的家具、主题与蓝图。在
  *预设 → 管理创意工坊* 获取，或发布自己的作品。
- 宠物家园的**家具包**就是放图片的文件夹。[制作方法](https://frontengine.readthedocs.io/en/latest/docs/ZhCn/pet_home.html)
- **插件**可以加入新的页面。插件是 Python 程序，权限和 FrontEngine 相同，请只安装你信任的。默认不会加载，
  打开后每个插件还要由你同意一次。
- **Puppet 宠物**（`.puppet`）需要尚未公开的 Rigora 运行环境。
  [文件格式](../docs/formats/interoperability.md)

## 给开发者

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # 不需要屏幕
python -m pyflakes frontengine/ exe/ tests/      # 没有问题时不会有任何输出
```

- [开发指南](../docs/development.md)：构建 Windows 程序、在真实屏幕上检查、把页面嵌入其他程序、发布流程
- [架构](../architecture_explore.md)：每个模块与彼此的依赖关系
- [参与贡献](../CONTRIBUTING.md)：从 `dev` 开分支，一个合并请求只做一件事

发现安全问题请私下报告：[SECURITY.md](../SECURITY.md)。

## 许可

[MIT](../LICENSE)。也请阅读[行为准则](../Contributor_Covenant_Code_of_Conduct.md)。
