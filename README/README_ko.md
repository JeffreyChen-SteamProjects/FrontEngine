# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <a href="README_ja.md">日本語</a> ·
  <strong>한국어</strong> ·
  <a href="README_es.md">Español</a> ·
  <a href="README_fr.md">Français</a> ·
  <a href="README_de.md">Deutsch</a> ·
  <a href="README_pt-BR.md">Português (BR)</a> ·
  <a href="README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**무엇이든 화면 맨 위에, 또는 모든 것의 뒤에 놓으세요.**

일하는 동안 구석에서 재생되는 동영상. 시계, 메모, 날씨. 작업 표시줄을 산책하고 자기 집도 있는 펫. 바탕화면에 내리는 눈,
눈을 쉬게 하는 필터, 발표하면서 화면에 바로 그리는 펜. FrontEngine은 이 모두를 눈에 보이는 곳에 두고, 클릭은 그대로 아래에
있는 창으로 전달됩니다.

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [설명서(영어)](https://frontengine.readthedocs.io/en/latest/docs/Eng/eng_index.html)
 · [시연 영상 보기](https://youtu.be/fewogcb3b8Y)

![FrontEngine 창](../image/FrontEngine.png)

## 차례

- [설치](#설치)
- [처음 5분](#처음-5분)
- [할 수 있는 일](#할-수-있는-일)
- [단축키](#단축키)
- [프리셋과 자동화](#프리셋과-자동화)
- [개인정보](#개인정보)
- [Windows, macOS, Linux](#windows-macos-linux)
- [추가 콘텐츠](#추가-콘텐츠)
- [개발자용](#개발자용)

## 설치

| | |
| --- | --- |
| **Steam** | [Steam의 FrontEngine](https://store.steampowered.com/app/2793470/FrontEngine/), 창작마당 지원 |
| **Windows, 설치 없이** | [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases)에서 `FrontEngine-…-windows-x64.zip`을 받아 압축을 풀고 `FrontEngine.exe`를 실행 |
| **Python** | `pip install frontengine`, 그다음 `frontengine` |

Windows 10 또는 11, macOS 13 이상, 또는 Linux가 필요합니다. 주로 지원하는 플랫폼은 Windows이며,
[Windows에서만 되는 기능](#windows-macos-linux)도 있습니다.

`pip`으로 설치하려면 Python 3.11 이상이 필요합니다. Python 3.14.0~3.14.4에서는 Qt가 비정상 종료될 수 있어 쓸 수 없으니
3.14.5 이상을 쓰세요. `frontengine --preset "Work"`는 저장한 프리셋으로 시작합니다.

화면은 한국어를 지원하지 않으므로, 여기서는 버튼 이름을 화면에 보이는 대로 영어로 적었습니다.

## 처음 5분

1. **창 가운데의 축소 화면에 파일을 끌어다 놓으세요.** 그림, 동영상, GIF가 놓은 자리에서 실제 화면에 바로 나타납니다.
2. **배치하세요.** 축소 화면에서 끌면 움직이고, 모서리를 당기면 크기가 바뀝니다. 불투명도, 음량, 속도는 오른쪽에 있습니다.
   실제 화면도 함께 바뀝니다.
3. **화면을 치우세요.** 창 오른쪽 위에 *Close all*이 있습니다. 어디서든 `Ctrl+Shift+F12`를 눌러도 됩니다.

오버레이는 FrontEngine 창까지 포함해 화면 전체를 덮을 수 있습니다. 꼼짝할 수 없을 때는 **`F12`를 누르면 FrontEngine이 바로
종료됩니다**(Windows, macOS는 권한 필요).

찾는 것이 있으면 `Ctrl+K`를 누르고 하고 싶은 일을 입력하세요.

## 할 수 있는 일

### 화면에 놓기

- **[동영상](https://frontengine.readthedocs.io/en/latest/docs/Eng/video.html), [그림](https://frontengine.readthedocs.io/en/latest/docs/Eng/image.html), [GIF](https://frontengine.readthedocs.io/en/latest/docs/Eng/gif_and_webp.html)**: 원하는 불투명도로, 한 화면이나 모든 화면에, 창
  앞이나 뒤에. 그림 폴더는 슬라이드쇼가 됩니다.
- **[웹 페이지](https://frontengine.readthedocs.io/en/latest/docs/Eng/web.html)**: 채팅이나 생방송 등. 여러 주소를 번갈아 보여 주는 대시보드로도 쓸 수 있습니다.
- **[글자](https://frontengine.readthedocs.io/en/latest/docs/Eng/text.html)**: 메모, 시계, 카운트다운, 날씨, 또는 다른 프로그램이 계속 갱신하는 파일의 내용.
- 배경 **[소리](https://frontengine.readthedocs.io/en/latest/docs/Eng/sound.html)**와 눈, 낙엽 같은 **[입자 효과](https://frontengine.readthedocs.io/en/latest/docs/Eng/particle.html)**.
- **[장면](https://frontengine.readthedocs.io/en/latest/docs/Eng/scene.html)**: 위의 것들을 합친 것. 마우스로 레이어를 배치하고, 움직임을 주고, 3D 모델을 더해 파일 하나로
  저장합니다.
- **[배경화면](https://frontengine.readthedocs.io/en/latest/docs/Eng/wallpaper.html)**: 저절로 바뀌고, 화면마다 다른 폴더를 쓸 수 있으며, 음악에 맞춰 움직이게 할 수도 있습니다.

### 펫과 지내기

- **[데스크톱 펫](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet.html)**: 여섯 캐릭터 가운데 하나를 고르면 작업 표시줄을 산책하고, 화면 가장자리를 오르고, 창 위에
  앉습니다. 먹이를 주고, 쓰다듬고, 공을 던지고, 43가지 옷으로 꾸며 주세요. 펫은 당신을 기억하고 점점 더 친해집니다.
- **[펫의 집](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)**: 펫들이 스스로 살아가는 작은 집입니다. 자고, 먹고, 요리하고, 놀고, 친구를 사귀고, 일해서 코인을
  법니다. 당신은 방을 꾸미고, 벽지를 고르고, 주문을 채우고, 여행을 보내고, 손님을 맞고, 계절이 바뀌는 것을 지켜봅니다. 집은 바탕화면 아래쪽에도 놓을 수 있습니다.

### 더 편하게 일하기

- **[집중](https://frontengine.readthedocs.io/en/latest/docs/Eng/focus.html)**: 쓰고 있는 창만 남기고 어둡게 하거나, 주의를 빼앗는 곳을 가립니다.
- **[눈 보호](https://frontengine.readthedocs.io/en/latest/docs/Eng/screen_care.html)**: 색 필터, 읽기 자, 휴식 알림, 색각 이상이 있는 사람에게 보이는 색 미리 보기.
- **[위젯](https://frontengine.readthedocs.io/en/latest/docs/Eng/widgets.html)**: 스티커 메모, 달력을 가져올 수 있는 할 일 목록, 시스템 모니터, 음악 스펙트럼, 재생 중인 곡.

### 보여 주고 담기

- **[발표](https://frontengine.readthedocs.io/en/latest/docs/Eng/presentation.html)**: 화면에 그리기, 포인터 강조, 누른 키 표시, 확대, 화면 멈추기, 끝없는 화이트보드 열기.
- **[도구](https://frontengine.readthedocs.io/en/latest/docs/Eng/tools.html)**: 색 고르기, 픽셀과 각도 재기, 영역을 캡처해 표시하기, 그림 속 글자 복사, GIF나 동영상 녹화, 다른
  프로그램의 창을 맨 위에 두기, 화면 일부를 웹캠으로 보내기.

### 한눈에 관리하기

**[Control Center](https://frontengine.readthedocs.io/en/latest/docs/Eng/control_center.html)**에는 화면에 있는 모든 것이 나열됩니다. 하나씩 또는 한꺼번에 흐리게 하거나, 음소거하거나,
숨기거나, 닫을 수 있습니다. 배터리가 중요할 때는 스위치 하나로 전체 품질을 낮춥니다.

## 단축키

어떤 창이 앞에 있어도 작동합니다. *Settings → Hotkeys*에서 바꿀 수 있습니다.

| 단축키 | 하는 일 |
| --- | --- |
| `Ctrl+Shift+F12` | 모든 오버레이 닫기 |
| `Ctrl+Shift+F11` / `F10` | 모든 오버레이 숨기기 / 보이기 |
| `Ctrl+Shift+F9` | 모두 음소거 |
| `Ctrl+Shift+↑` / `↓` | 오버레이를 더 진하게 / 더 투명하게 |
| `Ctrl+Shift+L` | 오버레이가 마우스를 받아 끌어 옮길 수 있음. 다시 누르면 클릭이 통과 |
| `Ctrl+Shift+→` | 웹 대시보드의 다음 페이지 |
| `Ctrl+Shift+F8` | 이 목록을 화면에 표시 |
| `Ctrl+Shift+F7` | 화면 멈추기 / 풀기 |
| `Ctrl+Shift+F6` / `F5` / `F4` | 음악: 재생·일시 정지 / 다음 / 이전 |
| `Ctrl+Shift+F3` | 맨 앞 창을 다음 모니터로 옮기기 |
| `F12` | FrontEngine 바로 종료 |

FrontEngine 창에서는 `Ctrl+K`가 모든 페이지와 명령을 검색하고, `Ctrl+B`가 사이드바를 접습니다.

휴대폰이나 MIDI 컨트롤러로도 조작할 수 있습니다. *Settings → Remote control*를 보세요.

## 프리셋과 자동화

**프리셋**은 모든 페이지의 설정과 화면에 떠 있는 것을 이름 하나로 기억합니다. 클릭 한 번으로, 시작할 때, 또는 정해진 시각에 불러올 수 있습니다.
미디어와 함께 내보내면 파일 하나로 다른 컴퓨터에 옮길 수 있습니다.

FrontEngine은 스스로 움직이기도 합니다. 모두 *Settings* 페이지에 있습니다.

- 게임이나 영화가 화면을 채우거나 배터리를 쓰는 동안 오버레이 숨기기
- 어떤 프로그램이 앞으로 나오면 프리셋 적용하기
- "평일 9시부터 17시까지, 브라우저가 앞에 있으면 *Work* 불러오기" 같은 나만의 규칙 실행하기
- 자리를 비우면 오버레이를 화면 보호기로 보여 주기
- 항상 켜 두는 화면에서 여러 프리셋을 번갈아 보여 주기
- 몇 분마다, 또는 정해진 시각에 알려 주기

[프리셋과 설정의 모든 것](https://frontengine.readthedocs.io/en/latest/docs/Eng/presets.html)

## 언어

화면 언어는 English, 繁體中文, 简体中文, Deutsch, Русский, Français, Italiano입니다.
*Settings → Language*에서 바꾸면 바로 적용되고, 열려 있는 것은 닫히지 않습니다.

## 개인정보

다음 네 가지를 빼면 모든 것이 당신의 컴퓨터 안에 머뭅니다. 어느 것도 쓰기 전에는 작동하지 않습니다.

| 기능 | 무엇을 어디로 보내는가 |
| --- | --- |
| **글자 읽기**(번역, 질문, 또는 컴퓨터에서 읽지 못했을 때만) | 고른 글자나 그림을 Anthropic으로. 동의를 받은 뒤 당신의 API 키를 씁니다 |
| **펫과 대화** | 당신이 쓴 말을 Anthropic으로. 당신의 API 키를 씁니다 |
| **날씨** | 입력한 장소를 Open-Meteo로 |
| **휴대폰 리모컨** | 집 네트워크 밖으로 나가지 않습니다. 연결은 암호화되고 링크는 매번 바뀝니다 |

- API 키는 환경 변수 `ANTHROPIC_API_KEY`에서 읽기만 하고 저장하지 않습니다.
- 소리에 반응하는 기능은 음량만 읽습니다. 소리 자체를 보는 것은 스펙트럼뿐이며, 메모리에서 처리하고 녹음하지 않습니다.
- **화면을 공유하나요?** 회의 프로그램이 열려 있는 동안 다른 사람에게 보이는 화면에서 오버레이를 자동으로 뺄 수 있습니다.
  *Settings → Screen-sharing privacy*에서 설정합니다(Windows). 화면을 깔끔하게 하려는 것이지, 작정하고
  보려는 사람을 막아 주지는 않습니다.

## Windows, macOS, Linux

이 표에 없는 것은 세 플랫폼 모두에서 됩니다.

| 기능 | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| 소리에 반응, 스펙트럼, 마이크 | ✅ | 추가 설치 | PulseAudio 필요 |
| 다른 창 옮기고 정렬하기 | ✅ | 추가 설치 | X11 |
| 다른 창을 맨 위에 두기, 불투명도 바꾸기 | ✅ | — | X11 |
| 다른 창의 실시간 복사본 | ✅ | 추가 설치 | — |
| 펫이 다른 창에 앉기 | ✅ | 추가 설치 | `wmctrl` 필요 |
| 미디어 키, MIDI 컨트롤러, `F12`로 종료 | ✅ | 추가 설치 | — |
| 재생 중인 곡 | ✅ | — | — |
| 화면 공유 때 오버레이 숨기기 | ✅ | — | — |
| 한 가상 데스크톱에 머물기 | ✅ | — | — |

- **macOS**: `pip install "frontengine[macos]"`로 이 기능들을 추가합니다. macOS가 화면 기록, 마이크, 컴퓨터 제어 권한을 묻습니다.
  실제 Mac에서는 아직 확인하지 못했습니다.
- **Linux**: 소리에는 `parec`(`pulseaudio-utils` 패키지)이 필요하고 PipeWire에서도 됩니다. Wayland에서는 프로그램이 다른 창을 옮길
  수 없으므로, 그 기능에는 X11 세션을 쓰세요.
- *Help → Platform capabilities*에서 이 컴퓨터에서 되는 기능과 안 되는 이유를 볼 수 있습니다.

## 추가 콘텐츠

- **Steam 창작마당**: 프리셋, 장면, 펫의 집에 쓰는 가구·테마·설계도.
  *Presets → Manage Workshop*에서 받거나 직접 올릴 수 있습니다.
- 펫의 집 **가구 팩**은 그림을 담은 평범한 폴더입니다. [만드는 방법](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)
- **플러그인**은 자기 페이지를 더합니다. FrontEngine과 같은 권한으로 도는 Python 코드이니 믿을 수 있는 것만 설치하세요. 켜기
  전에는 불러오지 않으며, 플러그인마다 한 번씩 승인합니다.
- **Puppet 펫**(`.puppet`)에는 아직 공개되지 않은 Rigora 런타임이 필요합니다.
  [파일 형식](../docs/formats/interoperability.md)

## 개발자용

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # 화면 없이도 실행됩니다
python -m pyflakes frontengine/ exe/ tests/      # 문제가 없으면 아무것도 출력하지 않습니다
```

- [개발 안내서](../docs/development.md): Windows 프로그램 빌드, 실제 화면에서 확인, 다른 앱에 페이지 넣기, 릴리스
- [구조](../architecture_explore.md): 모든 모듈과 의존 관계
- [기여하기](../CONTRIBUTING.md): `dev`에서 브랜치를 만들고, 풀 리퀘스트 하나에 기능 하나

보안 문제를 찾았다면 비공개로 알려 주세요: [SECURITY.md](../SECURITY.md).

## 라이선스

[MIT](../LICENSE). [행동 강령](../Contributor_Covenant_Code_of_Conduct.md)도 읽어 주세요.
