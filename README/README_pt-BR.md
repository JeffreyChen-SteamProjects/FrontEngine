# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <a href="README_ja.md">日本語</a> ·
  <a href="README_ko.md">한국어</a> ·
  <a href="README_es.md">Español</a> ·
  <a href="README_fr.md">Français</a> ·
  <a href="README_de.md">Deutsch</a> ·
  <strong>Português (BR)</strong> ·
  <a href="README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**Coloque o que quiser por cima da tela, ou atrás de todo o resto.**

Um vídeo no canto enquanto você trabalha. Um relógio, um lembrete, a previsão do tempo. Um bichinho que passeia pela barra
de tarefas e tem a própria casa. Neve sobre a área de trabalho, um filtro que descansa os olhos, uma caneta para desenhar na
tela durante uma apresentação. O FrontEngine mantém tudo à vista, e seus cliques continuam chegando às janelas de baixo.

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentação (em inglês)](https://frontengine.readthedocs.io/en/latest/docs/Eng/eng_index.html)
 · [Ver uma demonstração](https://youtu.be/fewogcb3b8Y)

![A janela do FrontEngine](../image/FrontEngine.png)

## Conteúdo

- [Instalar](#instalar)
- [Seus primeiros cinco minutos](#seus-primeiros-cinco-minutos)
- [O que você pode fazer](#o-que-você-pode-fazer)
- [Atalhos de teclado](#atalhos-de-teclado)
- [Predefinições e automação](#predefinições-e-automação)
- [Privacidade](#privacidade)
- [Windows, macOS e Linux](#windows-macos-e-linux)
- [Extras](#extras)
- [Para desenvolvedores](#para-desenvolvedores)

## Instalar

| | |
| --- | --- |
| **Steam** | [FrontEngine na Steam](https://store.steampowered.com/app/2793470/FrontEngine/), com a Oficina |
| **Windows, sem instalador** | Baixe `FrontEngine-…-windows-x64.zip` em [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases), descompacte e abra `FrontEngine.exe` |
| **Python** | `pip install frontengine`, depois `frontengine` |

Você precisa do Windows 10 ou 11, do macOS 13 ou mais novo, ou do Linux. O Windows é a plataforma principal;
[alguns recursos só existem nele](#windows-macos-e-linux).

Com `pip` você precisa do Python 3.11 ou mais novo. O Python 3.14.0 a 3.14.4 não serve, porque o Qt pode travar nele; use o
3.14.5 ou mais novo. `frontengine --preset "Work"` começa com uma predefinição salva.

A interface não está em português, então os nomes dos botões aparecem aqui em inglês, como na tela.

## Seus primeiros cinco minutos

1. **Solte um arquivo na miniatura da sua tela**, no meio da janela. Uma imagem, um vídeo ou um GIF aparece na hora na tela
   de verdade, no ponto em que você soltar.
2. **Posicione.** Na miniatura, arraste para mover e puxe um canto para mudar o tamanho. Opacidade, volume e velocidade
   ficam à direita. A tela de verdade acompanha tudo.
3. **Limpe a tela.** *Close all* fica no canto superior direito da janela. `Ctrl+Shift+F12` faz o mesmo de qualquer
   lugar.

Uma sobreposição pode cobrir a tela inteira, inclusive a janela do FrontEngine. Se você ficar preso, **`F12` fecha o
FrontEngine na hora**, no Windows e, com permissão, no macOS.

Procurando algo? Pressione `Ctrl+K` e digite o que quer fazer.

## O que você pode fazer

### Colocar coisas na tela

- **[Vídeos](https://frontengine.readthedocs.io/en/latest/docs/Eng/video.html), [imagens](https://frontengine.readthedocs.io/en/latest/docs/Eng/image.html) e [GIFs](https://frontengine.readthedocs.io/en/latest/docs/Eng/gif_and_webp.html)** com a opacidade que quiser, em uma tela
  ou em todas, na frente ou atrás das suas janelas. Uma pasta de imagens vira uma apresentação de slides.
- **[Páginas da web](https://frontengine.readthedocs.io/en/latest/docs/Eng/web.html)**, como um chat ou uma transmissão ao vivo. Vários endereços podem se revezar como um
  painel.
- **[Texto](https://frontengine.readthedocs.io/en/latest/docs/Eng/text.html)**: um lembrete, um relógio, uma contagem regressiva, a previsão do tempo ou o conteúdo de um
  arquivo que outro programa mantém atualizado.
- **[Som](https://frontengine.readthedocs.io/en/latest/docs/Eng/sound.html)** ao fundo e **[partículas](https://frontengine.readthedocs.io/en/latest/docs/Eng/particle.html)** como neve ou folhas.
- **[Cenas](https://frontengine.readthedocs.io/en/latest/docs/Eng/scene.html)** que juntam tudo isso. Organize as camadas com o mouse, anime, inclua modelos 3D e salve o
  resultado em um só arquivo.
- **[Papéis de parede](https://frontengine.readthedocs.io/en/latest/docs/Eng/wallpaper.html)** que mudam sozinhos, com uma pasta para cada tela, e no ritmo da música, se quiser.

### Ter um bichinho

- **[Bichinho na área de trabalho](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet.html)**: escolha um de seis personagens. Ele passeia pela barra de tarefas, sobe
  pelas bordas da tela e senta nas suas janelas. Dê comida, faça carinho, jogue uma bola e vista-o com as 43 peças do
  guarda-roupa. Ele se lembra de você e se apega com o tempo.
- **[Casa dos bichinhos](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)**: uma casinha onde eles vivem por conta própria. Dormem, comem, cozinham, brincam, fazem
  amigos e trabalham para ganhar moedas. Você mobília os cômodos, escolhe o papel de parede, atende encomendas, manda-os viajar, recebe
  visitas e vê as estações passarem. A casa também
  pode ficar na parte de baixo da área de trabalho.

### Trabalhar com mais conforto

- **[Foco](https://frontengine.readthedocs.io/en/latest/docs/Eng/focus.html)**: escureça tudo menos a janela em uso, ou cubra o que distrai você.
- **[Cuidado com os olhos](https://frontengine.readthedocs.io/en/latest/docs/Eng/screen_care.html)**: filtros de cor, uma régua de leitura, lembretes de pausa e uma prévia das
  cores para quem tem daltonismo.
- **[Widgets](https://frontengine.readthedocs.io/en/latest/docs/Eng/widgets.html)**: notas adesivas, uma lista de tarefas que importa calendários, um monitor do sistema, um
  espectro musical e a música que está tocando.

### Mostrar e capturar

- **[Apresentar](https://frontengine.readthedocs.io/en/latest/docs/Eng/presentation.html)**: desenhe na tela, destaque o ponteiro, mostre as teclas que você aperta, amplie,
  congele a imagem ou abra um quadro branco sem fim.
- **[Ferramentas](https://frontengine.readthedocs.io/en/latest/docs/Eng/tools.html)**: pegue uma cor, meça pixels e ângulos, capture e anote uma área, copie o texto de uma
  imagem, grave um GIF ou um vídeo, mantenha a janela de outro programa na frente ou envie parte da tela como webcam.

### Ter tudo sob controle

O **[Control Center](https://frontengine.readthedocs.io/en/latest/docs/Eng/control_center.html)** lista tudo o que está na tela. Cada item pode ser atenuado, silenciado,
escondido ou fechado sozinho, ou todos juntos. Uma única chave reduz a qualidade de tudo quando a bateria importa.

## Atalhos de teclado

Funcionam em qualquer lugar, seja qual for a janela da frente. Mude-os em
*Settings → Hotkeys*.

| Atalho | O que faz |
| --- | --- |
| `Ctrl+Shift+F12` | Fechar todas as sobreposições |
| `Ctrl+Shift+F11` / `F10` | Esconder / mostrar todas as sobreposições |
| `Ctrl+Shift+F9` | Silenciar tudo |
| `Ctrl+Shift+↑` / `↓` | Sobreposições mais / menos opacas |
| `Ctrl+Shift+L` | As sobreposições recebem o mouse e podem ser arrastadas; de novo para clicar através delas |
| `Ctrl+Shift+→` | Próxima página do painel da web |
| `Ctrl+Shift+F8` | Mostrar esta lista na tela |
| `Ctrl+Shift+F7` | Congelar a tela ou soltá-la |
| `Ctrl+Shift+F6` / `F5` / `F4` | Música: tocar ou pausar / próxima / anterior |
| `Ctrl+Shift+F3` | Levar a janela da frente para o próximo monitor |
| `F12` | Fechar o FrontEngine na hora |

Na janela do FrontEngine, `Ctrl+K` procura em todas as páginas e comandos, e `Ctrl+B` recolhe a barra lateral.

Você também pode usar o celular ou um controlador MIDI: veja *Settings → Remote control*.

## Predefinições e automação

Uma **predefinição** (*preset*) guarda com um nome como cada página está configurada e o que está na tela. Carregue com um clique, ao iniciar ou em
um horário. Exportada com suas mídias, ela passa para outro computador em um só arquivo.

O FrontEngine também age sozinho. Tudo isto está na página *Settings*:

- esconder as sobreposições enquanto um jogo ou filme ocupa a tela, ou na bateria
- aplicar uma predefinição quando um programa vem para a frente
- seguir suas próprias regras, como "em dias úteis das 9 às 17, com o navegador na frente, carregar *Work*"
- mostrar uma sobreposição como protetor de tela quando você se ausenta
- alternar várias predefinições em uma tela sempre ligada
- lembrar você de algo, a cada tantos minutos ou em um horário

[Tudo sobre predefinições e configurações](https://frontengine.readthedocs.io/en/latest/docs/Eng/presets.html)

## Idiomas

A interface está em English, 繁體中文, 简体中文, Deutsch, Русский, Français e Italiano. Mude em
*Settings → Language*; vale na hora, e nada do que está aberto é fechado.

## Privacidade

Tudo fica no seu computador, com exceção destes quatro recursos. Nenhum age até você usá-lo.

| Recurso | O que é enviado, e para onde |
| --- | --- |
| **Ler texto**, só para traduzir, perguntar ou quando a leitura no seu computador falha | O texto ou a imagem que você escolheu, para a Anthropic, com seu consentimento e sua própria chave de API |
| **Conversar com o bichinho** | O que você escreve para ele, para a Anthropic, com sua própria chave de API |
| **Previsão do tempo** | O lugar que você digitou, para o Open-Meteo |
| **Controle pelo celular** | Nada sai da sua rede. A conexão é criptografada e o link muda a cada vez |

- A chave de API é lida da variável de ambiente `ANTHROPIC_API_KEY` e nunca é salva.
- O que reage ao som lê apenas o volume. Só o espectro olha o som em si, na memória; nada é gravado.
- **Vai compartilhar a tela?** O FrontEngine pode tirar sozinho as suas sobreposições da imagem que os outros veem enquanto um
  programa de reunião estiver aberto. Configure em *Settings → Screen-sharing privacy* (Windows).
  Serve para manter a imagem limpa; não protege de quem está decidido a olhar.

## Windows, macOS e Linux

O que não está nesta tabela funciona nos três.

| Recurso | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Reagir ao som, espectro, microfone | ✅ | com o extra | com PulseAudio |
| Mover e organizar outras janelas | ✅ | com o extra | X11 |
| Manter outra janela na frente, mudar sua opacidade | ✅ | — | X11 |
| Cópia ao vivo de outra janela | ✅ | com o extra | — |
| Bichinho sentado em outras janelas | ✅ | com o extra | com `wmctrl` |
| Teclas de mídia, controlador MIDI, `F12` para sair | ✅ | com o extra | — |
| Música que está tocando | ✅ | — | — |
| Esconder as sobreposições ao compartilhar a tela | ✅ | — | — |
| Ficar em uma só área de trabalho virtual | ✅ | — | — |

- **macOS**: `pip install "frontengine[macos]"` acrescenta esses recursos. O macOS então pede permissão para gravar a tela, usar
  o microfone e controlar o computador. Eles ainda não foram testados em um Mac.
- **Linux**: o som precisa do `parec` (pacote `pulseaudio-utils`) e também funciona com PipeWire. No Wayland, um programa não
  pode mover outras janelas; use uma sessão X11 para isso.
- *Help → Platform capabilities* mostra o que funciona no seu computador e por que o resto não funciona.

## Extras

- **Oficina Steam**: predefinições, cenas, e móveis, temas e plantas para a casa dos bichinhos. Obtenha ou publique os seus em
  *Presets → Manage Workshop*.
- Os **pacotes de móveis** da casa são simples pastas de imagens. [Como fazer um](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)
- Os **plugins** acrescentam páginas próprias. Um plugin é código Python com os mesmos direitos do FrontEngine, então instale
  só o que você confia. Eles não carregam até você ativar, e você aprova cada um uma vez.
- Os **bichinhos Puppet** (`.puppet`) precisam do motor Rigora, que ainda não foi publicado.
  [Formatos de arquivo](../docs/formats/interoperability.md)

## Para desenvolvedores

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # funciona sem tela
python -m pyflakes frontengine/ exe/ tests/      # não mostra nada quando está tudo certo
```

- [Guia de desenvolvimento](../docs/development.md): compilar o programa para Windows, verificar em uma tela real,
  incorporar páginas em outro aplicativo, publicar versões
- [Arquitetura](../architecture_explore.md): cada módulo e do que ele depende
- [Contribuir](../CONTRIBUTING.md): crie seu branch a partir de `dev`, um recurso por pull request

Encontrou um problema de segurança? Avise em particular: [SECURITY.md](../SECURITY.md).

## Licença

[MIT](../LICENSE). Leia também o [código de conduta](../Contributor_Covenant_Code_of_Conduct.md).
