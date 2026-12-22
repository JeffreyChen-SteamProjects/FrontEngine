# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <a href="README_ja.md">日本語</a> ·
  <a href="README_ko.md">한국어</a> ·
  <strong>Español</strong> ·
  <a href="README_fr.md">Français</a> ·
  <a href="README_de.md">Deutsch</a> ·
  <a href="README_pt-BR.md">Português (BR)</a> ·
  <a href="README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**Pon lo que quieras encima de la pantalla, o detrás de todo lo demás.**

Un vídeo en una esquina mientras trabajas. Un reloj, una nota, el tiempo. Una mascota que pasea por la barra de tareas y
tiene su propia casa. Nieve sobre el escritorio, un filtro que descansa la vista, un lápiz para dibujar en la pantalla
mientras presentas. FrontEngine lo mantiene todo a la vista, y tus clics siguen llegando a las ventanas de debajo.

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentación (en inglés)](https://frontengine.readthedocs.io/en/latest/docs/Eng/eng_index.html)
 · [Ver una demostración](https://youtu.be/fewogcb3b8Y)

![La ventana de FrontEngine](../image/FrontEngine.png)

## Contenido

- [Instalar](#instalar)
- [Tus primeros cinco minutos](#tus-primeros-cinco-minutos)
- [Qué puedes hacer](#qué-puedes-hacer)
- [Atajos de teclado](#atajos-de-teclado)
- [Ajustes guardados y automatización](#ajustes-guardados-y-automatización)
- [Privacidad](#privacidad)
- [Windows, macOS y Linux](#windows-macos-y-linux)
- [Complementos](#complementos)
- [Para desarrolladores](#para-desarrolladores)

## Instalar

| | |
| --- | --- |
| **Steam** | [FrontEngine en Steam](https://store.steampowered.com/app/2793470/FrontEngine/), con el Workshop |
| **Windows, sin instalador** | Descarga `FrontEngine-…-windows-x64.zip` de [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases), descomprímelo y abre `FrontEngine.exe` |
| **Python** | `pip install frontengine` y luego `frontengine` |

Necesitas Windows 10 u 11, macOS 13 o posterior, o Linux. Windows es la plataforma principal;
[algunas funciones solo existen ahí](#windows-macos-y-linux).

Con `pip` necesitas Python 3.11 o posterior. Python 3.14.0 a 3.14.4 no sirve, porque Qt puede fallar en ellos; usa 3.14.5 o
posterior. `frontengine --preset "Work"` empieza con unos ajustes guardados.

La interfaz no está en español, así que aquí los nombres de los botones aparecen en inglés, tal como se ven en pantalla.

## Tus primeros cinco minutos

1. **Suelta un archivo en la miniatura de tu pantalla**, en el centro de la ventana. Una imagen, un vídeo o un GIF aparece
   al instante en la pantalla real, donde lo sueltes.
2. **Colócalo.** En la miniatura, arrástralo para moverlo y tira de una esquina para cambiar su tamaño. La opacidad, el
   volumen y la velocidad están a la derecha. La pantalla real cambia mientras lo haces.
3. **Despeja la pantalla.** *Close all* está arriba a la derecha de la ventana. `Ctrl+Mayús+F12` hace lo mismo desde
   cualquier sitio.

Una capa puede tapar toda la pantalla, incluida la ventana de FrontEngine. Si te quedas atascado, **`F12` cierra
FrontEngine de inmediato**, en Windows y, con permiso, en macOS.

¿Buscas algo? Pulsa `Ctrl+K` y escribe lo que quieres hacer.

## Qué puedes hacer

### Poner cosas en la pantalla

- **[Vídeos](https://frontengine.readthedocs.io/en/latest/docs/Eng/video.html), [imágenes](https://frontengine.readthedocs.io/en/latest/docs/Eng/image.html) y [GIF](https://frontengine.readthedocs.io/en/latest/docs/Eng/gif_and_webp.html)** con la opacidad que quieras, en una
  pantalla o en todas, delante o detrás de tus ventanas. Una carpeta de imágenes se convierte en un pase de diapositivas.
- **[Páginas web](https://frontengine.readthedocs.io/en/latest/docs/Eng/web.html)**, como un chat o una emisión en directo. Varias direcciones pueden turnarse como un panel.
- **[Texto](https://frontengine.readthedocs.io/en/latest/docs/Eng/text.html)**: una nota, un reloj, una cuenta atrás, el tiempo o el contenido de un archivo que otro programa
  mantiene al día.
- **[Sonido](https://frontengine.readthedocs.io/en/latest/docs/Eng/sound.html)** de fondo y **[partículas](https://frontengine.readthedocs.io/en/latest/docs/Eng/particle.html)** como nieve u hojas.
- **[Escenas](https://frontengine.readthedocs.io/en/latest/docs/Eng/scene.html)** que combinan todo lo anterior. Coloca las capas con el ratón, anímalas, añade modelos 3D y
  guarda el resultado en un solo archivo.
- **[Fondos de escritorio](https://frontengine.readthedocs.io/en/latest/docs/Eng/wallpaper.html)** que cambian solos, con una carpeta por pantalla, y al ritmo de la música si
  quieres.

### Tener una mascota

- **[Mascota de escritorio](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet.html)**: elige uno de seis personajes. Pasea por la barra de tareas, trepa por los bordes
  de la pantalla y se sienta en tus ventanas. Dale de comer, acaríciala, lánzale una pelota y vístela con las 43 prendas de
  su armario. Te recuerda, y con el tiempo se encariña contigo.
- **[Casa de las mascotas](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)**: una casita donde tus mascotas viven por su cuenta. Duermen, comen, cocinan, juegan,
  hacen amigos y trabajan para ganar monedas. Tú amueblas y empapelas las habitaciones, cumples encargos, las mandas de viaje,
  recibes visitas y ves pasar las estaciones. La casa también puede estar en la parte inferior del escritorio.

### Trabajar más a gusto

- **[Concentración](https://frontengine.readthedocs.io/en/latest/docs/Eng/focus.html)**: oscurece todo menos la ventana que usas, o tapa lo que te distrae.
- **[Cuidado de la vista](https://frontengine.readthedocs.io/en/latest/docs/Eng/screen_care.html)**: filtros de color, una regla de lectura, avisos para descansar y una vista
  previa de los colores con daltonismo.
- **[Widgets](https://frontengine.readthedocs.io/en/latest/docs/Eng/widgets.html)**: notas adhesivas, una lista de tareas que importa calendarios, un monitor del sistema, un
  espectro musical y la canción que suena.

### Mostrar y capturar

- **[Presentar](https://frontengine.readthedocs.io/en/latest/docs/Eng/presentation.html)**: dibuja en la pantalla, resalta el puntero, muestra las teclas que pulsas, amplía,
  congela la imagen o abre una pizarra sin fin.
- **[Herramientas](https://frontengine.readthedocs.io/en/latest/docs/Eng/tools.html)**: toma un color, mide píxeles y ángulos, captura y anota una zona, copia el texto de una
  imagen, graba un GIF o un vídeo, mantén encima la ventana de otro programa o envía parte de la pantalla como cámara web.

### Tenerlo todo a mano

El **[Control Center](https://frontengine.readthedocs.io/en/latest/docs/Eng/control_center.html)** muestra todo lo que hay en pantalla. Cada elemento se puede atenuar,
silenciar, ocultar o cerrar por separado, o todos a la vez. Un solo interruptor baja la calidad de todo cuando importa la
batería.

## Atajos de teclado

Funcionan en todas partes, sea cual sea la ventana que esté delante. Cámbialos en
*Settings → Hotkeys*.

| Atajo | Qué hace |
| --- | --- |
| `Ctrl+Mayús+F12` | Cerrar todas las capas |
| `Ctrl+Mayús+F11` / `F10` | Ocultar / mostrar todas las capas |
| `Ctrl+Mayús+F9` | Silenciar todo |
| `Ctrl+Mayús+↑` / `↓` | Capas más / menos opacas |
| `Ctrl+Mayús+L` | Las capas reciben el ratón y se pueden arrastrar; otra vez para hacer clic a través de ellas |
| `Ctrl+Mayús+→` | Página siguiente del panel web |
| `Ctrl+Mayús+F8` | Mostrar esta lista en la pantalla |
| `Ctrl+Mayús+F7` | Congelar la pantalla o soltarla |
| `Ctrl+Mayús+F6` / `F5` / `F4` | Música: reproducir o pausar / siguiente / anterior |
| `Ctrl+Mayús+F3` | Pasar la ventana de delante al siguiente monitor |
| `F12` | Cerrar FrontEngine de inmediato |

Dentro de la ventana de FrontEngine, `Ctrl+K` busca en todas las páginas y comandos, y `Ctrl+B` pliega la barra lateral.

También puedes usar el teléfono o un controlador MIDI: mira *Settings → Remote control*.

## Ajustes guardados y automatización

Un **ajuste guardado** (*preset*) recuerda con un nombre cómo está cada página y qué hay en la pantalla. Cárgalo con un clic, al iniciar o a una hora.
Exportado con sus archivos, pasa a otro ordenador en un solo archivo.

FrontEngine también puede actuar solo. Todo esto está en la página *Settings*:

- ocultar las capas mientras un juego o una película llena la pantalla, o con batería
- aplicar un ajuste cuando un programa pasa delante
- seguir tus propias reglas, como «entre semana de 9 a 17, con el navegador delante, cargar *Work*»
- mostrar una capa como salvapantallas cuando no estás
- alternar varios ajustes en una pantalla siempre encendida
- recordarte algo, cada tantos minutos o a una hora

[Todo sobre los ajustes](https://frontengine.readthedocs.io/en/latest/docs/Eng/presets.html)

## Idiomas

La interfaz está en English, 繁體中文, 简体中文, Deutsch, Русский, Français e Italiano. Cámbiala en
*Settings → Language*; el cambio es inmediato y no se cierra nada de lo que tengas abierto.

## Privacidad

Todo se queda en tu ordenador, salvo estas cuatro funciones. Ninguna actúa hasta que la usas.

| Función | Qué se envía y adónde |
| --- | --- |
| **Leer texto**, solo para traducir, preguntar o cuando falla la lectura en tu ordenador | El texto o la imagen que elegiste, a Anthropic, con tu consentimiento y tu propia clave de API |
| **Hablar con la mascota** | Lo que le escribes, a Anthropic, con tu propia clave de API |
| **El tiempo** | El lugar que escribiste, a Open-Meteo |
| **Mando desde el teléfono** | Nada sale de tu red. La conexión va cifrada y el enlace cambia cada vez |

- La clave de API se lee de la variable de entorno `ANTHROPIC_API_KEY` y nunca se guarda.
- Lo que reacciona al sonido solo lee el volumen. Solo el espectro mira el sonido en sí, en memoria; no se graba nada.
- **¿Compartes tu pantalla?** FrontEngine puede quitar solo tus capas de la imagen que ven los demás mientras haya abierto un
  programa de reuniones. Configúralo en *Settings → Screen-sharing privacy* (Windows). Sirve para que
  la imagen quede limpia; no protege de alguien empeñado en mirar.

## Windows, macOS y Linux

Lo que no está en esta tabla funciona en los tres.

| Función | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Reaccionar al sonido, espectro, micrófono | ✅ | con el extra | con PulseAudio |
| Mover y ordenar otras ventanas | ✅ | con el extra | X11 |
| Mantener otra ventana encima, cambiar su opacidad | ✅ | — | X11 |
| Copia en vivo de otra ventana | ✅ | con el extra | — |
| Mascota sentada en otras ventanas | ✅ | con el extra | con `wmctrl` |
| Teclas multimedia, controlador MIDI, `F12` para salir | ✅ | con el extra | — |
| Canción que suena | ✅ | — | — |
| Ocultar las capas al compartir pantalla | ✅ | — | — |
| Quedarse en un solo escritorio virtual | ✅ | — | — |

- **macOS**: `pip install "frontengine[macos]"` añade estas funciones. macOS pide entonces permiso para grabar la pantalla,
  usar el micrófono y controlar el ordenador. Todavía no se han probado en un Mac.
- **Linux**: el sonido necesita `parec` (paquete `pulseaudio-utils`) y también funciona con PipeWire. En Wayland un programa
  no puede mover otras ventanas; para eso usa una sesión X11.
- *Help → Platform capabilities* muestra qué funciona en tu ordenador y por qué no funciona lo demás.

## Complementos

- **Steam Workshop**: ajustes, escenas, y muebles, temas y planos para la casa de las mascotas. Consíguelos o publica los
  tuyos en *Presets → Manage Workshop*.
- Los **paquetes de muebles** de la casa son simples carpetas con imágenes. [Cómo hacer uno](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)
- Los **plugins** añaden sus propias páginas. Un plugin es código Python con los mismos permisos que FrontEngine, así que
  instala solo los que te merezcan confianza. No se cargan hasta que lo actives, y apruebas cada uno una vez.
- Las **mascotas Puppet** (`.puppet`) necesitan el motor Rigora, que aún no se ha publicado.
  [Formatos de archivo](../docs/formats/interoperability.md)

## Para desarrolladores

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # funciona sin pantalla
python -m pyflakes frontengine/ exe/ tests/      # no muestra nada si todo está bien
```

- [Guía de desarrollo](../docs/development.md): compilar el programa de Windows, comprobaciones en una pantalla real,
  incrustar páginas en otra aplicación, publicar versiones
- [Arquitectura](../architecture_explore.md): cada módulo y de qué depende
- [Contribuir](../CONTRIBUTING.md): crea tu rama desde `dev`, una función por pull request

¿Has encontrado un problema de seguridad? Comunícalo en privado: [SECURITY.md](../SECURITY.md).

## Licencia

[MIT](../LICENSE). Lee también el [código de conducta](../Contributor_Covenant_Code_of_Conduct.md).
