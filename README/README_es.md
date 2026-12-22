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

**Pon lo que quieras encima de tu pantalla — o debajo de ella.**

FrontEngine es una aplicación de superposición de escritorio. Vídeo, imágenes, GIFs, páginas
web, texto, partículas, sonido y una mascota animada pueden colocarse sobre cualquier otra
ventana (con paso de clics, de modo que lo que hay debajo sigue funcionando), o detrás de
ellas como un fondo de pantalla animado. Alrededor de eso hay un conjunto de herramientas para
la propia pantalla: filtros de descanso visual, anotación de presentaciones, medición y
captura, máscaras de concentración y widgets de escritorio.

[Apoya este proyecto en Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentación](https://frontengine.readthedocs.io/en/latest/)
 · [Mira una demostración](https://youtu.be/fewogcb3b8Y)

![FrontEngine UI](../image/FrontEngine.png)

---

## Instalación

Se admite Python 3.11 o posterior, excepto de 3.14.0 a 3.14.4. Para Python 3.14, use 3.14.5 o posterior. Windows 10/11 es el objetivo principal; macOS y Linux ejecutan la
aplicación, con las diferencias de plataforma indicadas en [Compatibilidad de plataformas](#compatibilidad-de-plataformas).

Se reprodujo un fallo nativo de Qt en Windows con Python 3.14.4; los parches anteriores de 3.14 se excluyen por precaución. Vuelva a crear los entornos virtuales existentes con un intérprete compatible y úselo también para ejecutar el código fuente. Los EXE que incluyen una versión excluida deben recompilarse con un intérprete compatible. Actualizar el paquete FrontEngine no actualiza Python.

```bash
pip install frontengine

frontengine                    # or: python -m frontengine
frontengine --preset "Work"    # apply a saved preset on launch
```

Los binarios precompilados para Windows están en la
[página de Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases),
y la versión de Steam distribuye la misma aplicación con compatibilidad con el Workshop.

> **Cómo salir.** Las superposiciones pueden cubrir toda la pantalla, incluida la propia
> ventana de FrontEngine, así que hay dos vías de escape que no necesitan el ratón:
> `Ctrl+Shift+F12` cierra todas las superposiciones, y **F12 sale de la aplicación por
> completo** desde cualquier lugar (Windows; macOS necesita permiso de Accesibilidad — consulta *Ayuda → Cómo forzar el cierre*).

---

## Lo que pone en pantalla

La barra lateral agrupa las páginas por su propósito. Esta sección la sigue.

Cada página tiene un icono en la barra lateral, y el cuadro de búsqueda de arriba (Ctrl+K) abre Comandos. La barra de menús tiene cuatro menús: Funciones, Preajustes, Ajustes (el idioma es la primera entrada) y Ayuda (con la documentación en línea). En una ventana ancha, las tarjetas de las páginas de ajustes quedan en una columna centrada; el hogar de mascotas y el editor de escenas usan todo el ancho.

**Inicio**, la página de arriba del todo en la barra lateral, es la forma más rápida de empezar: suelta en cualquier punto de ella una imagen, un vídeo, un GIF, un sonido o un archivo `.puppet`, o pulsa *Elegir un archivo...*, y aparece en pantalla con los ajustes de su propia página. Ocho botones llevan a la página para escribir en la pantalla, mostrar una página web, componer una escena, cambiar el fondo, las notas y medidores, descansar la vista, concentrarse y presentar. Debajo están lo que hay ahora en pantalla, los últimos archivos mostrados (un clic vuelve a mostrar uno), tus preajustes y lo que espera en el hogar de mascotas.

**Ajustes** también es una página, justo debajo del Centro de control: todas las opciones de la aplicación en un solo lugar, agrupadas en Apariencia, Inicio, Automatización, Atajos y control remoto, Privacidad y datos, y Avanzado, cada una con una línea que dice qué hace y si está activada. El menú Ajustes contiene las mismas entradas en submenús y Comandos encuentra cada una por su nombre, así que una ruta como *Ajustes → Reglas* en este documento se refiere a esa entrada en cualquiera de los dos sitios.

### Hogar

**Hogar de mascotas** — la página con la que se abre la ventana la primera vez. Tus mascotas guardadas se mudan a un pequeño hogar, viven allí por su cuenta y trabajan para ganar monedas.

- *Crear un hogar* da una cama, una mesa de comedor, un escritorio y 10 monedas. No se crea ni se inicia nada hasta que lo pulses, y todas las demás herramientas funcionan sin hogar. Antes de crear el hogar, cada mascota guardada aparece en *Mascotas que se mudan contigo*, todas marcadas; desmarca las que deben quedarse donde están. Las marcadas se mudan tal cual - misma identidad, nombre, cercanía, ánimo, saciedad, energía, aspecto y armario -, no se copia ni se reinicia nada, y una mascota que se quedó fuera puede mudarse después desde la pestaña Residentes sin que el kit inicial se entregue otra vez. El año del hogar tiene cuatro estaciones de siete días de juego - primavera, verano, otoño, invierno -, que aparecen en la línea de estado y como pétalos, hojas que caen o nieve en el cielo de la vista general (quietos con *Reducir movimiento*); en invierno la lluvia cae como nieve. Cada estación ofrece un objetivo propio (cultivar flores, jugar, cosechar hierbas, relajarse) que se paga una vez; una estación perdida vuelve al año siguiente. Sin mascotas guardadas, *Crear un hogar* trae también una primera mascota y la selecciona.
- *Mudarse* trae una mascota guardada; *Nueva mascota* crea una. Una mascota vive en el hogar o en el escritorio, nunca en ambos a la vez; su energía, saciedad, ánimo y afecto se conservan y vuelven a su perfil cuando se muda.
- *Organizar* coloca muebles del almacén en el suelo. Una vista previa roja explica por qué un sitio no sirve (fuera del hogar, ya hay algo, bloquea la entrada); Esc termina. *Guardar* devuelve un mueble al almacén, y el trabajo en él se pausa conservando su progreso. Al organizar, arrastra un mueble o selecciónalo y pulsa ← / → para moverlo de a una celda; *Deshacer* y *Rehacer* (Ctrl+Z / Ctrl+Y) cubren cada cambio. *Copiar distribución* pone un código en el portapapeles (solo muebles y posiciones: sin mascotas, monedas ni nada personal) y *Pegar distribución* lo lee de nuevo; cuatro distribuciones listas (*Hogar inicial*, *Rincón acogedor*, *Taller*, *Estudio jardín*) muestran lo que falta y su precio antes de que *Aplicar distribución* lo compre y lo coloque todo, y la distribución anterior queda a un *Deshacer*. *Pintar áreas en el suelo* etiqueta tramos de suelo como *Vivienda*, *Trabajo*, *Ocio* o *Comedor* (o quita la etiqueta); las mascotas prefieren los muebles de un área pensada para lo que hacen, sin que se les prohíba nada más. Con un segundo monitor, *Añadir una zona en esa pantalla* le da al hogar una zona allí con su propia franja y *Mover esta zona allí* mueve una; una mascota cambia de zona solo con *Mudar a esa zona*. Si se desconecta un monitor, las mascotas de su zona esperan y los muebles se quedan donde estaban - no se copia nada - y siguen cuando vuelve la pantalla. El *Árbol para gatos* y la *Pared de escalada* están en alto: una mascota juguetona sube sola, las demás necesitan *Escaleras para mascotas* al lado, y si no, la vista previa en rojo indica *Nadie podría subir* - los puestos de trabajo siempre quedan en el suelo. *La entrada lleva a* une las entradas de dos zonas en un paso: las mascotas a veces van de visita en su tiempo libre y vuelven a su propia cama a la hora de dormir, nunca hacia una pantalla desconectada. *Compartir plano…* guarda las habitaciones y los muebles de todo el hogar en un archivo JSON - sin mascotas, nombres, monedas, objetivos, nombres de pantalla ni nada personal - y *Visitar un plano…* abre ese archivo en solo lectura: recorres sus habitaciones, nada funciona, se compra ni se guarda, y nada sale a internet. Un archivo que no es un plano se rechaza; los muebles que este FrontEngine no tiene se enumeran en lugar de mostrarse.
- El *Trabajo* no necesita ajustes: en su horario laboral las mascotas toman lo que permiten sus puestos, primero su propio oficio, usando solo materiales que ya están en la mochila; la pestaña muestra qué hace cada una con una imagen de lo que fabrica, y cualquier trabajo se puede cancelar. Cada unidad terminada paga una sola vez y una cancelada no paga nada. Los muebles iniciales se colocan solos, *Colocar* pone una pieza del almacén en el primer hueco libre (o *Organizar* y hacer clic en el suelo), los muebles comprados en la *Tienda* van directos al hogar, y las recompensas de *Primeros pasos* terminadas y los encargos para los que tienes las mercancías se resuelven solos. La tienda, la mochila y el almacén muestran cada pieza con una imagen. Los nombres y precios aparecen en líneas separadas, el tamaño de las casillas se adapta a la fuente y los nombres largos completos siguen disponibles en las descripciones emergentes. La pestaña *Configuración* solo conserva mostrar el hogar en el escritorio y reducir el movimiento. Los puestos de trabajo se pueden *mejorar* dos veces desde su menú contextual o la pestaña Muebles (precio según el mueble y el nivel, gratis al organizar libremente); todos los puestos del mismo tipo comparten el nivel, así que guardarlos o reorganizar nunca lo pierde, y cada nivel trabaja un cuarto más rápido. Una mascota con tiempo libre puede ir a echar una mano a otra que trabaja - hasta dos ayudantes, cada uno suma un cuarto de velocidad - y aprende un poco de ese oficio. Los trabajos automáticos dejan de fabricar un bien cuando el almacén ya tiene veinte. Los muebles muestran lo que pasa en ellos: un punto mientras se usan, la herramienta del oficio (✎ ❀ ⚒) mientras una mascota trabaja allí y un ✓ unos segundos tras terminar un trabajo. Con *Las mascotas trabajan durante mis sesiones de concentración* activado, iniciar el temporizador de la página Mascota pone en cola una petición de trabajo para cada mascota libre - no se interrumpe nada de lo que hace, el trabajo da las recompensas habituales y nada lee lo que escribes ni castiga una pausa - y un descanso o parar el temporizador solo retira las peticiones que puso el propio hogar. Cada oficio tiene un trabajo avanzado para una mascota con nivel 4 de habilidad en un hogar de nivel 4: *Escribir una novela* (120 monedas), *Hacer un ramo* (tres flores en un ramo que vale 30) y *Construir una caja de música* (tres maderas y un juguete en una caja de música que vale 80).
- La *Tienda* vende más muebles; al vender se recupera como mucho la mitad del precio, y la cama, la mesa y el escritorio básicos nunca se venden. El hogar tiene 45 muebles, cada uno con un uso o estilo propio (camas desde un cojín hasta una litera, mesas, varios puestos por oficio, un sofá, un puf, una piscina de bolas, un piano, una alfombra, un acuario y más); algunos se abren con un nivel de hogar más alto, indicado en la tienda, igual que los cuentos, las flores y los taburetes. La pestaña *Colección* reúne la guía de muebles (cada pieza y cómo conseguirla), lo que hicieron las mascotas y el álbum de fotos. El objetivo *Elegir una rutina* pasó a ser *Colocar una decoración*, porque las rutinas son automáticas; una partida antigua conserva su estado. Los paquetes de muebles añaden piezas a la tienda y a la colección: cada uno es una carpeta en `pet-home-packs` (*Abrir la carpeta de paquetes* en la pestaña Ajustes) con un `pack.json` - formato `frontengine.home-pack` versión 1, un id estable igual al nombre de la carpeta, nombre, origen y licencia, y hasta 64 piezas con id, nombre, categoría, ancho, sólido o no, puntos de interacción, uso, posturas deseadas, precio y confort - más una imagen `furniture/warm_home/<art>.png` por pieza (otros temas opcionales) y un `thumbnail.png`. Un paquete se rechaza entero, con el motivo en la pestaña Ajustes, por campos desconocidos, una ruta o enlace que sale de él, una imagen que no es PNG o supera 2 MB, un id duplicado o cualquier archivo ejecutable; nada de un paquete se ejecuta nunca. Las piezas pasan a ser `<pack>__<id>`, y las de un paquete quitado esperan en la partida hasta que vuelva. La segunda colección añade lámpara de pie, plantas colgantes, armario, futón, kotatsu, televisor, chimenea, caballito balancín, telescopio y ducha. Las mascotas ahora también usan el caballete (pintar), el acuario y el reloj de pie (mirar) y el armario (arreglarse); solo las lámparas, las plantas, la alfombra y la escalera para mascotas son decorativas. Los personajes incluidos tienen animaciones propias para leer en la estantería, tocar el piano, pintar, mirar el acuario, el reloj, la tele, la chimenea y el telescopio, bañarse en la bañera o la ducha y admirarse ante el armario, vestidos o no; un personaje de terceros que no la tenga usa la pose más cercana que tenga.
- Un paquete también puede traer temas - un nombre, el tema integrado cuyas imágenes de muebles usa y colores para el suelo y el cielo de día y de noche -, que se suman a la lista de temas de la pestaña Muebles; un paquete solo con temas es válido. Un hogar que usa un tema de un paquete que ya no está lo conserva y se ve como el hogar cálido hasta que el paquete vuelva. Los paquetes de muebles, los temas y los planos también están en Steam Workshop como tipos propios: los paquetes y temas suscritos aparecen en el hogar la próxima vez que se inicia FrontEngine, y un plano suscrito se abre como visita de solo lectura. Un plano indica los paquetes de contenido que necesita, y tanto la lista del Workshop como la visita dicen cuáles faltan.
- La página se organiza como una pantalla de juego: el hogar arriba, con el día, la hora, el clima, las monedas y *Iniciar* / *Pausa* en una línea, y debajo las pestañas *Residentes*, *Trabajo*, *Muebles*, *Tienda*, *Mochila*, *Metas*, *Bandeja*, *Colección* y *Configuración*, así el hogar sigue a la vista mientras las usas. Mientras no haya hogar, arriba se ven la cama, la mesa y el escritorio con los que empieza uno nuevo, junto a *Crear un hogar*. Bajo la vista general están *Volver al escritorio*, *Mochila*, *Objetivos* y el zoom (− / + o Ctrl+rueda), y la lista *Te espera* con lo que el hogar no resuelve solo (una mascota por mudarse, notas sin leer, muebles en el almacén, trabajos esperando materiales, una fiesta lista, un deseo); un clic abre la pestaña correspondiente. Al organizar, la franja del escritorio muestra *Terminar de organizar*, porque nunca toma el teclado. Una partida de un FrontEngine más nuevo ofrece *Obtener el último FrontEngine*. *Organización libre* cambia a un hogar aparte (``pet-home-sandbox.json``) con todos los muebles, sin costes ni monedas; nada de lo que pasa allí llega al hogar gestionado, a sus monedas y metas ni a los valores de las mascotas. Al cambiar de uno a otro primero se guarda y lo que hacían las mascotas se detiene sin recompensa.
- El tiempo solo pasa mientras el hogar está en marcha (*Iniciar* / *Pausar*); el tiempo con FrontEngine cerrado o el equipo en suspensión nunca se simula. El hogar se guarda en `pet-home.json` junto a tus ajustes, con la copia buena anterior en `pet-home.json.bak`. Una partida ilegible o de una versión más nueva nunca se sobrescribe: la página ofrece la copia de seguridad o conserva el archivo antiguo y empieza un hogar nuevo. Cuando un guardado fallido se completa al reintentarlo, su mensaje de error desaparece; la Bandeja conserva el historial de errores. Si al salir no se pueden guardar los ajustes, el estado de las mascotas o del hogar, las notas, la última sesión o el historial de uso, FrontEngine permanece abierto para que puedas corregir el problema y reintentarlo. No se revierten los guardados anteriores que tuvieron éxito ni las actividades canceladas.

La etiqueta de accesibilidad de la lista de trabajos sigue el idioma de la interfaz.

La lista de trabajos resalta su borde al recibir el foco del teclado, incluso antes de seleccionar un trabajo.

Cada proceso tiene una ventana de control de FrontEngine. Su carpeta de ajustes permanece reservada hasta que terminan sus tareas en segundo plano y se cierran sus ventanas; otro proceso no puede abrir la misma carpeta. JEditor y PyBreeze reutilizan la ventana integrada y permanecen abiertos si falla el guardado o el cierre sigue pendiente.

En ventanas estrechas, el estado del hogar aparece encima de los botones de acción, que pasan a otra línea cuando es necesario. Al terminar de cerrar una superposición GIF, su archivo de origen se puede mover o eliminar.

La generación de mascotas, las vistas previas, los guardarropas predeterminados de las mascotas del escritorio y los residentes del hogar y las imágenes del hogar usan el directorio de datos de la página de ajustes, aunque el anfitrión cambie su directorio de trabajo. Se conserva cualquier biblioteca de mascotas indicada explícitamente. Las fotos del hogar, el álbum y la carpeta de paquetes de contenido locales usan el mismo directorio de datos. Las fotos nuevas aparecen en el álbum en cuanto se guardan correctamente, incluso con el hogar en pausa.

Las acciones de los paneles del hogar se rechazan durante la preparación y ejecución del cierre; los resultados del selector de planos se comprueban de nuevo antes de usarlos. Cancelar el cierre permite nuevas acciones sin repetir las rechazadas.

Tras crear un hogar, los accesos y los textos largos de botones y casillas se ajustan en varias líneas en ventanas estrechas. Los controles se adaptan al panel; el dibujo del hogar conserva su desplazamiento horizontal independiente. Los nombres y las indicaciones del mueble seleccionado se ajustan en varias líneas en paneles estrechos para que la pestaña Muebles no ensanche las demás pestañas del hogar. El título del hogar y los recuentos de muebles de Mochila y Colección también se ajustan en varias líneas en paneles estrechos.

Los mensajes de acciones del hogar cambian con el idioma y conservan cantidades, rutas y detalles originales de los errores. Guardar correctamente elimina el aviso de fallo correspondiente sin borrar mensajes posteriores.

Los encargos diarios se actualizan en pantalla al cambiar el día del juego, aunque no ocurra otro evento de vida o recompensa. Haz doble clic en un encargo de la pestaña *Objetivos*, o elígelo en *Encargos* en la barra de herramientas de la franja del escritorio, para enviar una mascota a fabricar lo que aún falta: va la mascota que vive donde hay un puesto de trabajo adecuado y tiene habilidad suficiente (primero la que tiene la personalidad de ese oficio, luego la más hábil y luego la que tiene menos trabajo), sin interrumpir lo que está haciendo. Primero se cuenta lo que ya cubren el almacén y los trabajos pendientes, un encargo que ya se puede completar se entrega en el acto y, cuando nadie puede ir, se muestra el motivo: no hay puesto de trabajo, falta habilidad, faltan materiales o se necesita un nivel de hogar más alto.

Los eventos existentes de la bandeja de entrada cambian de idioma y conservan sus repeticiones, nombres originales de mascotas y recompensas. Las notas nuevas y marcar todo como leído actualizan la lista de pendientes de inmediato, incluso con el hogar en pausa.

Los hosts que integran páginas de ajustes individuales deben pasar una DefaultSettingsLifetime explícita mediante lifetime=. Guarde y detenga la página antes de cerrar ese ciclo de vida y espere su señal finished antes de salir del host. [Runtime lifetime API](../docs/formats/runtime-lifetime.md)
- Las mascotas vestidas con un personaje por capas (un personaje INKSIDE integrado o uno del armario) aparecen en el hogar tal como son: caminan cuando van de camino, se sientan en el escritorio o el sillón, duermen en la cama, comen en la mesa, juegan en el baúl de juguetes, se saludan y miran hacia donde caminan. *Armario…* en un residente abre el armario de siempre, y un atuendo nuevo aparece al momento en el hogar. Los personajes se cargan en segundo plano; mientras tanto aparece un marcador de color. Las mascotas Puppet que ya han estado en el escritorio aparecen en el hogar como una imagen fija tomada de su propio lienzo: rebotan al caminar, saltan al jugar y se acurrucan para dormir. Las mascotas que aún no tienen personaje aparecen como uno de los personajes integrados, siempre el mismo, y lo llevan desde entonces en cuanto se ponen en el escritorio. Los personajes integrados tienen poses propias, vestidos, con otros colores o no: duermen en la cama, se sientan en el sillón, comen, juegan, escriben en el escritorio, riegan la jardinera y martillean en el banco de trabajo, y leen, tocan música, pintan, miran, se bañan y se visten en los muebles hechos para ello (sentarse, dormir, comer y jugar también en el escritorio de la computadora). Una mascota que aún lleva una versión anterior de un personaje integrado pasa automáticamente a la actual, conservando su ropa y colores. Al abrir el armario de una mascota que aún no tiene personaje, ya está elegido el personaje integrado con el que aparece en el hogar, así que vistes justo a la mascota que pulsaste; nada se guarda hasta *Aplicar*, y un personaje que aún no está instalado se dibuja primero.
- Cuatro *modos* para el hogar: *Normal*; *Concentración*, que mantiene en silencio la franja del escritorio (sin burbujas ni fichas); *Reunión*, que oculta el hogar, lo pausa y lo indica; y *Ahorro de energía*, que dibuja la franja a 15 fotogramas por segundo sin frenar la vida de las mascotas. Mientras compartes pantalla se activa el modo reunión. La *Bandeja* reúne trabajo terminado, necesidades, momentos y problemas, agrupa repeticiones en una línea y nunca salta ni toma el foco; las comidas y siestas que las mascotas hacen solas nunca aparecen.
- El hogar tiene días, noches y clima: el cielo de la vista general sigue el reloj del juego del amanecer a la noche, y los periodos despejados, nublados o lluviosos cambian cada seis horas de juego, elegidos por el propio hogar, así que siempre son iguales. El clima es solo ambiente; nunca rompe nada ni te hace esperar. Tres temas (*Hogar cálido*, *Estudio verde*, *Estudio nocturno*) cambian los colores, nunca la distribución. Los muebles se dibujan como imágenes de dibujos animados con contorno, modeladas en Blender y coloreadas según cada tema; el nombre de un mueble aparece mientras está seleccionado o al distribuir. La lluvia, las noches estrelladas, un primer amigo cercano, mejorar en un oficio, un hogar verde, una casa llena, un primer relato y una buena cosecha se suman a los momentos, doce en total. *Reducir el movimiento* evita que las mascotas se deslicen entre pasos y deja quieta la lluvia; cada suceso también aparece escrito en la ficha y en la lista de momentos, y el hogar no emite sonidos.
- El sonido ambiente está apagado hasta que lo activas en la pestaña *Ajustes*, con su propio volumen: pájaros de día, grillos de noche, lluvia o un suave viento invernal con ese clima. Calla mientras el hogar está en pausa, en una reunión o el equipo está bloqueado. En la franja del escritorio, la tarde y la noche oscurecen suavemente muebles y mascotas; las partes vacías de la franja siguen transparentes, así que los clics llegan a las ventanas de detrás. Cuando llueve o nieva, también caen gotas o copos sobre la franja, en una capa propia que nunca toma el ratón ni el foco; se detienen en los modos de concentración y reunión y quedan quietos con *Reducir movimiento*.
- Los *Objetivos* crecen con el hogar: un nivel que sube con hitos alcanzados viviendo (los tres oficios, más residentes, más muebles, amistades estrechas), diez objetivos de *Primeros pasos* con pequeñas recompensas que se cobran solas (puedes saltarlos cuando quieras y siguen visibles), tres *encargos* al día que compran mercancías por monedas sin rachas ni castigos por días perdidos, un pequeño deseo por mascota que explica cómo cumplirlo y nunca caduca, momentos como cumpleaños, la primera creación hecha a mano o una cena entre amigos, y una fiesta del hogar única cuando conviven dos o más mascotas y ya se practicaron los tres oficios. *Hacer una foto* guarda el dibujo del hogar en `pet-album` junto a tus ajustes; no se captura nada de tu escritorio. La mochila muestra cuánto de la colección de muebles tienes.
- Las mascotas también necesitan comodidad y compañía. Camas, sillones y adornos hacen el hogar cómodo; poca comodidad afecta al ánimo. Las mascotas se saludan, comparten comidas y juegos, se hacen más amigas y a veces discuten por el último asiento libre. Cada una tiene una personalidad fija (trabajadora, juguetona, tranquila, sociable, o con gusto por la jardinería, la escritura o la artesanía) que guía sus elecciones y acelera un poco el trabajo que le gusta; ninguna personalidad hace a una mascota inútil para algo. La ficha muestra la personalidad, los mejores amigos y cuántos minutos le quedan a la actividad actual, y en el escritorio pequeñas burbujas dicen qué acaba de empezar una mascota, a quién saludó y cuánto ganó. Las partidas antiguas reciben las nuevas necesidades al cargarse; un hogar guardado con esta versión queda protegido frente a versiones anteriores de FrontEngine.
- A las mascotas también les gusta estar limpias: la limpieza baja despacio (más rápido al jugar), y una mascota sucia se asea donde está o se baña en una bañera, que es más rápido; cepillarla también ayuda, y si una mascota sucia vive en un hogar sin bañera, la lista bajo el hogar sugiere una.
- Tres oficios: escribir en el escritorio, jardinería en una *Jardinera* (las hierbas alegran las comidas, las flores se venden) y artesanía en un *Banco de trabajo* con madera de la tienda (juguetes para vender, taburetes que van directos al almacén). El trabajo avanza por fases visibles (sembrar, regar, cosechar…) y espera en lugar de empezar si faltan materiales. La *Mochila* muestra todo lo que tiene el hogar, lo reservado para trabajos, y vende mercancías. Comprar siempre cuesta más de lo que devuelve vender, y ninguna cadena de trabajos convierte algo de nuevo en sí mismo.
- El hogar también vive en el escritorio: una franja transparente a lo largo del borde inferior de la pantalla, apoyada en la barra de tareas. Solo las mascotas, los muebles y el pequeño botón ⌂ reciben el ratón; los demás píxeles dejan pasar los clics a las ventanas de detrás, y la franja nunca toma el foco. Haz clic en una mascota para ver su ficha, clic derecho para darle órdenes y arrástrala para moverla; clic derecho en un mueble para guardarlo. *Mostrar el hogar en el escritorio* la desactiva, la capa elige si va encima o debajo de las ventanas (encima por defecto), Ocultar todo pausa el hogar hasta que vuelva a mostrarse, y la calidad del Centro de control elige 60, 30 o 15 fotogramas por segundo sin cambiar el ritmo de vida del hogar. La flecha junto a ⌂ abre una barra con *Organizar*, *Residentes* y *Trabajo*, además de las monedas, la última mascota pulsada y los trabajos abiertos; el menú ⌂ la lleva al otro extremo de la franja, y se recuerda si está abierta y dónde está. El menú contextual de una mascota empieza por *Alimentar*, *Acariciar* y *Hablar* - un pequeño empujón a saciedad, ánimo o compañía, como mucho una vez cada medio minuto por tipo y nunca para una mascota que descansa en otro lugar -, luego *Pedir que* (las órdenes), *Armario…*, *Trabajo para esta mascota…* y *Seguir en la vista general*, que la mantiene a la vista con la vista ampliada. El menú contextual de un mueble indica para qué sirve y quién lo usa, y ofrece *Mover* (directamente en el escritorio) y *Guardar*. Bloquear el equipo pausa el hogar de la misma forma, y la línea de estado lo indica hasta desbloquearlo. Soltar un archivo sobre una mascota del hogar cuenta como alimentarla (con la misma espera de medio minuto); el archivo nunca se abre, se cambia ni se borra, y nunca se convierte en materiales ni monedas. El menú de la mascota también tiene *Cepillar* y *Jugar con un juguete* (no mientras trabaja, come o duerme), *Ven aquí* (camina hasta donde hiciste clic derecho y espera un poco), *Jugar al pilla-pilla* (con la mascota libre más cercana; nunca se arrastra a una ocupada, y ambas lo disfrutan) y *Hacer una foto* (esa mascota desde la vista general, guardada en el álbum). *Ocultar el hogar* en el menú ⌂ equivale a desmarcar *Mostrar el hogar en el escritorio*, así que el hogar sigue oculto hasta que lo vuelvas a marcar. Al organizar, un mueble de la franja también se puede arrastrar sin más a otro sitio, con la misma vista previa y el mismo deshacer que en la ventana principal. *Trabajo para esta mascota…* abre la pestaña Trabajo con el trabajo de esa mascota ya seleccionado en la lista.
- La franja puede hacerse más pequeña o más grande (75–200 %, muebles, mascotas y altura a la vez) con Ctrl + rueda del ratón sobre una mascota o un mueble, desde ⌂ → *Tamaño* o en la pestaña Ajustes; la elección se recuerda. Un hogar más ancho que su pantalla a ese tamaño se queda en la pantalla y se desliza para mantener a la vista la mascota que pulsaste por última vez (o las mascotas). Haz doble clic en una mascota de la franja para acariciarla. Al 100 % una mascota mide 128 px de alto, el tamaño inicial de una mascota de escritorio; los muebles conservan su tamaño, así que las mascotas se ven más grandes que las piezas que usan. En su tiempo libre las mascotas también pueden dejar la franja uno a tres minutos y recorrer todo el escritorio como una mascota de escritorio: caminan por abajo, trepan por los bordes de la pantalla y se sientan sobre las ventanas; clic, doble clic, clic derecho (primero *Vuelve a casa*) y arrastrar funcionan como en la franja, y vuelven caminando a casa para comer, dormir, trabajar o seguir una orden. *Las mascotas pueden dejar la franja y recorrer el escritorio en su tiempo libre*, en la pestaña Ajustes, lo desactiva; tampoco salen en los modos concentración, reunión y ahorro de energía ni con *Reducir movimiento*. Para que una salga ya, haz clic derecho sobre ella en la franja y elige *Salir*; si no puede (las salidas están desactivadas, ya está fuera o antes necesita comer o dormir), dice por qué.
- **Funciones**, el primer menú, reúne todas las herramientas por propósito (medios, escenas y fondo, widgets, concentración y cuidado visual, presentaciones, captura, mascotas, automatización, contenido y Workshop, control de superposiciones, ajustes y ayuda), además de *Buscar funciones* (Ctrl+K), *Fijadas* y *Recientes*. Las entradas abren las mismas páginas y ejecutan los mismos comandos que antes, así que los atajos, preajustes, reglas, el control remoto del móvil y MIDI siguen funcionando; los menús de preajustes, ajustes, idioma y ayuda aparecen dentro tal cual. Los grupos de la barra lateral se pliegan con un clic en su título y se quedan así. El menú de la bandeja añade *Abrir el hogar de mascotas*.

Si la lista de trabajos está vacía, revisa las rutinas de los residentes, los puestos de trabajo y los materiales de la mochila. Selecciona un trabajo sin terminar para activar su cancelación.

Cuando todas las recompensas del tutorial se hayan cobrado o los objetivos se hayan omitido, el botón para omitirlo desaparece; la lista sigue disponible para consultarla.

### En pantalla

Superposiciones de medios. Cada una elige su monitor (o abarca todos), recuerda dónde la
arrastraste y tiene su propia opacidad.

Al elegir un archivo se muestra al instante, igual que al soltarlo en la página. La página enseña una pequeña imagen del archivo, y sus controles cambian lo que ya está en pantalla mientras los mueves. Puedes mostrarlo en esta pantalla, en otra, con una copia en cada una o como una sola imagen a lo ancho de todas. El botón para cerrar, junto al de inicio, quita lo que puso esa página.

- **Vídeo** — con volumen, velocidad de reproducción y bucle.
- **Imagen** — una sola imagen, una carpeta como pase de diapositivas, o un **tablero de
  referencia**: varias imágenes en un mismo lienzo, cada una arrastrable, con todo el tablero
  con zoom y desplazamiento.
- **Web** — una URL o un archivo HTML local, opcionalmente interactivo. El **modo panel**
  rota por una lista de URLs, de modo que una pantalla de pared puede recorrer páginas con
  una tecla de acceso rápido o un temporizador.
- **GIF / WebP** — animaciones a una velocidad ajustable.
- **Texto** — fuente, color, contorno, alineación y una marquesina, mostrando ya sea una
  cadena fija o una **fuente en vivo**: reloj, fecha, cuenta atrás, cronómetro, carga del
  sistema o el tiempo meteorológico. Las fuentes en vivo admiten una plantilla `{field}`, y la
  página lista los campos que ofrece cada una.
- **Sonido** — música o sonidos de fondo que se repiten hasta que los detienes; pueden sonar varios a la vez.
- **Escena** — combina varios de los anteriores en una sola composición descrita por un
  documento JSON que puedes guardar y compartir.
- **Partículas** — un efecto de partículas OpenGL.

<details>
<summary>Capturas de pantalla (los GIFs pueden tardar un momento en cargar)</summary>

| GIF | WebP |
| --- | --- |
| ![GIF](../gifs/play_gif.gif) | ![WEBP](../gifs/webp.gif) |

| Video | Website |
| --- | --- |
| ![Video](../gifs/video.gif) | ![Website](../gifs/website.gif) |

</details>

### Escritorio

**Mascota de escritorio** — un personaje animado que vive en tu escritorio.

La página empieza con *Tu mascota*: haz clic en uno de los personajes integrados y aparece al instante en el escritorio una mascota vestida como él. Debajo se listan las mascotas del escritorio con *Vestuario*, *Traer de vuelta* y *Guardar* (doble clic trae una de vuelta); el resto de ajustes queda plegado hasta que abras su sección. Las mascotas vuelven solas: las que estaban en el escritorio al cerrar FrontEngine regresan, como ellas mismas, la próxima vez que se inicia, y una mascota que guardaste no vuelve. La opción *Hacer volver a las mascotas al iniciar FrontEngine* en *Comportamiento* lo desactiva. En el primer inicio, sin mascota ni hogar todavía, FrontEngine se abre en esta página. Para una mascota que aún no tiene personaje, *Vestuario* abre ya con el personaje integrado con el que aparece en el escritorio, así que vistes a esa misma mascota; nada se guarda hasta *Aplicar*.

- El cuidado guarda energía y modos de juego/trabajo/descanso por identidad y conserva UUID y estadísticas de la versión 1. El menú de la mascota añade saludos, caricias y cepillado. Las acciones temporizadas solo recompensan al completarse; las mascotas saciadas rechazan comida y las repeticiones requieren una pausa. El cuidado sigue el tiempo activo, sin acumular tiempo oculto o sin conexión. Puppet comparte sesión y reglas de alimentación; las respuestas nativas dependen del entorno y del modelo. 

- **Personajes** — cada mascota de escritorio es un personaje por capas: un personaje
  INKSIDE integrado o uno instalado en el armario, dibujado a partir de partes separadas
  para que la ropa, las partes elegidas y los colores siempre encajen. No se usan imágenes,
  GIF ni carpetas de paquetes de sprites; una mascota que antes se creó con uno de ellos
  vuelve como el personaje integrado que el hogar ya muestra para ella. *Elegir modelo
  Puppet…* crea en su lugar una mascota Puppet (`.puppet`).
- **Comportamiento** — caminar por el suelo con gravedad (lánzala y rebota), deambular
  libremente o perseguir el cursor. Las mascotas de suelo trepan por los bordes de la pantalla
  y se posan en el borde superior de otras ventanas.
- **Vida** — estado de ánimo, saciedad y un nivel de afecto que persisten entre ejecuciones.
  Crece al subir de nivel, habla en bocadillos, echa siestas mientras estás fuera y te avisa
  cuando la batería está baja.
- **Interacción** — arrástrala, haz clic derecho para clonar / alimentar / poner un
  recordatorio, y **suelta un archivo sobre ella** para alimentarla. Lo que come importa — un
  archivo comprimido es un festín, la música la anima más de lo que la llena, un documento es
  una comida modesta, un binario es demasiado difícil de masticar.
- **Pilla-pilla** — con dos o más mascotas en pantalla, marca *Jugar al pilla-pilla entre
  ellas* y una se convierte en "la que la lleva": camina hacia su vecino más cercano mientras
  las demás corren en dirección contraria, y atrapar a alguien le pasa el turno.
- **Reacciona al sonido** — la mascota pulsa con la salida de tus altavoces, o con tu
  **micrófono** para que se mueva mientras hablas. Ambos leen solo el *medidor* de salida — un
  número, no audio. Los picos se suavizan con una ventana RMS y una envolvente de ataque
  rápido/decaimiento lento, de modo que el pulso respira en lugar de parpadear. Con varios
  monitores, cada mascota sigue el punto final de audio que corresponde a su propia pantalla.
- **Temporizador de concentración** — un pomodoro en la misma página, anunciado por la
  mascota: te avisa cuando termina la concentración y cuando el descanso ha terminado.
- **Chat** — la mascota puede responderte a través de Claude cuando `ANTHROPIC_API_KEY` está
  configurado. Desactivado a menos que lo habilites; consulta [Qué sale de la máquina](#qué-sale-de-la-máquina).

**Fondo de pantalla** — reproduce una carpeta de imágenes y animaciones *debajo* de cada
ventana. Cada monitor apunta a su propia carpeta con su propio temporizador, barajada o leída
recursivamente, y puede pulsar con el nivel de los altavoces. Una segunda carpeta puede tomar
el relevo durante las horas de silencio.

**Widgets** — cuatro cosas que se sitúan en el escritorio:

- **Espectro de audio** — barras o un anillo, bandas espaciadas logarítmicamente, suavizadas
  con un seguidor de ataque rápido/decaimiento lento y marcadores de pico que descienden
  lentamente.
- **Reproduciendo ahora** — la pista actual desde los controles multimedia de Windows cuando
  los enlaces opcionales de `winsdk` están instalados; de lo contrario, el nombre de la
  aplicación que realmente está produciendo sonido.
- **Monitor del sistema** — CPU, memoria, disco, batería y rendimiento de red como pequeños
  minigráficos; marca las líneas que quieras. Un promedio oculta un atasco; una línea no. Una
  línea oculta sigue registrando, así que volver a activarla muestra lo que ocurrió mientras
  tanto.
- **Notas adhesivas** — tarjetas editables por encima de cada ventana, que conservan su texto,
  color y posición entre sesiones.
  El texto de las notas adhesivas permanece visible y editable al cambiar el motor de renderizado global.

### Trabajo

**Concentración** — dos superposiciones para cuando la pantalla compite con tu trabajo.
*Atenuar las ventanas de fondo* oscurece todo excepto la ventana en la que estás trabajando,
con una intensidad ajustable. *Cubrir una distracción* enmascara una franja de la pantalla: la
barra de tareas, una esquina de notificaciones, un borde, o todo. Ambas dejan pasar los clics,
de modo que lo que cubren sigue funcionando — simplemente deja de atraer tu mirada.

**Cuidado de la pantalla** — para sesiones largas frente a la pantalla:

- **Filtro de color** — siete tonos que van de cálido pasando por ámbar y rosa hasta gris, con
  una intensidad ajustable.
- **Regla de lectura** — atenúa la página y deja una banda brillante que sigue al cursor.
- **Recordatorio de descanso** — la regla 20-20-20, con una superposición de descanso cuando
  se cumple el intervalo.
- **Simulación de visión del color** — protanopía, deuteranopía, tritanopía y acromatopsia con
  una gravedad ajustable, usando el modelo de Machado et al. (2009). A diferencia de las demás
  superposiciones, esta es opaca, porque mostrar lo que otra persona ve significa repintar la
  pantalla en lugar de teñirla.

**Presentaciones** — para demostraciones, clases y grabaciones:

- **Anotación** — dibuja sobre la pantalla con un lápiz, un rotulador o un borrador, con
  deshacer y borrar.
- **Efectos del cursor** — un anillo alrededor del puntero, una onda al hacer clic y un foco
  que atenúa todo lo demás.
- **Visualización de pulsaciones** — muestra lo que acabas de pulsar y qué botón del ratón
  hiciste clic, para que los espectadores puedan seguirte; se desvanece tras un par de
  segundos. Elige dónde se sitúa el panel y qué tamaño tiene el texto, y desactiva los clics
  del ratón por separado.
- **Lupa** — una vista ampliada del área alrededor del cursor.
- **Pizarra** — un lienzo infinito: arrastra para desplazar, desplaza para hacer zoom, guarda
  lo que dibujaste. Los trazos viven en coordenadas del lienzo, de modo que desplazar y hacer
  zoom los deja donde corresponden.
- **Congelar** — fija el fotograma actual de un monitor para que puedas seguir trabajando
  detrás de una imagen fija. `Ctrl+Shift+F7` la libera, lo cual importa porque la imagen
  congelada cubre el botón que lo haría.

**Herramientas** — medición, captura y manejo de ventanas:

- **Selector de color / regla de píxeles / transportador** — haz clic para muestrear o medir;
  el resultado va directamente al portapapeles como `#rrggbb`, `rgb(...)`, `hsl(...)` o una
  propiedad personalizada de CSS.
- **Captura de región** — arrastra para delimitar un área; va al portapapeles, puede guardarse
  en un archivo o **fijarse** encima como una copia flotante con zoom.
- **Grabar área** — Grabación: selecciona un área y el GIF o AVI de destino antes de iniciar la captura. Cancelar no empieza a grabar. Un hilo en segundo plano escribe los fotogramas de forma incremental; la cola admite tres fotogramas y 64 MiB como máximo. Un fotograma demasiado grande se rechaza. Con la cola llena se omiten capturas conservando el tiempo transcurrido en la reproducción. Se mantienen frecuencia, límites de duración y fotogramas e inserto de cámara. Detener finaliza de forma asíncrona; el archivo sustituye el destino atómicamente solo tras el éxito. Cancelaciones y errores eliminan el temporal y preservan el destino existente.
- **Cámara** — tu webcam en un círculo, un cuadro redondeado o un rectángulo, mostrada
  localmente y nunca grabada. Cualquier entrada de vídeo funciona, incluidas las capturadoras,
  y la lista de dispositivos se actualiza sin reiniciar, ya que las capturadoras suelen
  conectarse mientras la aplicación ya está en marcha.
- **Cámara virtual** — envía una región, con superposiciones y todo, como una webcam que Zoom,
  Teams o Discord pueden seleccionar como su fuente de vídeo. Necesita el paquete opcional
  `pyvirtualcam` y un controlador de cámara virtual (OBS instala uno); sin alguno de los dos,
  el botón lo indica en lugar de fallar en silencio.
- **Leer texto** — Texto en pantalla: Herramientas → Leer texto usa primero OCR local: Windows.Media.Ocr en Windows, Vision en macOS o Tesseract instalado con sus datos de idiomas. La extracción local no necesita consentimiento para la nube ni ANTHROPIC_API_KEY; un resultado vacío correcto no sube una captura. Traducciones y preguntas solo pueden enviar texto reconocido a Anthropic con consentimiento separado para texto y tu clave. La captura como alternativa tras un fallo local requiere consentimiento propio para imágenes y la clave. El resultado muestra el motor y errores; allí puedes retirar el consentimiento.
- **Fijar una ventana** — mantén la ventana de otro programa por encima, o atenúala, mientras
  trabajas contra ella. Solo se tocan el apilamiento y la opacidad, nunca el contenido de la
  ventana.
- **Réplica de ventana** — una pequeña copia en vivo siempre visible de otra ventana, para que
  puedas ver un renderizado o un chat mientras está enterrado.
- **Distribuciones de ventanas** — guarda dónde se sitúa cada ventana y vuelve a colocarlas más
  tarde. Las ventanas se emparejan por el título; una que no esté en pantalla se omite en lugar
  de adivinarse.

---

## Controlarlo todo a la vez

La página del **Centro de control** alcanza cada superposición de cada página, sea cual sea la
pestaña que la abrió: ocultar, mostrar, cerrar, silenciar, bloquear, restablecer posiciones,
ajustar la opacidad por pasos y aplicar un **nivel de calidad** (alto / equilibrado / ahorro)
que limita la frecuencia de refresco de cada superposición y reduce su resolución de
renderizado. También incorpora un fondo de croma para OBS, un interruptor de *Ocultar de la
captura*, el panel de registro y **Fijar a este escritorio** — las superposiciones se apartan
cuando cambias de escritorio virtual y regresan cuando vuelves. Desfijar recupera lo que había
guardado.

Su primera sección, **En pantalla ahora**, enumera todo lo que está activo — con el archivo, la dirección o el texto que muestra, y el monitor si hay más de uno — con su propio control de opacidad y botones para silenciarlo, ocultarlo o mostrarlo, abrir la página de la que salió o cerrarlo. Una función con un solo interruptor, como el filtro de pantalla, ocupa una fila, y cerrarla ahí también la apaga en su página.

Teclas de acceso rápido globales predeterminadas, todas reasignables desde **Ajustes → Teclas
de acceso rápido**:

| Atajo | Acción |
| --- | --- |
| `Ctrl+Shift+F12` | Cerrar todas las superposiciones |
| `Ctrl+Shift+F11` / `F10` | Ocultar / mostrar todas las superposiciones |
| `Ctrl+Shift+F9` | Silenciar todo |
| `Ctrl+Shift+↑` / `↓` | Subir / bajar la opacidad |
| `Ctrl+Shift+L` | Bloquear o desbloquear (paso de clics vs. arrastrable) |
| `Ctrl+Shift+→` | Página siguiente del panel |
| `Ctrl+Shift+F8` | Mostrar la hoja de atajos en pantalla |
| `Ctrl+Shift+F7` | Congelar / descongelar la pantalla |
| `Ctrl+Shift+F6` / `F5` / `F4` | Reproducir/pausar medios, pista siguiente y anterior |
| `Ctrl+Shift+F3` | Mover la ventana en primer plano al siguiente monitor |
| `F12` | Salir de inmediato (Windows / macOS*) |

El transporte de medios envía las teclas multimedia del sistema, de modo que llega a cualquier
reproductor que las escuche. Mover una ventana mantiene sus proporciones en lugar de ajustarla
de golpe, que es lo que hace el propio `Win+Shift+Arrow` de Windows.

Las mismas acciones — y nada más allá de ellas — son las que controlan los mandos remotos:

- **Tu teléfono** (Ajustes → Control remoto) — FrontEngine sirve una pequeña página en tu red
  local; abre el enlace en un teléfono y los botones controlan esas acciones.
- **Un controlador MIDI** — Pulsa Learn, mueve una perilla o pad y asígnalo. Windows usa winmm integrado; macOS usa CoreMIDI con el extra macos. La perilla se activa una vez al llegar arriba y soltar un pad no cuenta como otra pulsación.

---

## Ajustes preestablecidos y automatización

Los **ajustes preestablecidos** capturan la configuración de cada página a la vez. Guárdalos,
cárgalos, elimínalos, expórtalos e impórtalos desde el menú **Ajustes preestablecidos**, aplica
uno al iniciar, o restaura la sesión anterior automáticamente. Un ajuste preestablecido puede
exportarse como un **paquete** — un zip que lleva los medios a los que hace referencia — para
que se abra en una máquina que no tiene esos archivos.

Cosas que luego deciden por sí solas, todas desde el menú **Ajustes**. La pausa inteligente es la
única que empieza activada; todo lo demás está desactivado hasta que lo enciendes.

| | |
| --- | --- |
| **Reglas** | *"Cuando se cumplan estas condiciones, haz esto."* Combina un día de la semana, una ventana de tiempo y qué aplicación tiene el foco, y luego aplica un ajuste preestablecido, oculta/muestra/cierra las superposiciones, o define la calidad. Una condición en blanco significa "cualquiera", y una regla se ejecuta **una vez** cuando sus condiciones empiezan a cumplirse, en lugar de repetidamente mientras lo hacen. Este es el único lugar donde las condiciones se combinan; las filas de abajo conocen cada una un solo tipo. |
| **Pausa inteligente** | Retira las superposiciones mientras se ejecuta una aplicación en pantalla completa, mientras la máquina está con batería, o mientras una aplicación concreta tiene el foco. *(Activada por defecto, para la regla de pantalla completa.)* |
| **Perfiles de aplicación** | Aplica un ajuste preestablecido cuando cambias a una aplicación determinada. |
| **Programación de ajustes preestablecidos** | Aplica un ajuste preestablecido en los días de la semana elegidos a una hora fijada. |
| **Tema** | Seguir el sistema, o siempre claro u oscuro (*Configuración → Tema*). La ventana es de vidrio en capas: paneles translúcidos sobre una copia desenfocada del fondo de escritorio, con un único acento cálido para la acción principal; las páginas de mascotas (Hogar de mascotas, Mascota y sus diálogos de armario, personalización y foto) usan un tono cálido y la tipografía redondeada jf open huninn (el chino simplificado mantiene la fuente del sistema). Los ajustes de versiones anteriores conservan el aspecto claro u oscuro que tenían. |
| **Programación de temas** | Alterna entre un tema de día y uno de noche según el reloj. |
| **Modo señalización** | Rota una lista de ajustes preestablecidos con un temporizador y la ventana principal retirada, para una máquina que se deja funcionando como pantalla. |
| **Salvapantallas** | Tras un umbral de inactividad, muestra el vídeo / imagen / GIF / partículas / página web que elegiste, y lo retira cuando vuelves. |
| **Recordatorios** | Cada N minutos, o una vez al día a una hora fijada, mostrados como una notificación emergente que se cierra sola. |
| **Mantener activo** | Impide que la pantalla se suspenda mientras hay superposiciones activas. |
| **Iniciar con el sistema** | Se ejecuta al iniciar sesión. |
| **Tiempo de pantalla** | Qué aplicaciones tuvieron el foco y durante cuánto tiempo, con un desglose diario y un resumen de siete días. Se pausa mientras estás lejos del teclado, conserva 60 días como máximo, y borrarlo elimina el propio archivo. |
| **Historial del portapapeles** | Busca lo que copiaste y fija las frases que reutilizas. Los portapapeles habitualmente contienen contraseñas, así que esto se mantiene **solo en memoria** a menos que marques por separado "mantener entre sesiones". |

---

## Idiomas

Siete: English, 繁體中文, 简体中文, Deutsch, Русский, Français, Italiano.

Elige uno en **Ajustes → Idioma** y la interfaz cambia **de inmediato** — sin reiniciar. Lo que
tuvieras abierto permanece abierto: las superposiciones siguen funcionando, y los ajustes de
cada página se dejan exactamente como estaban. En una instalación de Steam, el primer inicio
sigue el idioma del propio cliente de Steam.

---

## Notas de privacidad y de plataforma

### Qué sale de la máquina

Todo en FrontEngine es local a menos que esté en esta lista. Hay cuatro excepciones, todas
opcionales:

| Función | A dónde va | Salvaguarda |
| --- | --- | --- |
| **Leer texto** (Herramientas) | Anthropic API | Texto en pantalla: Herramientas → Leer texto usa primero OCR local: Windows.Media.Ocr en Windows, Vision en macOS o Tesseract instalado con sus datos de idiomas. La extracción local no necesita consentimiento para la nube ni ANTHROPIC_API_KEY; un resultado vacío correcto no sube una captura. Traducciones y preguntas solo pueden enviar texto reconocido a Anthropic con consentimiento separado para texto y tu clave. La captura como alternativa tras un fallo local requiere consentimiento propio para imágenes y la clave. El resultado muestra el motor y errores; allí puedes retirar el consentimiento. |
| **Chat de la mascota** | Tu mensaje va a la API de Anthropic | La misma clave, la misma regla; desactivado por defecto. |
| **Tiempo meteorológico** (fuente de texto) | Las coordenadas van a Open-Meteo | Sin clave, sin cuenta, sin datos identificativos; solo lo que escribiste como ubicación. |
| **Remoto por teléfono** | HTTPS | Control por teléfono: Configuración → Control remoto usa solo HTTPS, un token nuevo en cada inicio y una lista fija de acciones. El teléfono no confía automáticamente en el certificado autofirmado. Exporta el certificado público y compara la huella SHA-256 mostrada antes de importarlo o confiar en él desde los ajustes del teléfono/navegador. La clave privada permanece en la carpeta de datos del usuario. Cambios de IP, caducidad o regeneración pueden exigir confiar en un nuevo certificado. Un fallo de inicio TLS no vuelve a HTTP. |

Las funciones de audio leen solo un **medidor** de salida — un único número — excepto el
espectro, que necesita muestras reales para calcular frecuencias y por eso captura el flujo de
salida del sistema. Esas muestras se analizan en memoria, nunca se escriben en disco ni se
envían a ninguna parte, y la captura se detiene en el momento en que detienes el espectro.

Plugins: activar la carga no autoriza un plugin. plugin.json o un sidecar para un solo archivo declara versión, identidad, entrada y capacidades; se comprueba la aprobación antes del import Python y se vincula al resumen del contenido. Cambios de código o declaración exigen aprobar de nuevo; plugins antiguos requieren confianza plena explícita. Configuración permite revocar aprobaciones; reinicia para descargar código activo. Los plugins Python conservan todos los privilegios de la aplicación: declaración y consentimiento no son un sandbox del sistema operativo.

### Privacidad al compartir pantalla

Tus superposiciones son para ti, no para las personas con las que compartes. Desde **Ajustes →
Privacidad al compartir pantalla**, FrontEngine puede sacarlas de la captura mientras una
aplicación de reuniones está abierta:

- **Permanecen en tu propia pantalla.** Solo la copia capturada queda en blanco — esto usa el
  `WDA_EXCLUDEFROMCAPTURE` de Windows, una marca a nivel de sistema operativo que las
  aplicaciones de conferencias y los grabadores respetan.
- **Las máscaras son la excepción.** Una máscara de distracción existe para cubrir algo, así
  que deliberadamente permanece visible en la captura.
- **El desencadenante es tu lista.** Windows no tiene una API fiable de "¿me están
  capturando?", así que vigila los títulos de ventana que nombras — lo cual también atrapa una
  reunión celebrada en una pestaña del navegador, donde el ejecutable es simplemente el
  navegador.

También hay un botón manual de *Ocultar de la captura* en el centro de control.

> Esto es privacidad, no seguridad: derrota la vía de captura ordinaria, y nunca oculta nada de
> la persona sentada al escritorio.

### Compatibilidad de plataformas

Todo lo que no figura aquí funciona en las tres plataformas.

| Función | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Superposiciones e interfaz comunes | ✅ | ✅ | Qt / X11 |
| Audio del sistema, espectro y micrófono | ✅ | backend* | Pulse† |
| Metadatos de reproducción actual | ✅ | — | — |
| Geometría, disposición y traslado de ventanas | ✅ | backend* | X11† |
| Copia de ventana en directo | ✅ | backend* | — |
| Ventanas ajenas: primer plano / opacidad | ✅ | — | X11† |
| Excluir superposiciones de capturas | ✅ | — | — |
| Control MIDI | ✅ | backend* | — |
| Teclas multimedia | ✅ | backend* | — |
| Escritorio virtual / selección de Space | ✅ | — | — |
| Salida de emergencia F12 | ✅ | backend* | — |
| Mascota sobre otras ventanas | ✅ | backend* | wmctrl |

* Las entradas macOS «backend» requieren el extra macos, macOS 13+ y los permisos correspondientes. Describen rutas de frameworks públicos implementadas, no validación nativa desde este equipo Windows; consulta las notas siguientes.

Donde una función no puede funcionar, el botón lo indica en lugar de fallar en silencio.

---

## Ejecución, privacidad e interoperabilidad

Grabación: selecciona un área y el GIF o AVI de destino antes de iniciar la captura. Cancelar no empieza a grabar. Un hilo en segundo plano escribe los fotogramas de forma incremental; la cola admite tres fotogramas y 64 MiB como máximo. Un fotograma demasiado grande se rechaza. Con la cola llena se omiten capturas conservando el tiempo transcurrido en la reproducción. Se mantienen frecuencia, límites de duración y fotogramas e inserto de cámara. Detener finaliza de forma asíncrona; el archivo sustituye el destino atómicamente solo tras el éxito. Cancelaciones y errores eliminan el temporal y preservan el destino existente.

Control por teléfono: Configuración → Control remoto usa solo HTTPS, un token nuevo en cada inicio y una lista fija de acciones. El teléfono no confía automáticamente en el certificado autofirmado. Exporta el certificado público y compara la huella SHA-256 mostrada antes de importarlo o confiar en él desde los ajustes del teléfono/navegador. La clave privada permanece en la carpeta de datos del usuario. Cambios de IP, caducidad o regeneración pueden exigir confiar en un nuevo certificado. Un fallo de inicio TLS no vuelve a HTTP.

Texto en pantalla: Herramientas → Leer texto usa primero OCR local: Windows.Media.Ocr en Windows, Vision en macOS o Tesseract instalado con sus datos de idiomas. La extracción local no necesita consentimiento para la nube ni ANTHROPIC_API_KEY; un resultado vacío correcto no sube una captura. Traducciones y preguntas solo pueden enviar texto reconocido a Anthropic con consentimiento separado para texto y tu clave. La captura como alternativa tras un fallo local requiere consentimiento propio para imágenes y la clave. El resultado muestra el motor y errores; allí puedes retirar el consentimiento.

Mascotas puppet: instala un runtime Rigora disponible, luego elige o arrastra un archivo original Rigora .puppet v1 a la página Mascota. Los puppets usan lienzo, movimientos y expresiones de Rigora, admiten clonado/cierre y participan en controles de superposición y ajustes preestablecidos. Un .petscript.json opcional usa el motor de scripts existente de Rigora. Versiones desconocidas, rutas peligrosas y recursos inválidos se rechazan antes de cargar el runtime.

Las mascotas Puppet también pasean solas: tras unos segundos de descanso caminan un poco a la izquierda o a la derecha a su altura actual con el movimiento de caminar, se quedan dentro del área de trabajo de la pantalla y vuelven a descansar. Arrastrar, acariciar, Ven aquí y los juguetes, la calma mientras escribes y los modos que no permiten actuar solas tienen prioridad.

La opción predeterminada del menú Comportamiento, Recorrer todas las acciones (al azar), hace que una mascota libre elija al azar qué hacer a continuación entre todas sus acciones; Caminar por el suelo se limita a caminar y esperar. Una mascota por capas elige entre caminar, esperar, sentarse, jugar, asearse, trepar por la pared más cercana, saludar, dormir, celebrar y lucir su atuendo; una mascota Puppet elige entre un paseo y sentarse, jugar, asearse, saludar o celebrar en el sitio. Una mascota invocada empieza a caminar enseguida. Las poses se mantienen en el sitio, y una mascota sin animación para una pose muestra su animación de espera.

Escenas: la página Escena acepta el antiguo mapa JSON de entradas, documentos versionados frontengine.scene y paquetes portables .fescene. PUPPET contiene posición, tamaño, opacidad, parámetros numéricos finitos y movimiento, expresión o script opcionales. Las rutas JSON se resuelven respecto al archivo de escena. .fescene incluye medios referenciados, el .puppet original y .petscript.json opcional para trasladarse entre equipos. La importación comprueba rutas, enlaces simbólicos, versiones y límites de extracción. Una escena FrontEngine sigue siendo un paquete de escena; .puppet sigue siendo un personaje Rigora.

macOS: el extra macos usa macOS 13+ y frameworks públicos PyObjC. Los motores proporcionan ScreenCaptureKit para pantalla/ventanas y audio del sistema, micrófono, geometría Quartz, disposición/movimiento mediante Accesibilidad, CoreMIDI, teclas multimedia y salida F12. Grabación de pantalla, Accesibilidad y Micrófono se comprueban por separado; usa Ajustes del Sistema → Privacidad y seguridad y reinicia cuando se indique. Opacidad/primer plano forzado de ventanas ajenas, selección de Spaces y exclusión de capturas ajenas siguen sin estar disponibles. Permisos nativos, hardware y rendimiento macOS no se han verificado desde este equipo Windows. Configuración → Permisos y capacidades de macOS muestra cada función como disponible, no disponible o no compatible, con el motivo de permisos o instalación.

Plugins: activar la carga no autoriza un plugin. plugin.json o un sidecar para un solo archivo declara versión, identidad, entrada y capacidades; se comprueba la aprobación antes del import Python y se vincula al resumen del contenido. Cambios de código o declaración exigen aprobar de nuevo; plugins antiguos requieren confianza plena explícita. Configuración permite revocar aprobaciones; reinicia para descargar código activo. Los plugins Python conservan todos los privilegios de la aplicación: declaración y consentimiento no son un sandbox del sistema operativo.

Renderizado: Configuración → Renderizado de superposiciones ofrece Auto, GPU o Software y muestra el motor real. El compositor GPU usa texturas OpenGL, shaders y framebuffers para orden, transformaciones, opacidad y recorte; un fallo de inicialización vuelve al software mostrando el motivo. QPainter puede seguir rasterizando en CPU antes de subir texturas; widgets web/vídeo/nativos pueden usar ventanas separadas. Captura y grabación pueden leer fotogramas GPU a CPU. Esto no promete captura sin copias ni mejoras de velocidad medidas. Al redibujar una superposición, la actualización del compositor se programa para después del dibujo de la ventana principal, también al cambiar de motor de renderizado o monitor. Auto dibuja las superposiciones transparentes con el dibujo normal de Qt: su contenido se rasteriza en la CPU de todos modos, y con algunos controladores gráficos el área transparente de una ventana compuesta por la GPU se volvía negra y oscurecía toda la pantalla. Solo GPU, o un fondo de croma opaco, usa ahí el compositor GPU; el cuidado visual, el oscurecimiento del modo concentración, las capas de presentación (teclas, efectos del cursor, dibujo) y la pizarra siempre dibujan con Qt. Las partículas y las escenas 3D de escritorio comprueban que su superficie OpenGL conserve la transparencia: si no, las partículas se detienen y la página Partículas indica el motivo, y una escena 3D no se inicia e informa el motivo.

Instala las funciones opcionales con los comandos siguientes. Las proyecciones WinRT del OCR se incluyen en la instalación normal de FrontEngine en Windows; instala los idiomas de reconocimiento de Windows. Tesseract requiere su ejecutable y datos de idiomas por separado. macos añade frameworks PyObjC para macOS 13+. Los formatos y ejemplos están en docs/formats/.

Rigora es privado y no está publicado. Instala el entorno gráfico desde un checkout vecino autorizado con el comando siguiente o desde un wheel local de confianza con sus dependencias gráficas. FrontEngine no ofrece un extra Puppet del registro hasta la publicación de Rigora. Los archivos `.puppet`, `.petscript.json`, las mascotas guardadas y las escenas siguen siendo compatibles.

```bash
pip install "../Rigora[gui]"
pip install "frontengine[macos]"
```

[.puppet / .petscript.json / .fescene](../docs/formats/interoperability.md)

---

## Ampliación

- **Steam Workshop** — los elementos a los que te suscribes se recogen de la propia carpeta
  `steamapps/workshop/content` de Steam: los ajustes preestablecidos se importan desde
  **Ajustes preestablecidos → Importar contenido del Workshop**. Publicar en el Workshop necesita el SDK de Steamworks y no está integrado.
- **Plugins** — una carpeta `plugins/` puede añadir sus propias pestañas, ya sea mediante una
  asignación `FRONTENGINE_TABS = {"name": WidgetClass}` o un gancho `register(registry)`. Lee
  antes la nota de confianza anterior.

---

## Desarrollo

```bash
pip install -r dev_requirements.txt
pip install -e .

python -m pytest tests/ -q          # the whole suite, headless (Qt offscreen)
```

La comprobación estática usa pyflakes (en `dev_requirements.txt`), y un árbol limpio no imprime
absolutamente nada:

```bash
python -m pyflakes frontengine/ exe/ tests/
```

El conjunto de pruebas se ejecuta enteramente fuera de pantalla y no necesita pantalla, tarjeta
de sonido ni cámara; cualquier cosa que toque el mundo exterior toma una fuente inyectable para
poder probarse con una falsa.

- **Arquitectura** — [`architecture_explore.md`](../architecture_explore.md) mapea cada módulo,
  la estratificación, el contrato de superposición y los puntos de extensión. Léelo antes de
  añadir una página o una superposición: varias cosas (el registro del centro de control, siete
  diccionarios de idioma, siete árboles de documentación) tienen que actualizarse juntas, y las
  pruebas lo exigen.
- **Contribuir** — consulta [`CONTRIBUTING.md`](../CONTRIBUTING.md). Una función por pull
  request, todas las comprobaciones de CI en verde.
- **Compilar el ejecutable de Windows** — `python exe/build_exe.py` (Nuitka; añade `--onefile`
  para un solo archivo).
  Por defecto compila en todos los núcleos de la CPU; `--jobs N` limita los trabajos en paralelo (menos memoria) y `--jobs -N` deja N núcleos libres. Cada release de GitHub incluye además esta compilación ya hecha, como `FrontEngine-<versión>-windows-x64.zip` (la carpeta standalone, sin `steam_api64.dll`).
- **Documentación** — fuentes de Sphinx en `docs/`, publicadas en
  [Read the Docs](https://frontengine.readthedocs.io/en/latest/) en los siete idiomas.

---

## Integración continua y publicaciones

El trabajo fluye `feature → dev → main`, y solo el último paso publica:

```
feat/xyz  ──PR──►  dev  ──PR──►  main
                    │              │
              CI, no release   CI + release
```

| Flujo de trabajo | Desencadenante | Propósito |
| --- | --- | --- |
| `CI` (`ci.yml`) | Push / PR a `main` o `dev`, activación manual, o llamado por `Nightly` | Compila, ejecuta las pruebas unitarias, y luego construye un wheel a partir de *ese checkout*, lo instala e inicia la aplicación — en Python 3.11 / 3.12, Windows |
| `Nightly` (`nightly.yml`) | Cron diario, activación manual | Llama a `CI`. La programación vive aquí a propósito: GitHub desactiva los flujos de trabajo que contienen un cron tras ~60 días de inactividad, y eso, de lo contrario, se llevaría por delante las comprobaciones de PR |
| `Release` (`release.yml`) | Un pull request **desde `dev`** se fusiona en `main`, o activación manual | Incrementa la versión, la vuelve a confirmar con `[skip ci]`, intercambia `stable.toml` → `pyproject.toml`, construye sdist + wheel, sube a PyPI como `frontengine`, crea una release de GitHub etiquetada como `v<version>`, y hace fast-forward de `dev` |

La publicación ocurre **solo cuando `dev` se fusiona en `main`**. Las funciones aterrizan en
`dev` sin acuñar una versión, y una publicación es un pull request `dev → main` deliberado. Un
PR de función dirigido a `main` por error igualmente se fusiona pero no publica — la dirección
del fallo es una publicación faltante, no una no deseada.

El segmento de parche se incrementa automáticamente; para una publicación menor o mayor, ejecuta
*Actions → Release → Run workflow* y elige el segmento. Esa vía también vuelve a ejecutar una
publicación fallida sin necesitar una nueva fusión.

Las versiones viven en dos archivos: `pyproject.toml` es el paquete de desarrollo
(`frontengine_dev`) y `stable.toml` es el publicado (`frontengine`).

Se requiere un secreto de repositorio: `PYPI_API_TOKEN`, un token de PyPI con alcance al
proyecto `frontengine`. El flujo de trabajo usa `__token__` como nombre de usuario de twine, así
que solo hace falta almacenar el propio token.

---

## Seguridad

Informe las vulnerabilidades en privado. La política, las versiones compatibles y las notas para operadores están en [SECURITY.md](../SECURITY.md).

## Licencia

Consulta [`LICENSE`](../LICENSE). Las expectativas de la comunidad están en
[`Contributor_Covenant_Code_of_Conduct.md`](../Contributor_Covenant_Code_of_Conduct.md).

Los manifiestos de Workshop tienen versión y se validan antes de usarlos. Los JSON de metadatos desconocidos no se consideran ajustes predefinidos. Los paquetes rechazan rutas de archivo inseguras, límites de recursos excedidos y nombres de medios duplicados.

Los paquetes de preajustes llevan solo los medios que una página eligió de verdad: los archivos de vídeo, imagen, GIF y sonido, la imagen de partículas, la imagen, el script y el sonido de la mascota, y una página web que abre un archivo local. Los textos, las etiquetas y cualquier otro campo se conservan tal como se escribieron, aunque nombren un archivo. Un paquete no supera los 4.096 archivos ni los 256 MiB para poder importarse de nuevo; una exportación mayor se rechaza y el archivo que ya hubiera en el destino queda intacto. Cargar un preajuste con el campo de medio vacío quita el archivo de esa página. El salvapantallas también arranca desde una página de imagen que solo tiene una carpeta de presentación con imágenes. La detección de reuniones nunca desactiva un «Ocultar de la captura» que activaste tú, y su aviso indica cuándo algunas o todas las superposiciones no pudieron ocultarse. Desactivar el registro del portapapeles o el tiempo de pantalla deja de recopilar al instante; si la elección no se puede guardar, un aviso indica que el próximo inicio aún puede usar el ajuste anterior.

Preajustes → Gestionar Workshop abre el gestor de Steam; Escena y Mascota también tienen accesos. Windows x64 requiere Steam conectado para App 2793470 y steam_api64.dll. Publique escenas .fescene/JSON o ZIP de preajustes con vista previa PNG/JPEG menor de 1 MB. Los paquetes de mascotas sprite ya no se publican ni se cargan; los suscritos aparecen como no compatibles. Los elementos nuevos son privados; las actualizaciones verifican al propietario. Las cargas muestran progreso y acuerdo, guardan ID para reintentos y continúan al ocultar la ventana. Compruebe en Steam los resultados interrumpidos. Las suscripciones se validan y copian a carpetas de versiones separadas; los conflictos permiten elegir la versión descargada o local. Cargar rellena la página correspondiente; inicie allí la reproducción. Los preajustes necesitan un nombre nuevo. Se mantiene la importación sin conexión. Para Steam añada --steam-runtime RUTA_DLL a exe/build_exe.py; la DLL acompaña al ejecutable, también con --onefile. Se excluyen el SDK y steam_appid.txt de desarrollo. Los paquetes de muebles y los temas del hogar de mascotas se publican desde su carpeta de paquete (solo se copian `pack.json`, la miniatura y las imágenes de muebles) y un plano desde su archivo, reescrito a partir de sus partes comprobadas para que no viajen mascotas, nombres, monedas, chats ni ajustes; los paquetes de contenido que usa un plano figuran en su manifiesto.

Windows incluye winrt-Windows.Media.Control para mostrar canción y artista mediante SMTC en el widget de reproducción; winsdk antiguo sigue como alternativa. Sin sesión multimedia el resultado está vacío; se conserva la alternativa del nombre de la aplicación de audio.

La compilación del ejecutable comprueba dependencias y versiones antes de compilar; instale primero requirements.txt en ese entorno.

Escena → Editor visual ofrece lista y vista previa de capas de imagen/GIF/texto, arrastre grupal, tamaño desde la esquina, posición/tamaño/escala/rotación/orden/opacidad, alineación, bloqueo, visibilidad, duplicado y 100 pasos de deshacer/rehacer (Ctrl+Z/Ctrl+Y). Exporte .fescene directamente; Script permite editar y aplicar JSON. La reproducción restaura tamaño, escala, rotación y visibilidad explícitos. El JSON externo inicia un historial nuevo y conserva los campos existentes.

Abre Comandos con el cuadro de búsqueda de la barra lateral o pulsa Ctrl+K / Ctrl+Mayús+P en FrontEngine. Busca en el idioma actual, etiquetas inglesas o nombres estables; las flechas seleccionan y Intro ejecuta. Incluye navegación, captura, notas, filtro, Workshop y acciones globales. Preajuste/calidad aceptan un valor. Favoritos y últimos 20 comandos persisten; argumentos y búsquedas no se guardan.

Los nombres de los complementos no sustituyen las entradas de las páginas integradas.

Las páginas de los complementos cargados también aparecen en la búsqueda de comandos. Abrir un resultado vuelve a la página existente y conserva lo que has introducido.

Un nombre exacto en el idioma actual aparece antes que los favoritos y los comandos recientes. Cambiar la búsqueda selecciona la mejor coincidencia; actualizar favoritos o el idioma sin cambiar la consulta conserva el comando seleccionado y su argumento.

Los ajustes se agrupan en tarjetas: las acciones frecuentes quedan visibles y las secundarias pasan a More actions. Show details despliega herramientas avanzadas y mensajes. El editor de escenas coloca el lienzo junto a las pestañas Properties, Preview y Animation. En ventanas estrechas los campos y controles saltan de línea; la acción inferior sigue visible. La búsqueda muestra favoritos y atajos. Si un comando falla, conserva la entrada para reintentar; al elegir otro borra el argumento anterior.

Texto → TXT / JSON / CSV local muestra UTF-8 con campo e intervalo de 1–3600 segundos. JSON: /clave/índice (p. ej. /build/tasks); CSV: cabeceras únicas, columna por líneas. Campo vacío: archivo completo. Lectura en segundo plano, una tarea por fuente, límite 1 MiB y 65.536 caracteres. Errores de archivo/campo, formato, acceso y tamaño son explícitos; las correcciones recuperan el resultado. Los preajustes guardan archivo/campo/intervalo. Las escenas portables copian el archivo: compartir el paquete comparte esa instantánea.

Herramientas → Paleta de colores recoge clics consecutivos al activar la colección. Nombra/agrupa, edita hex exactos, busca, copia y elimina; reutiliza muestras recientes. Hasta 512 colores y 50 muestras distintas se guardan localmente. Nombres únicos por grupo, sin distinguir mayúsculas; duplicados rechazados. CSS/JSON conservan RGB; colisiones CSS llevan números. Exportación atómica. Comandos también abre la paleta.

La exportación de paletas rechaza los nombres reservados de ajustes, hogar, copias de seguridad, archivos temporales y de bloqueo, así como los archivos de destino enlazados.

Preajustes → Versiones de preajustes conserva hasta 50 instantáneas distintas por preajuste entre reinicios. Al guardar registra las configuraciones anterior y nueva sin duplicados. Seleccionar una versión muestra diferencias de campos frente a los ajustes actuales de las páginas. La vista previa aplica esa configuración a los controles; Cancelar, Escape o cerrar restaura los ajustes originales. Restaurar aplica y guarda la versión, revirtiendo los ajustes de las páginas si falla la aplicación o el guardado. Las instantáneas contienen rutas de medios, sin copiarlos; la vista previa no abre superposiciones. Los preajustes JSON/ZIP existentes siguen siendo compatibles. El historial en presets/.versions permanece tras eliminar un preajuste para reutilizar su nombre.

Mascota → Identidades guarda UUID, nombre, ánimo, saciedad y afecto independientes para cada mascota por capas o Puppet. Antes de crearla elija una identidad guardada para continuar tras reiniciar; Nueva mascota empieza de nuevo. Solo la primera identidad migra una vez los antiguos valores compartidos. Clonar copia los valores actuales a una identidad nueva; alimentar no cambia otras mascotas. Renombre, actualice, exporte o importe guardados JSON individuales; importar siempre crea una identidad nueva. Una identidad solo puede estar activa una vez. Los guardados no incluyen archivos de recursos, scripts ni chats; los preajustes portátiles excluyen IDs locales. Hasta 256 identidades se almacenan en ajustes; los cambios de la mascota de escritorio se guardan tras una breve espera y al cerrar. Alimentar un puppet solo modifica valores guardados, no movimientos ni tamaño de Rigora.

Exporte los guardados de mascotas con otro nombre de archivo. La exportación rechaza los nombres reservados de ajustes, hogar, copias de seguridad, archivos temporales y de bloqueo, así como los archivos de destino enlazados.

Imagen → Comparar imágenes muestra dos referencias con zoom/desplazamiento compartidos: lado a lado, superposición transparente, separador deslizante o diferencia absoluta RGB. Alinee arriba a la izquierda o al centro sin escalar, o ajuste B dentro de A proporcionalmente. La rueda amplía ambas; el deslizador controla opacidad de B o separador. Transparencia y márgenes se comparan sobre blanco; negro significa RGB iguales. Solo se usa el primer fotograma animado. Decodificación, alineación y cálculo se ejecutan en segundo plano con una solicitud cada vez y solo se aplica la selección más reciente; opacidad/separador reutilizan imágenes. Límites: 64 MiB por archivo, 8.192 píxeles por lado y 16.777.216 por imagen/lienzo. Un fallo conserva el par anterior; cerrar libera imágenes e ignora resultados tardíos.

Ajustes → Reglas añade prioridad (-1000…1000), espera (0…86400 segundos enteros), vista previa de condiciones e historial de sesión. Las reglas activadas van de prioridad baja a alta; empates mantienen el orden de la tabla. La espera usa un reloj monotónico: consume las transiciones bloqueadas y no ejecuta al vencer si las condiciones siguen verdaderas. La vista previa inspecciona filas sin guardar, sin acciones ni transiciones consumidas. Los últimos 200 registros conservan condiciones, contexto y resultados enviado/ejecutado/fallo/espera solo en memoria. Las filas nombradas inválidas impiden guardar. Hasta 200 reglas tienen identidades distintas incluso con nombres iguales; las condiciones no mostradas se conservan. Los fallos declarados por las acciones se registran y no detienen reglas posteriores.

Las reglas cargan, reproducen o detienen escenas y muestran, ocultan, mueven o cambian la opacidad de capas nombradas. Seleccione la fila y Elegir escena / capa para buscar JSON, .fescene o .puppet, elegir pantalla principal/todas/índice y una capa del editor. Una ruta vacía reproduce la escena actual. Los archivos se leen en segundo plano; un candidato fallido conserva la reproducción existente. La última solicitud reemplaza las pendientes; las acciones de capa posteriores esperan y fallan con ella. Se rechazan capas bloqueadas o ausentes. Los cambios admiten deshacer y actualizan la reproducción; opacidad 0–100, posición ±100000. Detener cancela solicitudes y cierra la reproducción; los recursos del editor quedan hasta reemplazar o cerrar la aplicación. El historial refleja el resultado asíncrono real. Paleta de comandos: ruta o {"path":"scene.fescene","screen":"primary"}, clave para mostrar/ocultar, {"layer":"title","opacity":50} o {"layer":"title","x":20,"y":30}.

Escena → Script → Plantillas de escena (también en la paleta de comandos) ofrece Escritorio de trabajo, Enseñanza y Concentración con texto traducido editable. Previsualice y elija pantalla principal o número antes de Aplicar y reproducir; las proporciones se adaptan al tamaño lógico disponible. Se incluyen todos los recursos; los ausentes se indican por capa/campo/ruta y bloquean la aplicación. La transacción de escena reemplaza editor y reproducción; la preparación fallida conserva la escena anterior. Modifique el texto, añada medios y exporte JSON o .fescene portátil. Cerrar la biblioteca cancela solo su propia aplicación pendiente. Concentración incluye recordatorios editables; programación y temporizadores siguen siendo herramientas independientes.

Escena → Editor visual añade vídeo, web, Puppet y audio a imagen/GIF/texto. Active las vistas en vivo explícitamente: hasta ocho fuentes, silenciadas hasta Escuchar, pausadas al ocultar y liberadas al desactivar o cerrar. Fotogramas limitados a 1280 píxeles por lado; errores visibles. Las escenas con capas nombradas componen vídeo, superficie propia web y fotogramas Puppet fuera de pantalla Rigora con todas las capas visuales en orden z; audio invisible. Doble clic en web/Puppet durante reproducción o Interactuar en el editor abre la misma ventana nativa. Puppet requiere OpenGL nativo y runtime opcional; la vista no ejecuta scripts y las mascotas de escena usan estado temporal. Ventanas web/vídeo/Puppet independientes disponibles. JSON/.fescene conserva tipos y referencias compatibles.

Herramientas → Grabar área ofrece GIF o AVI silencioso (Motion JPEG), 1–20 fps, Pausa/Reanudar y Cancelar. El estado muestra segundos efectivos, fotogramas aceptados y descartados. Las pausas no cuentan en reproducción ni límite; se puede detener en pausa. AVI: una hora, 72.000 fotogramas y 2 GiB; GIF: 120 segundos/600 fotogramas. Ambos usan cola de tres fotogramas/64 MiB y salida atómica. AVI conserva un JPEG e indexa en disco; intervalos descartados repiten la última imagen. Fallos de codificación, tamaño o disco y cancelación preservan el destino existente. Sin audio.

Escena → Editor visual → Línea de animación edita x/y/opacidad de una capa desbloqueada, con inicio de fundido o deslizamiento. Tiempos únicos crecientes: 0–3600 segundos, 128 claves por capa; opacidad 0–100, posición ±100000, linear/smooth. Celdas vacías mantienen el canal. Aplicar permite deshacer; JSON/.fescene conserva pistas. Explore, reproduzca, pause, reanude o repita sin guardar posiciones temporales; restablezca antes de editar. Reproducción: controles separados y reloj monotónico compartido entre pantallas. Ocultar pausa el tiempo; pausa explícita persiste al mostrar. Medios siguen la pausa; repetir controla pistas. Acciones de escena funden un fotograma anterior 0,5 segundos, liberan motores antiguos y empiezan en cero. Escenas antiguas compatibles.

Escena → Salida independiente muestra la escena del editor a 640×480, 1280×720 o 1920×1080 píxeles, independiente de posición, oclusión y DPI. Vista previa sin cámara; envío explícito requiere pyvirtualcam y controlador compatible. Abrir/enviar/cerrar en un trabajador con último RGB pendiente; dispositivos lentos omiten intermedios. Sin audio. IMAGE/GIF/TEXT y VIDEO/WEB/PUPPET nativos siguen orden; SOUND invisible. Puppet requiere runtime opcional y OpenGL nativo; errores visibles. Hasta 256 capas, ocho fuentes nativas y 16 megapíxeles de ráster total. Detener, Escape, cerrar o editar libera motores y solicita cierre de cámara; reinicie tras editar. Lectores cerrados antes de liberar paquetes.

Herramientas → Editar última captura abre una copia con recorte, flechas, números, texto y ocultación negra opaca. Arrastre sobre vista escalada; coordenadas/salida siguen píxeles físicos. Deshacer/reiniciar y original de solo lectura. Copiar/guardar PNG/fijar usan el mismo resultado plano incluso viendo el original. Ocultación pintada al final; PNG sin original ni capas ocultas. Captura original separada en memoria. Guardado PNG atómico. Límites: 16 megapíxeles, 1000 marcas, 2000 caracteres/texto, 20 estados de deshacer. Cerrar/reemplazar libera documento.

Presentación → Pizarra añade páginas editables independientes, dibujo/selección, multiselección Mayús, mover/borrar trazos y 20 estados de deshacer totales. Botón central desplaza y rueda amplía; selección/movimiento en coordenadas de lienzo, vista por página. .fewhiteboard JSON versionado guarda vectores/vistas para reeditar. Un trabajador valida/lee/escribe; errores conservan pizarra/archivo. PNG solo de página elegida, sin controles/selección/transformaciones y con margen completo del lápiz. Límites: 50 páginas, 2000 trazos/página, 100000 puntos, ocho MiB JSON; PNG 8192 píxeles/lado y 16 megapíxeles. Cerrar/Escape cancela escritura e ignora lecturas tardías. Los controles de la pizarra permanecen sobre el lienzo y legibles al cambiar el motor de renderizado.

Ajustes → Historial de imágenes se activa aparte y está apagado. Abrir no vigila/lee portapapeles. Aplicar activa grabación y SQLite local opcional. 10–200 imágenes, 8–128 MiB PNG; favoritos protegidos pero cuentan, si llenan capacidad rechaza nuevos. Imagen hasta 16 MP/ocho MiB codificada. Un trabajador comprime/miniaturiza/escribe, solo última imagen pendiente y resultados agrupados; omite intermedias si lento. Favoritos/borrar/limpiar, copiar original, fijar y tablero en memoria. Limpiar incluye favoritos/libera páginas; desactivar guardado elimina base manteniendo memoria. clipboard-images.sqlite3 junto ajustes, base hasta 132 MiB más posibles diarios temporales. Sin subidas/OCR automático. Salir desconecta y solicita limpieza asíncrona.

Herramientas → OCR actualizado muestra texto junto a región fija. Inicialmente manual/local; auto explícito 5–60 segundos, copia texto visible/histórico y veinte resultados únicos en memoria. Igual/vacío no duplica. Cuatro ventanas, un trabajo cada una, captura 16 MP/ocho MiB codificada, 20000 caracteres; trabajos lentos omiten repeticiones. Local nunca usa nube aun con consentimiento global. Nube explícita usa consentimiento de capturas/credenciales ScreenTextService y revisión aparte, sin diálogo automático/traducción/subida de texto. Cada actualización puede enviar región. Rechaza solapamiento para evitar realimentación. Windows/X11: Qt local pantalla; Mac: captura nativa asíncrona única, flujo detenido tras imagen. Ocultar detiene captura/timer; cerrar/Escape libera fuentes/historia e ignora resultados tardíos sin esperar. API ya enviada puede terminar. Limpieza colectiva incluye ventanas, sin reapertura automática de captura.

Ajustes → Historial y búsqueda de capturas se activa por separado; abrir no guarda/reconoce. Solo capturas explícitas de región en Herramientas, OCR local en worker sin portapapeles/nube. Busca texto sin distinguir mayúsculas; error OCR conserva imagen con motivo en tooltip. Fecha local exacta YYYY-MM-DD, vacío muestra todo. Copiar, fijar, referencias, favoritos y borrar. capture-history.sqlite3 opcional junto ajustes: 10–200 capturas / PNG 8–128 MiB, cada una 16 MP/ocho MiB, base hasta 132 MiB más diarios. Borrar elimina texto; limpiar incluye favoritos; desactivar persistencia elimina base. Solo última captura pendiente, salta intermedias; cerrar descarta pendientes/resultados sin esperar OCR activo.

Widgets → Tareas y calendario ofrece casillas, vencimiento local opcional e importación UTF-8 .ics local de VEVENT/VTODO individuales. Hoy muestra incompletas sin fecha/vencidas/del día y eventos solapados; finales de todo el día/medianoche exclusivos. IANA TZID conocida con Qt, UTC se muestra local, floating local y fechas no cambian. DST: primera repetición/offset antes del salto; días DURATION nominales. UID+RECURRENCE-ID actualiza, SEQUENCE inferior se ignora, conserva casillas, CANCELLED elimina. Plegado/escapes TEXT; nunca abre enlaces/alarmas/adjuntos. RRULE/RDATE/EXDATE/zonas desconocidas se rechazan atómicamente, exportar ocurrencias individuales. tasks.json junto ajustes: 500 elementos/cuatro MiB, título 1000/descripción 2000 caracteres; escritura atómica conserva anterior si falla. Entrada cuatro MiB/línea 8192, sin red/sync/alarmas. Worker perezoso serializa archivos; cerrar para timers/resultados tardíos. Hoy participa en cierre/ocultación global, apertura explícita sin restauración automática; datos persisten.

Registros de cancelación cuentan en 500 e impiden que imports antiguos resuciten eventos. Limpiar todo pide confirmación y borra tareas, eventos y cancelaciones. Hoy usa pintado Qt software normal para evitar que el compositor cubra controles.

Ajustes → Biblioteca de recursos: imágenes/GIF, texturas .puppet, escenas JSON/.fescene con miniaturas estáticas, etiquetas, búsqueda sin mayúsculas y favoritos. No copia/borra/ejecuta; olvidar quita catálogo. asset-library.json junto ajustes: 200 entradas/un MiB, 32 etiquetas de 40 caracteres; imagen 64 MiB/16 MP, archivo 256 MiB, escena 256 capas. Escena estática con sustitutos de medios, Puppet primera textura. Referencias: escena actual, presets locales activos, JSON registrados (200/16 MiB), rutas ausentes conservadas. Relocalizar valida tipo y confirma referencias, edición anulable actual y reparación JSON/presets escribibles del espacio local y catálogo. Texto, historial inmutable, paquetes, escenas externas/Workshop solo lectura; copias importadas locales posibles. Cambios paralelos abortan. 50 archivos/16 MiB protegidos por diario atómico .asset-relink.json, recuperación antes del siguiente job; conflicto conserva diario. Candado OS .asset-library.lock protege otras instancias. Worker perezoso decodifica/lee/escribe, cerrar cancela escrituras pendientes y restaura edición actual sin cambios adicionales, ignora resultados tardíos. Reiniciar reproducción tras cambiar ruta.

Centro de control → Seguir ventana elige overlay registrado de nivel superior y objetivo Windows visible. Desplazamiento inicial proporcional sigue movimiento/tamaño; overlay lógico y posición física sin activar/redimensionar, limitada área de monitor, revisión 250 ms. Minimizar oculta, restaurar respeta ocultación manual/global; cerrar/ocultar/perder identidad desvincula. Propiedad única reversible + PID/thread evita HWND reutilizado; UIPI/objetivo elevado puede denegar. Desvincular antes de arrastrar nuevo offset. 64 enlaces temporales sin restaurar sesiones; cerrar/todos/salir quita cookies/para timer. Solo adaptador Windows verificado, otros muestran motivo. Ventanas propias en una pantalla 125% verificadas; DPI mixtos entre monitores requiere otra pantalla.

Centro de control → Perfiles de monitor guarda/restaura combinaciones (20 perfiles/200 ventanas/512 KiB local monitor-profiles.json). Posición proporcional adapta resolución/principal/DPI, tamaño lógico conservado; combinación nueva devuelve ventanas al principal. Automático opt-in separado, eventos Qt/nuevos overlays agrupados 500 ms, sin cambiar ajustes OS. Hardware ambiguo da error; mismo tipo/nombre no se guarda pero se recupera. Pantalla completa/escenas/seguidores excluidos; no crea overlays ni adivina handles. Solo coordenadas lógicas Qt. Verificado nativo en un Windows125%; conectar/desconectar, principal y DPI mixtos requiere más hardware.

Composición estática software reutiliza un frame ≤16 MP; contenido/DPR, transformación, opacidad, orden, clip, tamaño/DPI invalidan. Sin cambios no repinta, vídeo/animación sigue; GPU readback igual. Salir/Cerrar todos comparten registro: cerrar una vez antes de vaciar, restablecer fondos/cleanup antes de assets. Timer sin bloqueo mantiene Qt hasta acabar trabajos locales cancelados. Manifest API v1; examples/plugins/clock muestra QWidget overlay_widgets, release_overlay_resources/shutdown opcionales y get_state/set_state. Presets de plugins cargados bajo plugin:<nombre página>, rollback transaccional, sin cargar código. Copiar a plugins/, habilitar y aprobar digest, sin sandbox OS. Benchmark py -m benchmarks.scene_composition --output build/scene-benchmark.json, --baseline-file fiable opcional compara píxeles; datos/procedimiento docs/benchmarks/README.md.

Ayuda → Capacidades plataforma lee requisitos/errores sin captura/listeners. Linux requiere pulseaudio-utils (parec), PulseAudio/PipeWire-Pulse; monitor salida predeterminado para espectro/reacción, micro para labios. A diferencia del peak Windows lee muestras reales; primera consulta habilitada inicia worker/hijo propio, solo2048 float saneados RAM, descarta viejos, sin guardar/enviar. Stop/cerrar/salir termina solo hijos propios sin GUI join, errores de dispositivo/servidor/permisos visibles. Ventanas/layout/topmost/monitor vía python-xlib Linux, EWMH/XRandR físico, opacidad requiere compositor. X11 pynput necesita DISPLAY/acceso; posicionamiento Wayland arbitrario/input global no disponible incluso Xwayland, UI explica/rechaza perfiles, no afirma observar otras apps Wayland. Validación protocolos usa X11/Wayland aislados/Pulse virtual, hardware audio/multimonitor Linux y Mac pendientes.

El medidor detiene su captura en 1,25 segundos al terminar las consultas reactivas; una nueva consulta activada puede reiniciarla.

Las compilaciones Windows comparten --preset y --debug con la CLI Python. Instalar Rigora en el entorno de compilación para verificar el paquete nativo; se incluyen decodificadores Pillow y datos Rigora instalados. Generar entradas locales con `py tests/integration/scene_build_fixtures.py FIXTURES --puppet SAMPLE.puppet` (PyAV para crear vídeo). En escritorio nativo ejecutar `FrontEngine.exe --verify-scene-build FIXTURES REPORT` con carpeta nueva. La prueba fija aísla ajustes temporales, mantiene silencio y abre solo sus ventanas escena/editor. Verifica siete tipos, JSON antiguo/versionado, exportar/recargar, animación GIF, interacción web, deshacer/rehacer, pausa/reanudar y liberar; escribe result.json y PNG y sale. No ejecuta scripts Python suministrados. Revisar informe y código de salida; falta de runtime/renderizado nativo falla explícitamente.

Selecciona una identidad en la página Mascota y abre Personalizar mascota, también disponible en su menú. Cada identidad conserva tamaño (16–512), velocidad (1–20), comportamiento de suelo/paseo/persecución, escalada, descanso sobre ventanas, bocadillos, volumen (0–100), calma al escribir, descanso automático, lanzamientos e interacciones sociales. Usar valores de la página hereda sus ajustes de presentación; clonar e importar conservan los ajustes individuales. Aplicar guarda de forma atómica antes de actualizar la mascota activa. Cancelar no cambia nada; restablecer los valores requiere pulsar Aplicar. Los errores de guardado o conflictos conservan el borrador. Puppet desactiva los controles no compatibles y solo aplica tamaño, bocadillos y calma al escribir entre los ajustes de presentación. El vestuario nativo y las ilustraciones por capas siguen pendientes.

Identidades de mascotas → Armario abre una vista previa animada independiente. Instalar carpeta valida layered-pet.json y copia los recursos a pet-assets junto a la configuración local. Elige cabeza, cuello, cuerpo y espalda, acción y orientación; guarda hasta 20 conjuntos por mascota. Equipar una prenda reemplaza lo que ocupa los mismos espacios y lo indica; Cancelar lo restaura. Solo se ofrecen prendas para el cuerpo actual y las que no tienen todas las animaciones aparecen desactivadas. Probarse una prenda muestra un breve desfile y Fijar para comparar deja el aspecto actual junto al borrador. Una mascota que se arrastra o está en una interacción cambia de ropa al terminar. A una mascota que aún no tiene personaje se le pide elegir uno primero. Aplicar guarda y actualiza la mascota en el escritorio; Cancelar descarta los cambios desde la última aplicación. Las referencias ausentes se conservan: repara los archivos y actualiza. Puppet no admite esta ropa por capas. Añadir personaje integrado dibuja uno de seis personajes INKSIDE (MOCHI, MOSS, PIP, BOLT, INK o GILL) con treinta prendas de catorce conjuntos ajustadas a su cuerpo y las instala en segundo plano con la misma validación; cerrar el armario lo cancela. Cada personaje ofrece variantes de ojos, boca y tres partes del cuerpo, además de zonas recoloreables, y cada prenda sigue todas sus animaciones. Los nombres de partes y prendas siguen el idioma de la interfaz. El vestuario integrado tiene diecinueve conjuntos en 43 piezas, entre ellos Paseo de invierno, Cocina, Fiesta, Día de escuela y Día de playa; cada pieza sirve para todos los cuerpos integrados. Al abrir el vestuario de una mascota con un personaje integrado, se añade sola la ropa que trajo un FrontEngine más nuevo.

Los personajes integrados caminan, trepan y toman cada pose a partir de sus capas, así que la ropa, las piezas cambiadas y los colores siempre quedan ajustados.

Las mascotas de escritorio siempre se dibujan con el pintado normal de Qt, sea cual sea el renderizado de superposiciones: una mascota mueve su ventana en cada tick y, por la ruta GPU, sus fotogramas dejaban de cambiar mientras se movía.

Las mascotas adoptan posturas adecuadas: el modo Trabajo las sienta, entrar en Descanso reproduce un breve clip de dormirse y salir, uno de despertar. Jugar, la pelota, traer objetos y el pillapilla gastan algo de energía; por debajo de 20, una mascota inactiva se sienta aunque el descanso automático esté desactivado y sigue obedeciendo todas las órdenes. Aterrizar tras soltarla o lanzarla, atrapar una pelota lanzada y encontrarse con otra mascota muestran breves reacciones de aterrizaje, atrapada y saludo sin interrumpir el movimiento, los juguetes ni tus órdenes. Los personajes de terceros sin estos clips usan su animación de reposo o sueño. El aseo termina con un estiramiento, y las mascotas que se cruzan a menudo se saludan como mucho una vez por minuto.

La relación crece con el afecto en cuatro etapas: Recién conocidos, Familiar (20), Cercano (100) y En sintonía (250). La etapa aparece en Estado. Cada etapa tiene su propio saludo, las mascotas cercanas saludan con la mano y las que están en sintonía saltan de alegría; alcanzar una etapa se celebra una sola vez y nada se bloquea ni se pierde. Una mascota guardada que vuelves a invocar te da la bienvenida, y Cerrar desde su propio menú se despide antes de cerrar la ventana. Puppet ahora distingue clic y arrastre como las mascotas por capas: un clic saluda al soltar y solo un movimiento mayor que la distancia de arrastre del sistema mueve la ventana, sin recompensas.

Personalizar mascota también ajusta Charla (Desactivada, Rara vez, Normal, A menudo) para las frases que la mascota inicia sola y Tamaño de animación (Calma, Normal, Animada) para el pulso de audio y las breves reacciones de aterrizaje y atrapada, por separado de los bocadillos y el volumen. Las respuestas a lo que haces siguen apareciendo con la charla desactivada. Puppet aplica Charla a las frases programadas del script. Las presentaciones guardadas antes siguen funcionando con Normal en ambos.

La lista de interacciones del gestor también ofrece los comandos del menú de la mascota activa seleccionada: foto, estado, recordatorio, chat si hay un servicio conectado, clonar y cerrar, además de cada movimiento y expresión de un modelo Puppet. Así, todo el menú contextual es accesible con el teclado.

Usar personaje integrado, en la página de mascota, instala en segundo plano el personaje INKSIDE elegido con su guardarropa y lo selecciona como origen. Iniciar crea entonces una mascota con ese personaje: se puede vestir en el guardarropa y conserva su atuendo si ya lleva ese personaje. Usar modelo Puppet integrado, al lado, sigue creando la versión Rigora Puppet. Primero se instala el personaje, así que una mascota creada desde una tarjeta aparece en uno o dos segundos; su ropa termina de instalarse en segundo plano, y el armario añade la que aún falte al abrirse.

Usar modelo Puppet integrado, en la página de mascota, dibuja en segundo plano el personaje INKSIDE elegido como modelo Rigora .puppet: cabeza, brazos, cola y cuerpo con rig, diez movimientos, tres expresiones y un script que les asigna las acciones del compañero. Se guarda en pet-assets/puppets y se elige como fuente con su script, así que Iniciar lo crea como mascota Puppet.

Con varios monitores a escalas distintas, una mascota arrastrada o devuelta a otro monitor conserva su tamaño, permanece dentro del área de trabajo de ese monitor y camina allí. Los bordes de ventana en monitores escalados se miden en las mismas coordenadas que la mascota, así que se posa justo encima de las ventanas.

El armario muestra las zonas de color declaradas por el personaje o la ropa. Elige zona y color o restaura el original. Solo se tiñen las capas de máscara designadas; los contornos y otros detalles se conservan. Los colores se previsualizan antes de aplicar y se guardan por identidad y conjunto, también al exportar/importar. Sin zonas declaradas, los controles quedan desactivados.

Si falla el guardado al cerrar, la mascota sigue abierta con su estado y temporizador de reintento. Cerrar todo conserva las mascotas que no se pudieron cerrar; salir espera que se guarden antes de liberar recursos. El afecto se limita al máximo admitido para que futuras recompensas no impidan guardar.

Los saludos y las persecuciones requieren dos mascotas visibles en modo juego, sin interacción activa, con sociabilidad permitida y sin arrastre ni pausa al escribir. Las mascotas no disponibles dejan de ser objetivos o participantes. El juego pausa con menos de dos participantes aptos y se reanuda cuando vuelven. Desactivar los bocadillos solo oculta el texto, no las recompensas sociales.

El temporizador de concentración pone a las mascotas visibles sin interacción activa en Trabajo y después en Descanso durante las pausas. Detener restaura sus modos anteriores salvo cambios manuales. Cada ronda completa da una vez 3 de afecto y 5 de ánimo a los compañeros visibles aptos; detener antes o esconderlos no da premio. Trabajo/Descanso silencia charlas espontáneas. El reloj usa tiempo transcurrido monótono, no cambios de hora del sistema.

Al iniciar la concentración, las mascotas se sitúan abajo a la derecha de su pantalla si hay espacio. Al detenerla se restaura su posición anterior solo si no las moviste ni cambiaste su modo.

Los personajes por capas pueden ofrecer variantes de cara y cuerpo. El vestuario permite previsualizarlas por mascota; Aplicar guarda la selección y los conjuntos conservan personaje y partes. Cada variante debe cubrir todos los fotogramas. El arte definitivo de los seis personajes sigue pendiente.

El menú de las mascotas por capas permite fotografiar la apariencia actual o elegir una pose por capas y guardar un PNG transparente. No incluye el escritorio ni bocadillos. Las fotos Puppet usan un renderizador Rigora compatible e inicializado para una imagen transparente fija sin capturar el escritorio. La validación GL nativa sigue pendiente.

En mascotas por capas elige acariciar y mueve el puntero de un lado a otro. Tres movimientos claros inician una reacción; el temblor no cuenta. Arrastre y juego social se pausan. Salir, ocultar, cambiar de modo o terminar cancela la caricia incompleta. Los premios requieren finalización y respetan la espera.

Las mascotas por capas pueden lanzar y guardar una pelota. Arrastra y suelta para relanzar; clic derecho para guardar. La mascota la devuelve al inicio y gana 1 afecto con 30 segundos activos de espera. Trabajo/descanso, otras acciones, ocultar, pausa al escribir o tiempo agotado cancelan sin premio. Puppet también recoge la pelota (ver abajo).

Las mascotas de suelo bajan de las ventanas para buscar la pelota. Posarse en ventanas se pausa durante el juego y se reanuda después; regresan al suelo cerca de la posición horizontal inicial.

El punto de luz es un objetivo pequeño que se arrastra dentro de una distancia limitada. Las mascotas de suelo lo siguen por el suelo. Suéltalo y deja que lo alcancen para iniciar una breve reacción, premiada al completarse con la espera habitual. Clic derecho o Guardar termina. Solo un juguete por mascota.

Clonar usa personaje/modelo, apariencia, preferencias y biblioteca de la mascota original, aunque la página de ajustes seleccione otro recurso. El clon recibe una identidad nueva; sus cambios no afectan al original. Los clones Puppet conservan script, parámetros y expresiones activas.

Completar una sesión válida solicita celebrate y luego Descanso. Aplicar un vestuario cambiado solicita outfit_show. Duran dos segundos activos, sin premios extra ni guardado; acciones o modos manuales interrumpen. Animaciones ausentes usan idle. El arte final y la adaptación Puppet siguen pendientes.

Selecciona una identidad activa y Traer mascota para moverla al área útil del monitor elegido. Las ocultas reaparecen, acciones incompletas y juguetes se detienen y los límites físicos de las mascotas por capas se actualizan. Apariencia y valores no cambian. Inicia las inactivas y reduce las demasiado grandes.

Los scripts Puppet pueden usar frontengine_actions para vincular estados a movimientos y expresiones existentes. Los nombres se validan antes de iniciar; no se adivinan animaciones. Al terminar se liberan efectos de reacción conservando elecciones manuales. Formato: docs/formats/puppet-companion-actions.md. Validación visual nativa pendiente.

Tras elegir acariciar, Puppet espera movimientos del puntero de ida y vuelta. Salir, Esc, ocultar, cambiar de modo o quedarse quieto cancela la caricia incompleta. No se arrastra la ventana al acariciar. Validación nativa de gestos pendiente.

El vestuario ofrece seis colores rápidos para la zona declarada seleccionada. Previsualiza y aplica; Cancelar conserva la apariencia guardada. También permite elegir libremente y restaurar el color original.

Los menús de las mascotas por capas y Puppet ofrecen cuatro golosinas ficticias sin arrastrar archivos. Comparten finalización, límite de saciedad y espera. Alimentar termina la caricia incompleta sin recompensa; la mascota por capas guarda el juguete.

Cada mascota puede guardar una golosina favorita y otra distinta que le guste menos. Solo cambia el ánimo al completar la comida; saciedad, afecto y espera no cambian. Las ediciones durante la comida rigen en la siguiente. Los perfiles antiguos son neutros. food_like y food_dislike son opcionales; animaciones finales pendientes.

Ven aquí permite a las mascotas por capas seguir un marcador cercano arrastrable. El modo suelo sigue el suelo y los modos libres usan dos ejes. Al llegar saluda con la espera habitual. Clic derecho o Finalizar interacción cancela, igual que trabajo/reposo, ocultar, alimentar o cambiar de juguete.

La sección de identidades permite elegir y ejecutar interacciones para la mascota activa seleccionada. Con teclado se puede saludar, acariciar brevemente, asear, dar golosinas, cambiar juego/trabajo/descanso o cancelar. La caricia usa las reglas temporizadas sin gestos del puntero. No inicia mascotas ocultas o inactivas.

Cambiar el idioma con el vestuario abierto actualiza las opciones Ninguno, Falta y Restablecer valores. Conserva colores, piezas, nombres de conjuntos pendientes y la posición de la vista previa. Los nombres de recursos mantienen el texto del autor.

Para elegir destino con teclado, selecciona Ven aquí en el gestor e introduce desplazamientos horizontal/vertical en píxeles lógicos. Los negativos indican izquierda/arriba. El destino queda en el área cercana; el modo suelo ignora el desplazamiento vertical. Ejecutar inicia la llamada y finalizar interacción la cancela. Las mascotas ocupadas o no compatibles conservan su interacción.

Puppet admite Ven aquí desde su menú o los desplazamientos de teclado del gestor. La ventana completa y el marcador quedan dentro del área de trabajo. Al llegar el centro y permanecer medio segundo, comienza el saludo compartido. Arrastrar, cuidar, cambiar modo, ocultar, redimensionar, cambiar el área o dar órdenes manuales cancela. Usa la reacción walk declarada; en su ausencia conserva el aspecto nativo. El temporizador solo funciona durante la llamada. Validación nativa GL/foco pendiente.

Puppet puede perseguir un punto de luz arrastrable desde el menú. El gestor permite a las mascotas por capas y Puppet colocarlo con teclado. Soltarlo cerca durante medio segundo inicia el juego compartido de tres segundos; el afecto llega solo al completar, con la espera habitual. Llamada y luz comparten un objetivo. Guardar, finalizar, cuidar, arrastrar, cambiar modo u ocultar cancela.

El menú Puppet también ofrece Lanzar una pelota, y los gestores de mascotas por capas y Puppet pueden lanzarla para la identidad elegida. La física, el relanzamiento al arrastrar, guardar con clic derecho, 1 afecto y 30 segundos de espera se comparten con las mascotas por capas; la ventana Puppet persigue la pelota, la recoge y la devuelve a su centro original sin salir del área de trabajo. Cada relanzamiento reinicia el tiempo límite. Pelota, luz y Ven aquí comparten un objetivo: iniciar uno reemplaza al otro. Cuidar, arrastrar, cambiar modo u ocultar cancelan sin premio. La animación propia de recoger sigue pendiente.

El selector de modo de los ajustes del hogar sigue disponible cuando el modo Reunión seleccionado manualmente oculta la franja del escritorio. Deshacer y rehacer tienen un historial por habitación; si faltan muebles o ya no caben, se conservan la distribución y el historial para volver a intentarlo. Esc cancela la decoración y el dibujo de zonas. Las fotos consecutivas se guardan en archivos separados. Los eventos únicos siguen registrados cuando salen del historial reciente, y las mejoras pagadas de las estaciones se conservan al retirar temporalmente un paquete de muebles. Las partidas antiguas solo pueden recuperar los eventos que aún contienen.

Si el trabajo autónomo no puede comenzar porque faltan materiales, no hay puesto de trabajo o está ocupado, la tarjeta del residente mantiene visible el motivo durante la actividad de ocio elegida en su lugar. Al reanudar el trabajo, se borra el motivo anterior.

Si una orden en cola se rechaza al ejecutarse porque las condiciones han cambiado, la tarjeta del residente conserva el motivo durante la actividad sustituta. La siguiente actividad aceptada lo borra.

Una orden manual de trabajo en cola también informa al iniciarse de materiales ausentes o de un puesto de trabajo inexistente u ocupado. El motivo aparece en la tarjeta del residente; tras resolverlo, se puede repetir la orden.

La escena del hogar y su barra de herramientas permanecen en filas separadas cuando cambia la altura de la lista de asuntos pendientes.

Al terminar un trabajo, la estación muestra brevemente una marca, también tras la última unidad del encargo. Si se guarda la estación antes de mostrar el evento, no se añade ninguna marca.

Mochila, Objetivos, los enlaces de tareas pendientes y la navegación de la barra del escritorio desplazan la pestaña elegida del hogar hasta hacerla visible, aunque ya estuviera seleccionada. La navegación también muestra el contenido seleccionado si se usa justo después de abrir la página del hogar.

El deseo de jugar se cumple solo cuando esa mascota termina de jugar. El deseo de comer juntos cuenta solo para quienes comen en la misma mesa, no para espectadores ni juegos compartidos. Interrumpir el juego no concede la recompensa; se conservan los deseos y tiempos de espera guardados.

El hogar gestionado y el de distribución libre mantienen historiales y contadores de mensajes sin leer separados durante la sesión. Al volver se restauran los mensajes y su estado de lectura; si el cambio falla, se conserva la bandeja actual. Un hogar nuevo empieza con un historial vacío.

La distribución libre conserva actividades, objetos y progreso local sin ganar ni gastar monedas. Los precios, recompensas y avisos reflejan esta regla. Al cargar una partida antigua de este modo, el saldo pasa a cero y se conservan los objetos y el historial de transacciones; el saldo del hogar gestionado no cambia.

El cumpleaños de cada residente se celebra una vez cada siete días de juego desde su llegada. El cambio de día o la reapertura de la partida no repite la recompensa de ánimo ni el aviso para el mismo aniversario.

Los nombres de los residentes visibles permanecen dentro de la vista del hogar y de la franja del escritorio en ambos bordes. Los nombres largos se acortan con puntos suspensivos y su fondo sigue el texto mostrado.

Los globos de actividad permanecen dentro de la franja del escritorio en ambos bordes; el texto demasiado ancho se acorta con puntos suspensivos. Se ocultan los globos de residentes fuera del área visible. Los modos Concentración y Reunión ocultan de inmediato los globos existentes.

La orden de dormir continúa con el descanso al volver a la zona de su propia cama, aunque quede mucha energía. Detenerse o recibir otra orden cancela el trayecto. Si se guarda la cama durante el viaje, la mascota duerme una siesta en el suelo al llegar.

Al seleccionar un residente de otra zona, la vista general del hogar cambia a esa zona. Seleccionar un residente de la zona actual o quitar la selección conserva la vista de distribución actual.

Si no se puede guardar el perfil de la mascota al mudarse, el residente permanece seleccionado para que puedas volver a intentarlo cuando se restablezca el acceso de escritura. Si se rechaza la entrada de una mascota guardada o nueva, también se conserva la selección actual; solo se selecciona al nuevo residente cuando entra correctamente.

Si no se puede guardar el perfil de una mascota nueva, se muestra un error y no se añade ningún residente. Restablece el acceso de escritura y vuelve a intentarlo con Nueva mascota. Si ocurre al crear tu primera casa, la casa vacía sigue disponible y el reintento no vuelve a conceder el paquete inicial.

Al cambiar el idioma de la interfaz también se actualizan las opciones de calidad, modo de medición, lectura de texto, forma del marco de cámara y estilo del espectro. Los valores seleccionados se conservan y el cambio de idioma no aplica una configuración distinta a las herramientas.

Al cambiar el idioma de la interfaz, se actualizan las opciones de herramienta de transformación, eje, espacio de coordenadas, proyección y tipo de luz del editor 3D. Los valores seleccionados, el contenido de la escena y el historial de deshacer no cambian.

Las etiquetas de las subpestañas del script de escena y de medios también siguen el idioma de la interfaz, sin cambiar la pestaña seleccionada ni recrear su página. Se conservan el contenido de la escena y el historial de deshacer.

Al cambiar el idioma de la interfaz, se actualizan las opciones del monitor de destino y el texto indicativo de archivos recientes. Los monitores de destino, nombres y rutas de archivos y valores seleccionados no cambian. Esto también funciona después de recargar la lista de archivos recientes.

Las indicaciones de duración automática y ausencia de objeto padre del editor 3D siguen el idioma de la interfaz. La duración y las relaciones entre objetos se mantienen, incluso después de seleccionar otro objeto y volver.

Al añadir un personaje integrado, una barra muestra el progreso de generación e instalación validada del personaje y su ropa. El porcentaje indica pasos completados, no tiempo restante. La barra desaparece al terminar o si hay un error. Cerrar el armario cancela el trabajo pendiente.

Los mensajes de interacción aparecen encima del botón de ejecución, cerca del foco del teclado. En ventanas estrechas, los títulos de sección y los botones de detalles pasan a otra línea. Los campos de identidad e interacción mantienen una anchura mínima legible y se colocan debajo de sus etiquetas cuando es necesario. Se conservan la selección, los valores y los comandos.

Los campos de personalización exponen sus etiquetas visibles mediante la accesibilidad de Qt. Los nombres de golosinas favoritas y rechazadas, tamaño, velocidad, volumen, comportamiento, charla y amplitud de animación siguen el idioma de la interfaz.

Los campos de vestuario y fotos exponen sus etiquetas visibles mediante la accesibilidad de Qt, incluidos los espacios de ropa, conjuntos guardados, pose y tiempo de pose. Los nombres siguen el idioma sin modificar el borrador ni la foto.

La opción de pose capturada sigue el idioma de la interfaz y conserva la pose seleccionada, su tiempo y la foto.

Si la ventana de foto se cierra al elegir la ubicación de guardado, se ignora la ruta devuelta. No se crea ninguna foto ni se sobrescriben archivos existentes. La ventana cerrada también rechaza solicitudes posteriores de guardado.

Cerrar el vestuario al elegir una carpeta o un color descarta el resultado. No se inicia ninguna instalación ni cambia el color. También se ignoran las solicitudes posteriores de selección del vestuario cerrado.

Si el editor de capturas se cierra mientras se elige dónde guardar, se descarta el destino sin crear ni sobrescribir archivos. Cerrarlo durante la entrada de texto también descarta el texto devuelto. Cancelar solo el diálogo de guardado o de texto permite volver a intentarlo en el editor.

Si la biblioteca de recursos se cierra durante la selección de un archivo o carpeta, se descarta la selección devuelta. Cerrarla durante la confirmación de un nuevo vínculo también impide que esa confirmación envíe cambios. Cancelar solo el selector o la confirmación permite volver a intentarlo en la biblioteca.

Si el editor de tareas se cierra durante la selección del calendario o la confirmación de vaciado, se descarta la selección devuelta y se conservan las tareas guardadas. Cancelar solo el selector o la confirmación permite volver a intentarlo. Al abrirlo de nuevo, el editor sigue sincronizado con la lista compartida.

En la paleta de colores, Tab y Mayús+Tab mueven el foco entre la tabla y los demás controles; las flechas cambian de celda. Cerrar la paleta al elegir la ruta de exportación CSS o JSON descarta el destino sin crear ni sobrescribir archivos. Cancelar solo el selector permite volver a intentarlo, incluso tras abrir la paleta de nuevo.

Si los ajustes del control remoto se cierran al elegir la ruta de exportación del certificado público, se descarta el destino. Esa exportación no crea certificados ni archivos de salida y no sobrescribe archivos existentes. Cancelar solo el selector de archivos permite volver a intentarlo en la ventana de ajustes abierta.

En el gestor de Workshop, Tab y Mayús+Tab permiten pasar entre campos, incluida la descripción; Intro añade una línea en ese campo. Cerrar el gestor al elegir el origen o la vista previa descarta la selección. Cerrarlo al escribir el nombre de un preajuste impide esa importación. Tras cancelar o volver a abrir el gestor, puede intentarlo de nuevo. Las subidas ya iniciadas continúan al cerrar el gestor.

Cerrar la salida de escena mientras se elige el color de fondo de la cámara descarta ese color y detiene la vista previa. Cancelar solo el selector de color conserva el color actual y mantiene la vista previa. Vuelva a abrir la salida de escena para elegir otro color. La vista previa no abre una cámara.

Cerrar la comparación de imágenes durante la selección de archivos descarta esa selección. Volver a abrirla desde la página Imagen crea una nueva ventana de comparación. Cancelar solo la selección conserva las imágenes actuales; un nuevo par las sustituye tras descodificarse correctamente.

En Reglas, Tab pasa de la tabla a los demás controles y las flechas cambian de celda. Cerrar el editor de acciones de escena durante la selección de un archivo descarta la ruta. Cerrar Reglas con el editor de destino abierto impide que su resultado modifique la regla. Cancelar conserva el valor anterior; puede volver a abrir el editor para reintentar. Confirmar el destino modifica el borrador. Confirme Reglas para guardarlo.

El consentimiento para procesar texto reconocido y capturas en la nube se guarda por separado. Cerrar la ventana de origen durante la confirmación descarta la respuesta, sin autorizar ni reintentar la solicitud. Cerrar la página Herramientas también conserva el texto anterior y no abre un resultado. Si la página sigue abierta, No muestra el resultado original y Sí reintenta una vez la solicitud original.

En el editor de texto reconocido y la lista de preajustes de señalización, Tab pasa al control siguiente y Mayús+Tab vuelve sin cambiar el texto. Intro sigue insertando una línea nueva. El teclado permite llegar a Copiar o al intervalo de rotación y después cerrar o cancelar. Cancelar la configuración de señalización conserva los valores guardados.

Si falla el guardado de la configuración de señalización, el diálogo muestra el error y conserva los cambios. La configuración anterior sigue activa. Corrige el problema y confirma de nuevo, o cancela para descartar los cambios.

La cena con amigos ocurre cuando al menos tres residentes comen en la misma zona. Las comidas en zonas separadas no cuentan como una reunión. El evento se registra como máximo una vez por día del hogar, incluso después de guardar y volver a abrir.

La lista de preajustes de señalización y el intervalo de rotación usan sus etiquetas visibles como nombres accesibles. Estos nombres cambian con el idioma sin modificar la configuración.

Los preajustes programados muestran etiquetas separadas para hora y minuto. Los campos de preajuste, hora, minuto, tiempo de inactividad y fuente del salvapantallas usan sus etiquetas visibles como nombres accesibles. Los nombres siguen el idioma sin cambiar los valores seleccionados.

Si falla el guardado de la configuración del salvapantallas o de los preajustes programados, el diálogo muestra el error y conserva tu selección. La configuración anterior sigue activa. Corrige el problema y confirma de nuevo para reintentarlo, o cancela para descartar los cambios. Los nombres de las fuentes del salvapantallas también siguen el idioma sin cambiar la fuente seleccionada.

Mientras dibujas en la pantalla, una barra sobre el propio dibujo ofrece lápiz, resaltador, borrador, colores, deshacer, borrar y terminar; se aparta arrastrando su borde izquierdo. Esc también termina y Ctrl+Z deshace. La pausa inteligente ya no toma las capas a pantalla completa de FrontEngine por un programa a pantalla completa y deja en pantalla las herramientas que estás usando (dibujo, pizarra, efectos del cursor, teclas pulsadas, lupa, pantalla congelada, medición, selección de área y simulación de visión del color), así que un dibujo ya no desaparece a medias.

La simulación de visión del color ya no parpadea ni desplaza sus colores. En Windows la capa queda fuera de la captura de pantalla y sigue la pantalla desde un hilo en segundo plano, repintando solo lo que cambia; por eso las capturas y el uso compartido de pantalla no la muestran. Donde no es posible, es una imagen fija tomada al empezar y al cambiar un ajuste.

Cada sección de la página Herramientas empieza diciendo para qué sirve. Medir, Leer texto y Grabar área explican además cada paso, según el modo, la acción o el formato elegidos. La capa a pantalla completa que abren dice qué hacer y Esc la cierra. Medir ya recibe los clics en Windows, la regla cuenta píxeles reales con cualquier escala de pantalla, y Leer texto guarda por separado el idioma de traducción y tu pregunta.

La página Escena ofrece iniciar y detener la escena al pie de cada pestaña. En el editor 3D la vista tiene un fondo oscuro con una cuadrícula, así que se ven una escena vacía y hacia dónde miras; la cuadrícula nunca aparece en el escritorio ni en la salida. Una escena vacía invita a añadir un objeto 3D.

La ventana se pliega. El botón en lo alto de la barra lateral, o Ctrl+B, la reduce a una columna de iconos; una ventana estrecha la pliega sola y la vuelve a abrir al ensancharse. Cada sección se pliega desde su título, y las páginas con varias secciones tienen un botón para plegar o abrir todas; ambas elecciones se recuerdan. En una ventana baja, la cabecera prescinde de su subtítulo. El extremo derecho de la barra de menús indica cuántas superposiciones hay en pantalla y permite ocultarlas, mostrarlas o cerrarlas todas; en macOS, que muestra los menús por su cuenta, queda bajo la página. Las filas de la barra lateral se reparten la altura de la ventana, así que todas las páginas se ven sin desplazarse salvo en una ventana muy baja, y FrontEngine se abre en la página en la que lo dejaste. La imagen tras la ventana es tu fondo de escritorio, leído en este equipo y desenfocado; se desactiva en *Configuración → Tema*.

Identidades → Eliminar identidad olvida para siempre una mascota guardada, tras preguntar; si está en pantalla o vive en la casa, primero hay que guardarla o mudarla. Una mascota vuelve del escritorio a la casa con el afecto que ganó. «Calmarse al escribir» forma parte de los preajustes, y un personaje incluido elegido para una mascota ya no viste a otra.

Una carpeta de fondos puede contener imágenes, GIF o WebP animados y vídeos (MP4, WebM, AVI): los vídeos se repiten sin sonido, se pausan al ocultarse y un archivo que no se puede mostrar se salta.

Cámara → Actualizar muestra las cámaras conectadas después de abrir la página. La regla y el transportador aparecen en grabaciones y al compartir pantalla; solo el cuentagotas queda fuera de la captura.

Un user_setting.json dañado ya no impide arrancar: FrontEngine usa los valores predeterminados y conserva el archivo anterior al lado como user_setting.damaged-<hora>.json. Los ajustes exportados no incluyen el historial del portapapeles, y las notas, mascotas y posición de ventana importadas sobreviven al reinicio. Un preajuste importado nunca reemplaza uno tuyo: recibe un número. Los nombres admiten cualquier idioma.
