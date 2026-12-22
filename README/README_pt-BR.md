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

**Coloque qualquer coisa sobre a sua tela — ou por baixo dela.**

O FrontEngine é um aplicativo de sobreposição para desktop. Vídeo, imagens,
GIFs, páginas web, texto, partículas, som e um mascote animado podem ser
colocados sobre todas as outras janelas (com clique passante, então o que está
por baixo continua funcionando), ou atrás delas como um papel de parede ao vivo.
Em torno disso há um conjunto de ferramentas para a própria tela: filtros de
conforto visual, anotação em apresentações, medição e captura, máscaras de foco
e widgets de área de trabalho.

[Apoie este projeto na Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentação](https://frontengine.readthedocs.io/en/latest/)
 · [Assista a uma demonstração](https://youtu.be/fewogcb3b8Y)

![FrontEngine UI](../image/FrontEngine.png)

---

## Instalação

Python 3.11 ou posterior é compatível, exceto de 3.14.0 a 3.14.4. Para Python 3.14, use 3.14.5 ou posterior. O Windows 10/11 é o alvo principal; o macOS e o Linux executam
o aplicativo, com as diferenças de plataforma listadas em [Suporte de plataforma](#suporte-de-plataforma).

Uma falha nativa do Qt foi reproduzida no Windows com Python 3.14.4; os patches anteriores de 3.14 são excluídos por precaução. Recrie os ambientes virtuais existentes com um interpretador compatível e use-o também para executar o código-fonte. Os EXEs que incluem uma versão excluída precisam ser recompilados com um interpretador compatível. Atualizar o pacote FrontEngine não atualiza o Python.

```bash
pip install frontengine

frontengine                    # or: python -m frontengine
frontengine --preset "Work"    # apply a saved preset on launch
```

Binários pré-compilados para Windows estão na
[página de Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases),
e a versão da Steam entrega o mesmo aplicativo com suporte à Workshop.

> **Saindo.** As sobreposições podem cobrir a tela inteira, incluindo a própria
> janela do FrontEngine, então há duas saídas de emergência que não precisam do
> mouse: `Ctrl+Shift+F12` fecha todas as sobreposições, e **F12 encerra o
> aplicativo por completo** de qualquer lugar (Windows; macOS exige permissão de Acessibilidade — veja *Ajuda →
> Como forçar o fechamento*).

---

## O que ele coloca na tela

A barra lateral agrupa as páginas conforme a finalidade delas. Esta seção segue
essa organização.

Cada página tem um ícone na barra lateral, e a caixa de busca no topo (Ctrl+K) abre Comandos. A barra de menus tem quatro menus: Funções, Predefinições, Configurações (o idioma é a primeira entrada) e Ajuda (com a documentação online). Em uma janela larga, os cartões das páginas de configuração ficam em uma coluna centralizada; o lar dos pets e o editor de cenas usam a largura toda.

**Início**, a página no topo da barra lateral, é a entrada mais rápida: solte em qualquer ponto dela uma imagem, um vídeo, um GIF, um som ou um arquivo `.puppet`, ou clique em *Escolher um arquivo...*, e ele aparece na tela com as configurações da própria página. Oito botões levam à página para escrever na tela, mostrar uma página web, compor uma cena, trocar o papel de parede, notas e medidores, descansar os olhos, se concentrar e apresentar. Abaixo ficam o que está na tela agora, os últimos arquivos mostrados (um clique mostra um deles de novo), suas predefinições e o que espera no lar dos pets.

**Configurações** também é uma página, logo abaixo da Central de controle: todas as opções do aplicativo em um só lugar, agrupadas em Aparência, Inicialização, Automação, Atalhos e controle remoto, Privacidade e dados, e Avançado, cada uma com uma linha dizendo o que faz e se está ligada. O menu Configurações tem as mesmas entradas em submenus, e Comandos encontra cada uma pelo nome; um caminho como *Configurações → Regras* neste documento indica essa entrada em qualquer um dos dois lugares.

### Lar

**Lar dos pets** — a página em que a janela abre na primeira vez. Seus pets salvos se mudam para um pequeno lar, vivem lá por conta própria e trabalham para ganhar moedas.

- *Criar um lar* dá uma cama, uma mesa de jantar, uma escrivaninha e 10 moedas. Nada é criado ou iniciado até você clicar, e todas as outras ferramentas funcionam sem um lar. Antes de criar o lar, todo pet salvo aparece em *Pets que se mudam com você*, todos marcados; desmarque os que devem ficar onde estão. Os marcados se mudam como são - mesma identidade, nome, proximidade, humor, saciedade, energia, aparência e guarda-roupa -, nada é copiado ou zerado, e um pet que ficou de fora pode se mudar depois pela aba Moradores sem que o kit inicial seja dado de novo. O ano do lar tem quatro estações de sete dias de jogo - primavera, verão, outono, inverno -, mostradas na linha de status e como pétalas, folhas caindo ou neve no céu da visão geral (paradas com *Reduzir movimento*); no inverno a chuva cai como neve. Cada estação oferece um objetivo próprio (cultivar flores, brincar, colher ervas, relaxar) pago uma vez; uma estação perdida volta no ano seguinte. Sem pets salvos, *Criar um lar* também traz um primeiro pet e o seleciona.
- *Mudar para o lar* traz um pet salvo; *Novo pet* cria um. Um pet vive no lar ou na área de trabalho, nunca nos dois ao mesmo tempo; energia, saciedade, humor e afeição vêm junto e voltam ao perfil quando ele sai.
- *Organizar* coloca móveis do depósito no chão. Uma prévia vermelha explica por que um lugar não serve (fora do lar, já tem algo ali, bloqueia a entrada); Esc encerra. *Guardar* devolve um móvel ao depósito, e o trabalho nele é pausado mantendo o progresso. Ao organizar, arraste um móvel ou selecione-o e use ← / → para movê-lo uma célula por vez; *Desfazer* e *Refazer* (Ctrl+Z / Ctrl+Y) valem para toda mudança. *Copiar disposição* coloca um código na área de transferência (só móveis e posições - nada de pets, moedas ou dados pessoais) e *Colar disposição* o lê de volta; quatro disposições prontas (*Lar inicial*, *Cantinho aconchegante*, *Oficina*, *Estúdio jardim*) mostram o que falta e o preço antes de *Aplicar disposição* comprar e arrumar tudo, e a disposição anterior fica a um *Desfazer*. *Pintar áreas no chão* rotula trechos do chão como *Moradia*, *Trabalho*, *Lazer* ou *Refeições* (ou remove o rótulo); os pets preferem móveis em uma área pensada para o que estão fazendo, sem que nada mais seja proibido. Com um segundo monitor, *Adicionar uma zona naquela tela* dá ao lar uma zona lá com a própria faixa e *Mover esta zona para lá* move uma; um pet só muda de zona por *Mudar para aquela zona*. Quando um monitor é desconectado, os pets da zona esperam e os móveis ficam onde estavam - nada é copiado - e tudo continua quando a tela volta. A *Árvore para gatos* e a *Parede de escalada* ficam no alto: um pet brincalhão sobe sozinho, os outros precisam de *Escadinha para pets* ao lado e, sem isso, a prévia vermelha diz *Ninguém conseguiria subir* - as estações de trabalho ficam sempre no chão. *A entrada leva a* une as entradas de duas zonas em uma passagem: os pets às vezes vão visitar no tempo livre e voltam para a própria cama na hora de dormir, nunca para uma tela desconectada. *Compartilhar planta…* salva os cômodos e os móveis de todo o lar em um arquivo JSON - sem pets, nomes, moedas, objetivos, nomes de tela ou nada pessoal - e *Visitar uma planta…* abre esse arquivo somente para leitura: você passeia pelos cômodos, nada funciona, é comprado ou salvo, e nada vai para a internet. Um arquivo que não é uma planta é recusado; móveis que este FrontEngine não tem são listados em vez de mostrados.
- O *Trabalho* não precisa de ajustes: no horário de trabalho os pets pegam o que suas bancadas permitem, primeiro o próprio ofício, usando só materiais que já estão na mochila; a aba mostra o que cada um está fazendo com uma imagem do que produz, e qualquer trabalho pode ser cancelado. Cada unidade concluída paga uma única vez, e uma cancelada não paga nada. Os móveis iniciais se arrumam sozinhos, *Posicionar* coloca uma peça do depósito no primeiro espaço livre (ou *Organizar* e clicar no chão), móveis comprados na *Loja* vão direto para o lar, e as recompensas de *Primeiros passos* concluídas e as encomendas para as quais você tem as mercadorias se resolvem sozinhas. A loja, a mochila e o depósito mostram cada peça com uma imagem. Os nomes e preços ficam em linhas separadas, o tamanho dos blocos acompanha a fonte e os nomes longos continuam disponíveis por inteiro nas dicas de ferramenta. A aba *Configurações* mantém só exibir o lar na área de trabalho e reduzir o movimento. As estações de trabalho podem ser *melhoradas* duas vezes pelo menu de clique direito ou pela aba Móveis (preço conforme o móvel e o nível, grátis na organização livre); todas as estações do mesmo tipo compartilham o nível, então guardar ou reorganizar nunca o perde, e cada nível trabalha um quarto mais rápido. Um pet com tempo livre pode ir dar uma mão a outro que trabalha - até dois ajudantes, cada um somando um quarto de velocidade - e aprende um pouco do ofício. Os trabalhos automáticos param de produzir um bem quando o estoque já tem vinte. Os móveis mostram o que acontece neles: um ponto enquanto estão em uso, a ferramenta do ofício (✎ ❀ ⚒) enquanto um pet trabalha ali e um ✓ por alguns segundos após um trabalho concluído. Com *Os pets trabalham durante minhas sessões de foco* ligado, iniciar o temporizador da página Pet coloca um pedido de trabalho na fila de cada pet livre - nada do que ele faz é interrompido, o trabalho dá as recompensas normais e nada lê o que você digita nem pune uma pausa - e um intervalo ou parar o temporizador retira só os pedidos que o próprio lar colocou. Cada ofício tem um trabalho avançado para um pet com habilidade nível 4 em um lar nível 4: *Escrever um romance* (120 moedas), *Montar um buquê* (três flores em um buquê que vale 30) e *Fazer uma caixinha de música* (três madeiras e um brinquedo em uma caixinha que vale 80).
- A *Loja* vende mais móveis; vender devolve no máximo metade do preço, e a cama, a mesa e a escrivaninha básicas nunca são vendidas. O lar tem 45 móveis, cada um com uso ou estilo próprio (camas de uma almofada a um beliche, mesas, várias bancadas por ofício, sofá, pufe, piscina de bolinhas, piano, tapete, aquário e mais); alguns abrem em um nível de lar mais alto, mostrado na loja, assim como contos, flores e banquinhos. A aba *Coleção* reúne o guia de móveis (cada peça e como obtê-la), o que os pets fizeram e o álbum de fotos. O objetivo *Escolher uma rotina* virou *Colocar uma decoração*, já que as rotinas são automáticas; um save antigo mantém seu estado. Os pacotes de móveis adicionam peças à loja e à coleção: cada um é uma pasta em `pet-home-packs` (*Abrir a pasta de pacotes* na aba Configurações) com um `pack.json` - formato `frontengine.home-pack` versão 1, um id estável igual ao nome da pasta, nome, origem e licença, e até 64 peças com id, nome, categoria, largura, sólido ou não, pontos de interação, uso, poses desejadas, preço e conforto - mais uma imagem `furniture/warm_home/<art>.png` por peça (outros temas opcionais) e um `thumbnail.png`. Um pacote é recusado inteiro, com o motivo na aba Configurações, por campos desconhecidos, um caminho ou link que sai dele, uma imagem que não é PNG ou passa de 2 MB, um id duplicado ou qualquer arquivo executável; nada de um pacote é executado. As peças viram `<pack>__<id>`, e as de um pacote removido esperam no save até ele voltar. A segunda coleção traz luminária de chão, plantas suspensas, guarda-roupa, futon, kotatsu, TV, lareira, cavalinho de balanço, telescópio e chuveiro. Os pets agora também usam o cavalete (pintar), o aquário e o relógio de pêndulo (observar) e o guarda-roupa (se arrumar); só as luminárias, as plantas, o tapete e a escadinha para pets são apenas decorativos. Os personagens embutidos têm animações próprias para ler na estante, tocar piano, pintar, observar o aquário, o relógio, a TV, a lareira e o telescópio, tomar banho na banheira ou no chuveiro e se admirar no guarda-roupa, vestidos ou não; um personagem de terceiros sem essa animação usa a pose mais próxima que tiver.
- Um pacote também pode trazer temas - um nome, o tema embutido cujas imagens de móveis ele usa e cores para o chão e o céu de dia e de noite -, que entram na lista de temas da aba Móveis; um pacote só com temas é válido. Um lar que usa um tema de um pacote removido o mantém e fica com a aparência do lar aconchegante até o pacote voltar. Pacotes de móveis, temas e plantas também estão na Oficina Steam como tipos próprios: pacotes e temas assinados entram no lar na próxima vez que o FrontEngine iniciar, e uma planta assinada abre como visita somente leitura. Uma planta lista os pacotes de conteúdo de que precisa, e tanto a lista da Oficina quanto a visita dizem quais não estão instalados.
- A página é organizada como uma tela de jogo: o lar no topo, com dia, hora, clima, moedas e *Iniciar* / *Pausar* em uma linha, e abaixo as abas *Moradores*, *Trabalho*, *Móveis*, *Loja*, *Mochila*, *Metas*, *Caixa de entrada*, *Coleção* e *Configurações*, para que o lar continue à vista enquanto você as usa. Enquanto não há lar, o topo mostra a cama, a mesa e a escrivaninha com que um lar novo começa, ao lado de *Criar um lar*. Abaixo da visão geral ficam *Voltar à área de trabalho*, *Mochila*, *Objetivos* e o zoom (− / + ou Ctrl+roda), e a lista *Esperando por você* com o que o lar não resolve sozinho (um pet para mudar, notas não lidas, móveis no depósito, trabalhos esperando materiais, uma festa pronta, um desejo); um clique abre a aba certa. Ao organizar, a faixa da área de trabalho mostra *Concluir organização*, pois nunca recebe o teclado. Um save de um FrontEngine mais novo oferece *Obter o FrontEngine mais recente*. *Organização livre* troca para um lar separado (``pet-home-sandbox.json``) com todos os móveis, sem custos nem moedas; nada do que acontece lá chega ao lar gerenciado, às moedas e metas dele ou aos valores dos pets. Ao trocar de um para o outro, primeiro salva e o que os pets faziam é interrompido sem recompensa.
- O tempo só passa enquanto o lar está rodando (*Iniciar* / *Pausar*); o tempo com o FrontEngine fechado ou o computador em suspensão nunca é simulado. O lar é salvo em `pet-home.json` ao lado das suas configurações, com a cópia boa anterior em `pet-home.json.bak`. Um save ilegível ou de uma versão mais nova nunca é sobrescrito: a página oferece o backup ou mantém o arquivo antigo e começa um lar novo. Quando um salvamento que falhou é concluído na nova tentativa, sua mensagem de erro desaparece; a Caixa de entrada mantém o histórico de erros. Se, ao sair, não for possível salvar as configurações, o estado dos bichinhos ou do lar, as notas, a última sessão ou o histórico de uso, o FrontEngine permanece aberto para você corrigir o problema e tentar novamente. Os salvamentos anteriores bem-sucedidos e as atividades canceladas não são revertidos.

O rótulo de acessibilidade da lista de trabalhos acompanha o idioma da interface.

A lista de trabalhos destaca a borda ao receber o foco do teclado, mesmo antes de um trabalho ser selecionado.

Cada processo tem uma janela de controle do FrontEngine. A pasta de configurações fica reservada até que suas tarefas em segundo plano e janelas terminem de fechar; outro processo não pode abrir a mesma pasta. JEditor e PyBreeze reutilizam a janela incorporada e permanecem abertos se o salvamento falhar ou o fechamento ainda estiver pendente.

Em janelas estreitas, o estado da casa aparece acima dos botões de ação, que passam para outra linha quando necessário. Após o fechamento completo de uma sobreposição GIF, seu arquivo de origem pode ser movido ou excluído.

A geração de mascotes, as prévias, os guarda-roupas padrão dos mascotes da área de trabalho e dos moradores da casa e as imagens da casa usam o diretório de dados da página de configurações, mesmo quando o aplicativo hospedeiro muda seu diretório de trabalho. Uma biblioteca de mascotes fornecida explicitamente é preservada. As fotos da casa, o álbum e a pasta de pacotes de conteúdo locais usam o mesmo diretório de dados. As novas fotos aparecem no álbum assim que são salvas com sucesso, mesmo quando a casa está pausada.

As ações dos painéis da casa são recusadas durante a preparação e execução do fechamento; os resultados do seletor de plantas são verificados novamente antes do uso. Cancelar o fechamento permite novas ações sem repetir as recusadas.

Após criar uma casa, os atalhos e os textos longos de botões e caixas de seleção quebram em várias linhas em janelas estreitas. Os controles se ajustam ao painel; o desenho da casa mantém sua própria rolagem horizontal. Os nomes e as instruções do móvel selecionado quebram em várias linhas nos painéis estreitos, evitando que a aba Móveis alargue as outras abas da casa. O título da casa e as contagens de móveis em Mochila e Coleção também quebram em várias linhas nos painéis estreitos.

As mensagens de ações da casa acompanham as mudanças de idioma e preservam quantidades, caminhos de arquivos e detalhes originais dos erros. Salvar com sucesso limpa o aviso de falha correspondente sem apagar mensagens mais recentes.

As encomendas diárias são atualizadas na tela quando o dia do jogo muda, mesmo sem outro evento de vida ou recompensa. Clique duas vezes em uma encomenda na aba *Objetivos*, ou escolha-a em *Encomendas* na barra de ferramentas da faixa da área de trabalho, para mandar um pet fazer o que ainda falta: vai o pet que mora onde há uma bancada adequada e tem habilidade suficiente (primeiro o que tem a personalidade daquele ofício, depois o mais habilidoso, depois o que tem menos trabalho), sem interromper o que está fazendo. O que o estoque e os trabalhos em aberto já cobrem é contado primeiro, uma encomenda que já pode ser atendida é entregue na hora e, quando ninguém pode ir, o motivo aparece: nenhuma bancada, pouca habilidade, materiais faltando ou um nível de lar mais alto necessário.

Os eventos já recebidos acompanham as mudanças de idioma e mantêm suas contagens de repetição, nomes originais dos animais e valores das recompensas. Novas notas e a ação de marcar tudo como lido também atualizam imediatamente a lista de pendências enquanto o lar está pausado.

Os hosts que incorporam páginas de configurações individuais devem passar uma DefaultSettingsLifetime explícita por lifetime=. Salve e pare a página antes de encerrar esse ciclo de vida e aguarde seu sinal finished antes de sair do host. [Runtime lifetime API](../docs/formats/runtime-lifetime.md)
- Pets vestidos com um personagem em camadas (um personagem INKSIDE embutido ou um do guarda-roupa) aparecem no lar como são: andando quando estão a caminho, sentados na escrivaninha ou na poltrona, dormindo na cama, comendo à mesa, brincando no baú de brinquedos, se cumprimentando e olhando para onde andam. *Guarda-roupa…* em um morador abre o guarda-roupa de sempre, e uma roupa nova aparece no lar na hora. Os personagens carregam em segundo plano; até lá um marcador colorido aparece no lugar. Pets Puppet que já estiveram na área de trabalho aparecem no lar como uma imagem parada tirada da própria tela deles, quicando ao andar, pulando ao brincar e se encolhendo para dormir. Pets que ainda não têm personagem aparecem como um dos personagens embutidos, sempre o mesmo, e passam a usá-lo assim que são colocados na área de trabalho. Os personagens embutidos têm poses próprias, vestidos, com outras cores ou não: dormem na cama, sentam na poltrona, comem, brincam, escrevem na escrivaninha, regam a jardineira e martelam na bancada, e leem, tocam música, pintam, assistem, tomam banho e se vestem nos móveis feitos para isso (sentar, dormir, comer e brincar também na área de trabalho). Um pet que ainda usa uma versão anterior de um personagem embutido passa automaticamente para a atual, mantendo roupa e cores. Ao abrir o guarda-roupa de um pet que ainda não tem personagem, o personagem integrado com que ele aparece no lar já vem escolhido, então você veste exatamente o pet em que clicou; nada é salvo até *Aplicar*, e um personagem ainda não instalado é desenhado primeiro.
- Quatro *modos* para o lar: *Normal*; *Foco*, que deixa a faixa da área de trabalho em silêncio (sem balões nem cartões); *Reunião*, que esconde o lar, pausa e avisa; e *Economia de energia*, que desenha a faixa a 15 quadros por segundo sem desacelerar a vida dos pets. Enquanto você compartilha a tela, o modo reunião fica ativo. A *Caixa de entrada* reúne trabalho concluído, necessidades, momentos e problemas, junta repetições em uma linha e nunca aparece por cima nem toma o foco; refeições e cochilos que os pets fazem sozinhos nunca entram.
- O lar tem dias, noites e clima: o céu da visão geral segue o relógio do jogo do amanhecer à noite, e períodos limpos, nublados ou chuvosos mudam a cada seis horas de jogo, escolhidos pelo próprio lar, então são sempre os mesmos. O clima é só atmosfera; nunca estraga nada nem faz você esperar. Três temas (*Lar aconchegante*, *Estúdio verde*, *Estúdio noturno*) mudam as cores, nunca a disposição. Os móveis são desenhados como imagens de desenho animado com contorno, modeladas no Blender e coloridas conforme cada tema; o nome de um móvel aparece enquanto ele está selecionado ou durante a arrumação. Chuva, noites estreladas, um primeiro amigo próximo, ficar bom em um ofício, um lar verde, casa cheia, um primeiro conto e uma boa colheita entram para os momentos, doze no total. *Reduzir movimento* impede os pets de deslizar entre os passos e deixa a chuva parada; todo evento também aparece escrito no cartão e na lista de momentos, e o lar não emite sons.
- O som ambiente fica desligado até você ativá-lo na aba *Configurações*, com volume próprio: pássaros de dia, grilos à noite, chuva ou um vento suave de inverno nesse clima. Fica em silêncio enquanto o lar está pausado, em reunião ou o computador está bloqueado. Na faixa da área de trabalho, o fim de tarde e a noite escurecem de leve móveis e pets; as partes vazias da faixa continuam transparentes, então os cliques chegam às janelas de trás. Quando chove ou neva, gotas ou flocos também caem sobre a faixa, numa camada própria que nunca pega o mouse nem o foco; param nos modos foco e reunião e ficam parados com *Reduzir movimento*.
- Os *Objetivos* crescem com o lar: um nível que sobe com marcos alcançados vivendo (os três ofícios, mais moradores, mais móveis, amizades próximas), dez objetivos de *Primeiros passos* com pequenas recompensas resgatadas sozinhas (pule quando quiser; continuam visíveis), três *encomendas* por dia que compram mercadorias por moedas, sem sequências nem punição por dias perdidos, um pequeno desejo por pet que explica como realizá-lo e nunca expira, momentos como aniversários, a primeira criação feita à mão ou um jantar com amigos, e uma festa do lar única quando dois ou mais pets vivem juntos e os três ofícios já foram feitos. *Tirar uma foto* salva o desenho do lar em `pet-album` ao lado das suas configurações; nada da sua área de trabalho é capturado. A mochila mostra quanto da coleção de móveis você tem.
- Os pets também precisam de conforto e companhia. Camas, poltronas e enfeites deixam o lar confortável; pouco conforto pesa no humor. Os pets se cumprimentam, dividem refeições e brincadeiras, ficam mais próximos e às vezes discutem pelo último lugar livre. Cada pet tem uma personalidade fixa (esforçado, brincalhão, quieto, sociável, ou que gosta de jardinagem, escrita ou artesanato) que orienta suas escolhas e deixa o trabalho que ele gosta um pouco mais rápido; nenhuma personalidade torna um pet inadequado para algo. O cartão mostra a personalidade, os melhores amigos e quantos minutos faltam para a atividade atual, e na área de trabalho pequenos balões dizem o que um pet acabou de começar, quem cumprimentou e quanto ganhou. Saves antigos recebem as novas necessidades ao carregar; um lar salvo por esta versão fica protegido contra versões antigas do FrontEngine.
- Os pets também gostam de ficar limpos: a limpeza cai devagar (mais rápido ao brincar), e um pet sujo se arruma onde está ou toma banho numa banheira, que é mais rápido; escovar também ajuda, e quando um pet sujo vive num lar sem banheira, a lista abaixo do lar sugere uma.
- Três ofícios: escrever na escrivaninha, jardinagem em um *Vaso* (ervas deixam as refeições mais alegres, flores podem ser vendidas) e artesanato em uma *Bancada* com madeira da loja (brinquedos para vender, banquinhos que vão direto para o depósito). O trabalho avança em fases visíveis (semear, regar, colher…) e espera em vez de começar quando faltam materiais. A *Mochila* lista tudo o que o lar possui, o que está reservado para trabalho, e vende mercadorias. Comprar sempre custa mais do que vender devolve, e nenhuma cadeia de trabalhos transforma algo de volta em si mesmo.
- O lar também vive na área de trabalho: uma faixa transparente ao longo da borda inferior da tela, apoiada na barra de tarefas. Só os pets, os móveis e o pequeno botão ⌂ recebem o mouse; todos os outros pixels deixam os cliques passarem para as janelas atrás, e a faixa nunca toma o foco. Clique em um pet para ver o cartão dele, clique com o botão direito para dar comandos e arraste para movê-lo; clique com o botão direito em um móvel para guardá-lo. *Mostrar o lar na área de trabalho* a desliga, a camada escolhe acima ou abaixo das janelas (acima por padrão), Ocultar tudo pausa o lar até ele aparecer de novo, e a qualidade da Central de controle escolhe 60, 30 ou 15 quadros por segundo sem mudar o ritmo de vida do lar. A seta ao lado de ⌂ abre uma barra com *Organizar*, *Moradores* e *Trabalho*, além das moedas, do último pet clicado e dos trabalhos abertos; o menu ⌂ a leva para a outra ponta da faixa, e se está aberta e onde fica é lembrado. O menu de clique direito de um pet começa com *Alimentar*, *Fazer carinho* e *Conversar* - um pequeno aumento de saciedade, humor ou companhia, no máximo uma vez a cada meio minuto por tipo e nunca para um pet descansando em outro lugar -, depois *Pedir para* (os comandos), *Guarda-roupa…*, *Trabalho para este pet…* e *Seguir na visão geral*, que o mantém à vista com a visão ampliada. O menu de clique direito de um móvel diz para que serve e quem o usa, e oferece *Mover* (direto na área de trabalho) e *Guardar*. Bloquear o computador pausa o lar do mesmo jeito, e a linha de status avisa até o desbloqueio. Soltar um arquivo sobre um pet do lar conta como alimentá-lo (com a mesma espera de meio minuto); o arquivo nunca é aberto, alterado ou apagado e nunca vira material ou moedas. O menu do pet também tem *Escovar* e *Brincar com um brinquedo* (não enquanto trabalha, come ou dorme), *Vem cá* (ele anda até onde você clicou com o botão direito e espera um pouco), *Brincar de pega-pega* (com o pet livre mais próximo; um ocupado nunca é puxado, e os dois se divertem) e *Tirar uma foto* (aquele pet pela visão geral, salva no álbum). *Ocultar a casa* no menu ⌂ é o mesmo que desmarcar *Mostrar a casa na área de trabalho*, então a casa fica oculta até você marcar de novo. Ao organizar, um móvel na faixa também pode simplesmente ser arrastado para outro lugar, com a mesma prévia e o mesmo desfazer da janela principal. *Trabalho para este pet…* abre a aba Trabalho com o trabalho desse pet já selecionado na lista.
- A faixa pode ficar menor ou maior (75–200 %, móveis, pets e altura juntos) com Ctrl + roda do mouse sobre um pet ou móvel, em ⌂ → *Tamanho* ou na aba Configurações; a escolha é lembrada. Um lar mais largo que a tela nesse tamanho fica na tela e desliza para manter à vista o pet em que você clicou por último (ou os pets). Dê um duplo clique num pet da faixa para fazer carinho. Em 100 % um pet tem 128 px de altura, o tamanho inicial de um pet de área de trabalho; os móveis mantêm o tamanho, então os pets parecem maiores que os móveis que usam. No tempo livre os pets também podem sair da faixa por um a três minutos e passear pela área de trabalho inteira como um pet de área de trabalho: andam pela parte de baixo, sobem pelas bordas da tela e sentam em cima das janelas; clique, clique duplo, clique direito (primeiro *Volte para casa*) e arrastar funcionam como na faixa, e eles voltam andando para casa para comer, dormir, trabalhar ou seguir um comando. *Os pets podem sair da faixa e passear pela área de trabalho no tempo livre*, na aba Configurações, desliga isso; eles também não saem nos modos foco, reunião e economia de energia nem com *Reduzir movimento*. Para mandar um sair agora, clique com o botão direito nele na faixa e escolha *Sair*; quando não pode (passeios desligados, já está fora ou precisa comer ou dormir antes), ele diz o motivo.
- **Funções**, o primeiro menu, reúne todas as ferramentas por finalidade (mídia, cenas e papel de parede, widgets, foco e cuidado com os olhos, apresentação, captura, pets, automação, conteúdo e Workshop, controle de sobreposições, configurações e ajuda), além de *Buscar funções* (Ctrl+K), *Fixadas* e *Recentes*. As entradas abrem as mesmas páginas e executam os mesmos comandos de antes, então atalhos, predefinições, regras, o controle remoto pelo celular e MIDI continuam funcionando; os menus de predefinições, configurações, idioma e ajuda aparecem dentro dele como são. Os grupos da barra lateral se recolhem com um clique no título e ficam assim. O menu da bandeja ganha *Abrir o lar dos pets*.

Se a lista de trabalhos estiver vazia, confira as rotinas dos moradores, as estações de trabalho e os materiais da mochila. Selecione um trabalho ainda não concluído para habilitar seu cancelamento.

Quando todas as recompensas do tutorial forem recebidas ou os objetivos forem pulados, o botão de pular desaparece; a lista continua disponível para consulta.

### Na tela

Sobreposições de mídia. Cada uma escolhe seu monitor (ou abrange todos eles),
lembra onde você a arrastou e tem sua própria opacidade.

Um arquivo escolhido aparece na hora, assim como um arquivo solto na página. A página mostra uma pequena imagem do arquivo, e os controles mudam o que já está na tela enquanto você os move. Você pode mostrar nesta tela, em outra, com uma cópia em cada uma ou como uma única imagem em todas. O botão de fechar, ao lado do botão de início, tira o que aquela página colocou.

- **Vídeo** — com volume, taxa de reprodução e repetição.
- **Imagem** — uma única figura, uma pasta como apresentação de slides, ou um
  **quadro de referência**: várias imagens em uma tela, cada uma arrastável, com
  o quadro inteiro podendo receber zoom e ser deslocado.
- **Web** — uma URL ou um arquivo HTML local, opcionalmente interativo. O **modo
  painel** alterna por uma lista de URLs, para que um display de parede possa
  percorrer páginas por uma tecla de atalho ou um temporizador.
- **GIF / WebP** — animações com velocidade ajustável.
- **Texto** — fonte, cor, contorno, alinhamento e um letreiro rolante, mostrando
  ou uma cadeia fixa ou uma **fonte ao vivo**: relógio, data, contagem
  regressiva, cronômetro, carga do sistema ou o clima. As fontes ao vivo usam um
  modelo `{field}`, e a página lista os campos que cada uma oferece.
- **Som** — música ou sons de fundo que se repetem até você parar; vários podem tocar juntos.
- **Cena** — combine vários dos itens acima em uma única composição descrita por
  um documento JSON que você pode salvar e compartilhar.
- **Partícula** — um efeito de partículas em OpenGL.

<details>
<summary>Capturas de tela (os GIFs podem levar um momento para carregar)</summary>

| GIF | WebP |
| --- | --- |
| ![GIF](../gifs/play_gif.gif) | ![WEBP](../gifs/webp.gif) |

| Vídeo | Site |
| --- | --- |
| ![Video](../gifs/video.gif) | ![Website](../gifs/website.gif) |

</details>

### Área de trabalho

**Mascote de desktop** — um personagem animado que vive na sua área de trabalho.

A página começa com *Seu pet*: clique em um dos personagens embutidos e um pet vestido como ele aparece na hora na área de trabalho. Abaixo, os pets na área de trabalho são listados com *Guarda-roupa*, *Trazer o pet de volta* e *Guardar* (duplo clique traz um de volta); todas as outras configurações ficam recolhidas até você abrir a seção. Os pets voltam sozinhos: os que estavam na área de trabalho quando o FrontEngine fechou voltam, como eles mesmos, na próxima vez que ele inicia, e um pet que você guardou não volta. *Trazer os pets de volta ao iniciar o FrontEngine* em *Comportamento* desativa isso. Na primeira vez, sem pet nem casa ainda, o FrontEngine abre nesta página. Para um pet que ainda não tem personagem, *Guarda-roupa* já abre com o personagem integrado com que ele aparece na área de trabalho, então você veste esse mesmo pet; nada é salvo até *Aplicar*.

- O cuidado salva energia e modos de brincar/trabalhar/descansar por identidade, preservando UUID e estatísticas da versão 1. O menu do pet adiciona cumprimentos, carinho e escovação. Ações com tempo só recompensam a conclusão; animais saciados recusam comida e repetições exigem uma pausa. O cuidado acompanha o tempo ativo, sem acumular tempo oculto ou offline. Puppet compartilha sessão e regras de alimentação; respostas nativas dependem do runtime e do modelo. 

- **Personagens** — todo mascote de desktop é um personagem em camadas: um
  personagem INKSIDE embutido ou um instalado no guarda-roupa, desenhado a partir
  de partes separadas para que roupas, escolhas de partes e cores sempre
  encaixem. Imagens, GIFs e pastas de pacotes de sprites não são usados; um pet
  criado antes a partir de um deles volta como o personagem embutido que o lar
  já mostra para ele. *Escolher modelo Puppet…* cria um pet Puppet (`.puppet`)
  em vez disso.
- **Comportamento** — anda pelo chão com gravidade (arremesse-o e ele quica),
  vagueia livremente, ou persegue o cursor. Mascotes de chão escalam as bordas
  da tela e ficam de pé na borda superior de outras janelas.
- **Vida** — humor, saciedade e um nível de afeição que persistem entre
  execuções. Ele cresce conforme sobe de nível, fala em balões de fala, tira
  cochilos enquanto você está ausente e avisa sobre bateria fraca.
- **Interação** — arraste-o, clique com o botão direito para clonar / alimentar
  / definir um lembrete, e **solte um arquivo sobre ele** para alimentá-lo. O que ele come
  importa — um arquivo compactado é um banquete, música o anima mais do que o
  enche, um documento é uma refeição modesta, um binário é difícil demais de
  mastigar.
- **Pega-pega** — com dois ou mais mascotes na tela, marque *Brincar de pega-pega
  entre si* e um se torna o "pegador": ele caminha em direção ao vizinho mais
  próximo enquanto os outros correm na direção oposta, e pegar alguém passa a
  vez adiante.
- **Reage ao som** — o mascote pulsa com a saída dos seus alto-falantes, ou com
  o seu **microfone** para que se mexa enquanto você fala. Ambos leem apenas o
  *medidor* de saída — um número, não áudio. Os picos são suavizados com uma
  janela RMS e um envelope de ataque rápido/decaimento lento, para que a
  pulsação respire em vez de tremular. Com vários monitores, cada mascote segue
  o ponto de saída de áudio correspondente à sua própria tela.
- **Temporizador de foco** — um pomodoro na mesma página, anunciado pelo
  mascote: ele avisa quando o foco termina e quando a pausa acabou.
- **Chat** — o mascote pode responder você por meio do Claude quando
  `ANTHROPIC_API_KEY` está definido. Desativado a menos que você o habilite;
  veja [O que sai da máquina](#o-que-sai-da-máquina).

**Papel de parede** — reproduza uma pasta de imagens e animações *por baixo* de
cada janela. Cada monitor aponta para sua própria pasta com seu próprio
temporizador, embaralhada ou lida recursivamente, e pode pulsar com o nível dos
alto-falantes. Uma segunda pasta pode assumir durante as horas de silêncio.

**Widgets** — quatro coisas que ficam na área de trabalho:

- **Espectro de áudio** — barras ou um anel, bandas espaçadas em escala
  logarítmica, suavizadas com um seguidor de ataque rápido/decaimento lento e
  marcadores de pico que descem gradualmente.
- **Tocando agora** — a faixa atual dos controles de mídia do Windows quando os
  bindings opcionais `winsdk` estão instalados; caso contrário, o nome do
  aplicativo que está de fato produzindo som.
- **Monitor do sistema** — CPU, memória, disco, bateria e taxa de transferência
  de rede como pequenos sparklines; marque as linhas que você quiser. Uma média
  esconde uma paralisação; uma linha não. Uma linha oculta continua registrando,
  então reativá-la mostra o que aconteceu nesse meio-tempo.
- **Notas adesivas** — cartões editáveis acima de cada janela, mantendo seu
  texto, cor e posição entre sessões.
  O texto das notas adesivas permanece visível e editável ao mudar o mecanismo global de renderização.

### Trabalho

**Foco** — duas sobreposições para quando a tela compete com o seu trabalho.
*Escurecer janelas de fundo* sombreia tudo, exceto a janela em que você está
trabalhando, com intensidade ajustável. *Cobrir uma distração* mascara uma faixa
da tela: a barra de tarefas, um canto de notificações, uma borda, ou tudo. Ambas
deixam os cliques passar, então o que elas cobrem continua funcionando — apenas
para de puxar o seu olhar.

**Cuidado com a tela** — para sessões longas diante da tela:

- **Filtro de cor** — sete tonalidades, do quente passando por âmbar e rosa até
  o cinza, com intensidade ajustável.
- **Régua de leitura** — escurece a página e deixa uma faixa clara que segue o
  cursor.
- **Lembrete de pausa** — a regra 20-20-20, com uma sobreposição de descanso
  quando o intervalo se completa.
- **Simulação de visão de cores** — protanopia, deuteranopia, tritanopia e
  acromatopsia com severidade ajustável, usando o modelo de Machado et al.
  (2009). Diferentemente das outras sobreposições, esta é opaca, porque mostrar
  o que outra pessoa vê significa repintar a tela em vez de matizá-la.

**Apresentação** — para demonstrações, aulas e gravações:

- **Anotação** — desenhe sobre a tela com uma caneta, um marca-texto ou uma
  borracha, com desfazer e limpar.
- **Efeitos de cursor** — um anel ao redor do ponteiro, uma ondulação ao clicar
  e um holofote que escurece todo o resto.
- **Exibição de teclas** — mostra o que você acabou de pressionar, e qual botão
  do mouse você clicou, para que os espectadores possam acompanhar; some após
  alguns segundos. Escolha onde o painel fica e o tamanho do texto, e desative os
  cliques do mouse separadamente.
- **Lupa** — uma visão ampliada da área ao redor do cursor.
- **Quadro branco** — uma tela infinita: arraste para deslocar, role para dar
  zoom, salve o que você desenhou. Os traços vivem em coordenadas da tela, então
  deslocar e dar zoom os deixa onde eles pertencem.
- **Congelar** — fixe o quadro atual de um monitor para que você possa continuar
  trabalhando atrás de uma imagem parada. `Ctrl+Shift+F7` a libera, o que importa
  porque a imagem congelada cobre o botão que faria isso.

**Ferramentas** — medição, captura e manuseio de janelas:

- **Conta-gotas de cor / régua de pixels / transferidor** — clique para
  amostrar ou medir; o resultado vai direto para a área de transferência como
  `#rrggbb`, `rgb(...)`, `hsl(...)` ou uma propriedade personalizada de CSS.
- **Captura de região** — arraste para delimitar uma área; ela vai para a área
  de transferência, pode ser salva em um arquivo, ou **fixada** por cima como uma
  cópia flutuante com zoom.
- **Gravar área** — Gravação: selecione uma área e o GIF o AVI de destino antes de iniciar a captura. Cancelar não inicia a gravação. Uma thread em segundo plano escreve os quadros incrementalmente; a fila é limitada a três quadros e 64 MiB. Um quadro grande demais é recusado. Uma fila cheia pula capturas e preserva o tempo decorrido na reprodução. Taxa, limites de duração e quadros e inserção da câmera permanecem. Parar finaliza de forma assíncrona; o arquivo substitui o destino atomicamente somente após sucesso. Cancelamento e erros removem o temporário e preservam o destino existente.
- **Câmera** — a sua webcam em um círculo, caixa arredondada ou retângulo,
  exibida localmente e nunca gravada. Qualquer entrada de vídeo funciona,
  incluindo placas de captura, e a lista de dispositivos se atualiza sem
  reiniciar, já que as placas normalmente são conectadas enquanto o aplicativo
  já está em execução.
- **Câmera virtual** — envie uma região, com sobreposições e tudo, como uma
  webcam que o Zoom, o Teams ou o Discord possam selecionar como sua fonte de
  vídeo. Precisa do pacote opcional `pyvirtualcam` e de um driver de câmera
  virtual (o OBS instala um); sem um deles, o botão diz isso em vez de falhar
  silenciosamente.
- **Ler texto** — Texto na tela: Ferramentas → Ler texto usa primeiro OCR local: Windows.Media.Ocr no Windows, Vision no macOS ou Tesseract instalado com dados de idiomas. Extração local não precisa de consentimento para a nuvem nem ANTHROPIC_API_KEY; um resultado vazio bem-sucedido não envia captura. Tradução e perguntas podem enviar texto reconhecido à Anthropic somente com consentimento separado para texto e sua chave. Captura como alternativa após falha local exige consentimento próprio para imagens e a chave. O resultado mostra mecanismo e erros; ali é possível retirar o consentimento.
- **Fixar uma janela** — mantenha a janela de outro programa por cima, ou
  atenue-a, enquanto você trabalha diante dela. Apenas o empilhamento e a
  opacidade são tocados, nunca o conteúdo da janela.
- **Réplica de janela** — uma pequena cópia ao vivo sempre no topo de outra
  janela, para que você possa acompanhar uma renderização ou um chat enquanto
  ele está soterrado.
- **Layouts de janela** — salve onde cada janela fica e recoloque-as depois. As
  janelas são identificadas pelo título; uma que não esteja na tela é ignorada
  em vez de ser adivinhada.

---

## Controlando tudo de uma vez

A página **Central de controle** alcança cada sobreposição em cada página, seja
qual for a aba que a abriu: ocultar, mostrar, fechar, silenciar, travar,
redefinir posições, ajustar a opacidade em passos, e aplicar um **nível de
qualidade** (alto / equilibrado / economia) que limita a taxa de atualização de
cada sobreposição e reduz sua resolução de renderização. Ela também carrega um
fundo de chroma-key para o OBS, uma opção *Ocultar da captura*, o painel de logs
e **Fixar nesta área de trabalho** — as sobreposições saem de cena quando você
troca de área de trabalho virtual e retornam quando você volta. Desafixar traz
de volta o que quer que ela tenha guardado.

A primeira seção, **Na tela agora**, lista tudo o que está ativo — com o arquivo, endereço ou texto exibido, e o monitor quando há mais de um — com controle de opacidade próprio e botões para silenciar, ocultar ou mostrar, abrir a página de origem ou fechar. Um recurso com um único interruptor, como o filtro de tela, ocupa uma linha, e fechá-lo ali também o desliga na página dele.

Teclas de atalho globais padrão, todas reconfiguráveis em **Configurações →
Teclas de atalho**:

| Atalho | Ação |
| --- | --- |
| `Ctrl+Shift+F12` | Fechar todas as sobreposições |
| `Ctrl+Shift+F11` / `F10` | Ocultar / mostrar todas as sobreposições |
| `Ctrl+Shift+F9` | Silenciar tudo |
| `Ctrl+Shift+↑` / `↓` | Aumentar / diminuir opacidade |
| `Ctrl+Shift+L` | Travar ou destravar (clique passante vs. arrastável) |
| `Ctrl+Shift+→` | Próxima página do painel |
| `Ctrl+Shift+F8` | Mostrar a folha de atalhos na tela |
| `Ctrl+Shift+F7` | Congelar / descongelar a tela |
| `Ctrl+Shift+F6` / `F5` / `F4` | Reproduzir/pausar mídia, próxima e faixa anterior |
| `Ctrl+Shift+F3` | Mover a janela em primeiro plano para o próximo monitor |
| `F12` | Sair imediatamente (Windows / macOS*) |

O transporte de mídia envia as teclas de mídia do sistema, então alcança
qualquer reprodutor que as escute. Mover uma janela mantém suas proporções em
vez de encaixá-la, que é o que o próprio `Win+Shift+Arrow` do Windows faz.

As mesmas ações — e nada além delas — são o que os controles remotos acionam:

- **Seu telefone** (Configurações → Controle remoto) — o FrontEngine serve uma
  pequena página na sua rede local; abra o link em um telefone e os botões
  acionam essas ações.
- **Um controlador MIDI** — Pressione Learn, mova um botão ou pad e vincule-o. Windows usa winmm integrado; macOS usa CoreMIDI com o extra macos. O botão dispara uma vez no topo; soltar um pad não conta como outro pressionamento.

---

## Predefinições e automação

As **Predefinições** capturam as configurações de todas as páginas de uma vez.
Salve, carregue, exclua, exporte e importe-as no menu **Predefinições**, aplique
uma na inicialização, ou restaure a sessão anterior automaticamente. Uma
predefinição pode ser exportada como um **pacote** — um zip que carrega a mídia
que ela referencia — para que abra em uma máquina que não tem esses arquivos.

Coisas que então decidem por si mesmas, todas a partir do menu **Configurações**.
A pausa inteligente é a única que já vem ligada; todo o resto fica desligado até
você acioná-lo.

| | |
| --- | --- |
| **Regras** | *"Quando estas condições se mantiverem, faça isto."* Combine um dia da semana, uma faixa de horário e qual aplicativo está em foco, então aplique uma predefinição, oculte/mostre/feche as sobreposições, ou defina a qualidade. Uma condição em branco significa "qualquer", e uma regra é executada **uma vez** quando suas condições começam a se manter, em vez de repetidamente enquanto se mantêm. Este é o único lugar onde as condições se compõem; as linhas abaixo conhecem cada uma um único tipo. |
| **Pausa inteligente** | Recolha as sobreposições enquanto um aplicativo em tela cheia estiver rodando, enquanto a máquina estiver na bateria, ou enquanto um aplicativo nomeado estiver em foco. *(Ligada por padrão, para a regra de tela cheia.)* |
| **Perfis de aplicativo** | Aplique uma predefinição quando você mudar para um determinado aplicativo. |
| **Agenda de predefinições** | Aplique uma predefinição em dias da semana escolhidos, em um horário definido. |
| **Tema** | Seguir o sistema, ou sempre claro ou escuro (*Configurações → Tema*). A janela é de vidro em camadas: painéis translúcidos sobre uma cópia desfocada do papel de parede, com um único destaque quente para a ação principal; as páginas dos pets (Lar dos pets, Pet e as janelas de guarda-roupa, personalização e foto) usam um tom quente e a fonte arredondada jf open huninn (o chinês simplificado mantém a fonte do sistema). Configurações de versões anteriores mantêm a aparência clara ou escura que tinham. |
| **Agenda de tema** | Alterne entre um tema de dia e um de noite pelo relógio. |
| **Modo sinalização** | Alterne uma lista de predefinições em um temporizador com a janela principal guardada, para uma máquina deixada em execução como display. |
| **Protetor de tela** | Após um limite de inatividade, exiba o vídeo / imagem / GIF / partícula / página web que você escolheu, e retire-o quando você voltar. |
| **Lembretes** | A cada N minutos, ou uma vez por dia em um horário definido, mostrados como um aviso que se fecha sozinho. |
| **Manter ativo** | Impeça o display de dormir enquanto as sobreposições estiverem ativas. |
| **Iniciar com o sistema** | Iniciar ao fazer login. |
| **Tempo de tela** | Quais aplicativos estiveram em foco e por quanto tempo, com um detalhamento diário e um resumo de sete dias. Ele pausa enquanto você está longe do teclado, mantém no máximo 60 dias, e limpar exclui o próprio arquivo. |
| **Histórico da área de transferência** | Pesquise o que você copiou e fixe as frases que você reutiliza. As áreas de transferência frequentemente guardam senhas, então isto é mantido **apenas na memória** a menos que você marque separadamente "manter entre sessões". |

---

## Idiomas

Sete: English, 繁體中文, 简体中文, Deutsch, Русский, Français, Italiano.

Escolha um em **Configurações → Idioma** e a interface muda **imediatamente** — sem
reiniciar. O que quer que você tivesse aberto permanece aberto: as sobreposições
continuam rodando, e as configurações de cada página são deixadas exatamente
como estavam. Em uma instalação da Steam, a primeira inicialização segue o
próprio idioma do cliente Steam.

---

## Notas de privacidade e plataforma

### O que sai da máquina

Tudo no FrontEngine é local, a menos que esteja nesta lista. Há quatro exceções,
todas por opção do usuário (opt-in):

| Recurso | Para onde vai | Proteção |
| --- | --- | --- |
| **Ler texto** (Ferramentas) | Anthropic API | Texto na tela: Ferramentas → Ler texto usa primeiro OCR local: Windows.Media.Ocr no Windows, Vision no macOS ou Tesseract instalado com dados de idiomas. Extração local não precisa de consentimento para a nuvem nem ANTHROPIC_API_KEY; um resultado vazio bem-sucedido não envia captura. Tradução e perguntas podem enviar texto reconhecido à Anthropic somente com consentimento separado para texto e sua chave. Captura como alternativa após falha local exige consentimento próprio para imagens e a chave. O resultado mostra mecanismo e erros; ali é possível retirar o consentimento. |
| **Chat do mascote** | Sua mensagem vai para a API da Anthropic | Mesma chave, mesma regra; desligado por padrão. |
| **Clima** (fonte de texto) | As coordenadas vão para o Open-Meteo | Sem chave, sem conta, sem dados identificáveis; apenas o que você digitou como localização. |
| **Controle remoto por telefone** | HTTPS | Controle por telefone: Configurações → Controle remoto usa apenas HTTPS, um novo token a cada início e uma lista fixa de ações. O telefone não confia automaticamente no certificado autoassinado. Exporte o certificado público e compare a impressão SHA-256 exibida antes de importar ou confiar nas configurações do telefone/navegador. A chave privada fica na pasta de dados do usuário. Mudança de IP, expiração ou regeneração podem exigir confiar em um novo certificado. Falha ao iniciar TLS não volta para HTTP. |

Os recursos de áudio leem apenas um **medidor** de saída — um único número —
exceto o espectro, que precisa de amostras reais para calcular frequências e
assim captura o fluxo de saída do sistema. Essas amostras são analisadas na
memória, nunca gravadas em disco ou enviadas para lugar algum, e a captura para
no momento em que você para o espectro.

Plugins: ativar o carregamento não autoriza um plugin. plugin.json ou um sidecar para arquivo único declara versão, identidade, entrada e capacidades; a aprovação é verificada antes do import Python e vinculada ao resumo do conteúdo. Mudanças no código ou declaração exigem nova aprovação; plugins antigos precisam de confiança total explícita. Configurações permite revogar aprovações; reinicie para descarregar código ativo. Plugins Python continuam com todos os privilégios do aplicativo: declaração e consentimento não são sandbox do sistema operacional.

### Privacidade em compartilhamento de tela

Suas sobreposições são para você, não para as pessoas com quem você está
compartilhando. Em **Configurações → Privacidade em compartilhamento de tela**,
o FrontEngine pode retirá-las da captura enquanto um aplicativo de reunião
estiver aberto:

- **Elas permanecem na sua própria tela.** Apenas a cópia capturada fica em
  branco — isto usa o `WDA_EXCLUDEFROMCAPTURE` do Windows, uma flag de nível de
  SO que aplicativos de conferência e gravadores respeitam.
- **As máscaras são a exceção.** Uma máscara de distração existe para cobrir
  algo, então ela deliberadamente permanece visível na captura.
- **O gatilho é a sua lista.** O Windows não tem uma API confiável de "estou
  sendo capturado", então ele observa os títulos de janela que você nomeia — o
  que também pega uma reunião realizada em uma aba de navegador, onde o
  executável é apenas o navegador.

Há também um botão manual *Ocultar da captura* na central de controle.

> Isto é privacidade, não segurança: derrota o caminho comum de captura, e nunca
> esconde nada da pessoa sentada à mesa.

### Suporte de plataforma

Tudo o que não estiver listado aqui funciona nas três plataformas.

| Recurso | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Sobreposições e interface comuns | ✅ | ✅ | Qt / X11 |
| Áudio do sistema, espectro e microfone | ✅ | backend* | Pulse† |
| Metadados da reprodução atual | ✅ | — | — |
| Geometria, disposição e mudança de monitor | ✅ | backend* | X11† |
| Cópia de janela ao vivo | ✅ | backend* | — |
| Janelas alheias: primeiro plano / opacidade | ✅ | — | X11† |
| Excluir sobreposições da captura | ✅ | — | — |
| Controle MIDI | ✅ | backend* | — |
| Teclas de mídia | ✅ | backend* | — |
| Área virtual / seleção de Space | ✅ | — | — |
| Saída de emergência F12 | ✅ | backend* | — |
| Mascote sobre outras janelas | ✅ | backend* | wmctrl |

* As entradas macOS «backend» exigem o extra macos, macOS 13+ e as permissões indicadas. Descrevem caminhos públicos implementados, não validação nativa neste computador Windows; veja as notas abaixo.

Onde um recurso não pode funcionar, o botão diz isso em vez de falhar
silenciosamente.

---

## Execução, privacidade e interoperabilidade

Gravação: selecione uma área e o GIF o AVI de destino antes de iniciar a captura. Cancelar não inicia a gravação. Uma thread em segundo plano escreve os quadros incrementalmente; a fila é limitada a três quadros e 64 MiB. Um quadro grande demais é recusado. Uma fila cheia pula capturas e preserva o tempo decorrido na reprodução. Taxa, limites de duração e quadros e inserção da câmera permanecem. Parar finaliza de forma assíncrona; o arquivo substitui o destino atomicamente somente após sucesso. Cancelamento e erros removem o temporário e preservam o destino existente.

Controle por telefone: Configurações → Controle remoto usa apenas HTTPS, um novo token a cada início e uma lista fixa de ações. O telefone não confia automaticamente no certificado autoassinado. Exporte o certificado público e compare a impressão SHA-256 exibida antes de importar ou confiar nas configurações do telefone/navegador. A chave privada fica na pasta de dados do usuário. Mudança de IP, expiração ou regeneração podem exigir confiar em um novo certificado. Falha ao iniciar TLS não volta para HTTP.

Texto na tela: Ferramentas → Ler texto usa primeiro OCR local: Windows.Media.Ocr no Windows, Vision no macOS ou Tesseract instalado com dados de idiomas. Extração local não precisa de consentimento para a nuvem nem ANTHROPIC_API_KEY; um resultado vazio bem-sucedido não envia captura. Tradução e perguntas podem enviar texto reconhecido à Anthropic somente com consentimento separado para texto e sua chave. Captura como alternativa após falha local exige consentimento próprio para imagens e a chave. O resultado mostra mecanismo e erros; ali é possível retirar o consentimento.

Mascotes puppet: instale um runtime Rigora disponível; escolha ou arraste um arquivo original Rigora .puppet v1 para a página Mascote. Puppets usam tela, movimentos e expressões do Rigora, podem ser clonados/fechados e participam dos controles de sobreposição e predefinições. Um .petscript.json opcional usa o mecanismo de scripts existente do Rigora. Versões desconhecidas, caminhos perigosos e recursos inválidos são recusados antes de carregar o runtime.

Os pets Puppet também passeiam sozinhos: depois de alguns segundos de descanso, andam um pouco para a esquerda ou para a direita na altura atual com o movimento de andar, ficam dentro da área de trabalho da tela e voltam a descansar. Arrastar, fazer carinho, Venha cá e os brinquedos, a calma enquanto você digita e os modos que não permitem agir sozinho têm prioridade.

A opção padrão do menu Comportamento, Percorrer todas as ações (aleatório), faz um pet livre escolher ao acaso o que fazer em seguida entre todas as suas ações; Andar pelo chão se limita a andar e esperar. Um pet em camadas escolhe entre andar, esperar, sentar, brincar, se limpar, escalar a parede mais próxima, acenar, dormir, comemorar e exibir a roupa; um pet Puppet escolhe entre um passeio e sentar, brincar, se limpar, acenar ou comemorar no lugar. Um pet invocado começa a andar na hora. As poses ficam no lugar, e um pet sem animação para uma pose mostra sua animação de espera.

Cenas: a página Cena aceita o antigo mapa JSON de entradas, documentos versionados frontengine.scene e pacotes portáteis .fescene. PUPPET contém posição, tamanho, opacidade, parâmetros numéricos finitos e movimento, expressão ou script opcionais. Caminhos JSON são relativos ao arquivo da cena. .fescene inclui mídias referenciadas, o .puppet original e .petscript.json opcional para mover entre computadores. A importação verifica caminhos, links simbólicos, versões e limites de extração. Uma cena FrontEngine continua um pacote de cena; .puppet continua um único personagem Rigora.

macOS: o extra macos usa macOS 13+ e frameworks públicos PyObjC. Os mecanismos fornecem ScreenCaptureKit para tela/janelas e áudio do sistema, microfone, geometria Quartz, disposição/movimento por Acessibilidade, CoreMIDI, teclas de mídia e saída F12. Gravação de Tela, Acessibilidade e Microfone são verificados separadamente; use Ajustes do Sistema → Privacidade e Segurança e reinicie quando solicitado. Opacidade/primeiro plano forçado de janelas alheias, escolha de Spaces e exclusão de capturas de outros apps continuam indisponíveis. Permissões nativas, hardware e desempenho macOS não foram verificados neste computador Windows. Configurações → Permissões e capacidades do macOS mostra cada recurso como disponível, indisponível ou não suportado, com o motivo de permissão ou instalação.

Plugins: ativar o carregamento não autoriza um plugin. plugin.json ou um sidecar para arquivo único declara versão, identidade, entrada e capacidades; a aprovação é verificada antes do import Python e vinculada ao resumo do conteúdo. Mudanças no código ou declaração exigem nova aprovação; plugins antigos precisam de confiança total explícita. Configurações permite revogar aprovações; reinicie para descarregar código ativo. Plugins Python continuam com todos os privilégios do aplicativo: declaração e consentimento não são sandbox do sistema operacional.

Renderização: Configurações → Renderização das sobreposições oferece Auto, GPU ou Software e mostra o mecanismo efetivo. O compositor GPU usa texturas OpenGL, shaders e framebuffers para ordem, transformações, opacidade e recorte; falha de inicialização retorna ao software com o motivo. QPainter ainda pode rasterizar na CPU antes do envio; widgets web/vídeo/nativos podem usar janelas separadas. Captura e gravação podem ler quadros GPU de volta à CPU. Isso não promete captura sem cópia nem ganhos de velocidade medidos. Ao redesenhar uma sobreposição, a atualização do compositor é agendada para depois da pintura da janela pai, inclusive ao trocar o mecanismo de renderização ou o monitor. Auto desenha as sobreposições transparentes com o desenho comum do Qt: o conteúdo já é rasterizado na CPU de qualquer forma, e com alguns drivers gráficos a área transparente de uma janela composta pela GPU ficava preta, escurecendo a tela inteira. Só GPU, ou um fundo de chroma key opaco, usa ali o compositor GPU; o cuidado com os olhos, o escurecimento do modo foco, as camadas de apresentação (teclas, efeitos do cursor, desenho) e o quadro branco sempre desenham com o Qt. Partículas e cenas 3D na área de trabalho verificam se a superfície OpenGL mantém a transparência: se não mantiver, as partículas param e a página Partículas mostra o motivo, e uma cena 3D não inicia e informa o motivo.

Instale os recursos opcionais com os comandos abaixo. As projeções WinRT do OCR acompanham a instalação normal do FrontEngine no Windows; instale os idiomas de reconhecimento do Windows. Tesseract exige executável e dados de idiomas separados. macos adiciona frameworks PyObjC para macOS 13+. Formatos e exemplos estão em docs/formats/.

Rigora é privado e ainda não foi publicado. Instale o runtime gráfico de um checkout vizinho autorizado com o comando abaixo ou de um wheel local confiável com suas dependências gráficas. FrontEngine não oferece um extra Puppet do registro até a publicação do Rigora. Os arquivos `.puppet`, `.petscript.json`, mascotes salvos e cenas continuam compatíveis.

```bash
pip install "../Rigora[gui]"
pip install "frontengine[macos]"
```

[.puppet / .petscript.json / .fescene](../docs/formats/interoperability.md)

---

## Estendendo

- **Steam Workshop** — itens inscritos são captados da própria pasta
  `steamapps/workshop/content` da Steam: predefinições são importadas em
  **Predefinições → Importar conteúdo da Workshop**. Publicar na Workshop precisa do SDK do Steamworks e não é embutido.
- **Plugins** — uma pasta `plugins/` pode adicionar suas próprias abas, seja por
  meio de um mapeamento `FRONTENGINE_TABS = {"name": WidgetClass}` ou de um gancho
  `register(registry)`. Leia primeiro a nota de confiança acima.

---

## Desenvolvimento

```bash
pip install -r dev_requirements.txt
pip install -e .

python -m pytest tests/ -q          # the whole suite, headless (Qt offscreen)
```

A verificação estática usa o pyflakes (em `dev_requirements.txt`), e uma árvore
limpa não imprime nada:

```bash
python -m pyflakes frontengine/ exe/ tests/
```

A suíte de testes roda inteiramente fora da tela e não precisa de display, placa
de som ou câmera; qualquer coisa que toque o mundo externo recebe uma fonte
injetável para que possa ser testada com uma falsa.

- **Arquitetura** — [`architecture_explore.md`](../architecture_explore.md)
  mapeia cada módulo, a estratificação, o contrato de sobreposição e os pontos
  de extensão. Leia-o antes de adicionar uma página ou uma sobreposição: várias
  coisas (o registro da central de controle, sete dicionários de idioma, sete
  árvores de documentação) têm que ser atualizadas juntas, e os testes impõem
  isso.
- **Contribuindo** — veja [`CONTRIBUTING.md`](../CONTRIBUTING.md). Um recurso por
  pull request, todas as verificações de CI verdes.
- **Compilando o executável do Windows** — `python exe/build_exe.py`
  (Nuitka; adicione `--onefile` para um único arquivo).
  Por padrão compila em todos os núcleos da CPU; `--jobs N` limita os trabalhos paralelos (menos memória) e `--jobs -N` deixa N núcleos livres. Cada release do GitHub também traz esta compilação pronta, como `FrontEngine-<versão>-windows-x64.zip` (a pasta standalone, sem `steam_api64.dll`).
- **Documentação** — fontes Sphinx em `docs/`, publicadas no
  [Read the Docs](https://frontengine.readthedocs.io/en/latest/) em todos os
  sete idiomas.

---

## Integração contínua e lançamentos

O trabalho flui `feature → dev → main`, e apenas a última etapa publica:

```
feat/xyz  ──PR──►  dev  ──PR──►  main
                    │              │
              CI, no release   CI + release
```

| Workflow | Gatilho | Finalidade |
| --- | --- | --- |
| `CI` (`ci.yml`) | Push / PR para `main` ou `dev`, disparo manual, ou chamado pelo `Nightly` | Compila, roda os testes unitários, depois compila uma wheel a partir *daquele checkout*, instala-a e inicia o aplicativo — em Python 3.11 / 3.12, Windows |
| `Nightly` (`nightly.yml`) | Cron diário, disparo manual | Chama o `CI`. A agenda vive aqui de propósito: o GitHub desabilita workflows que contêm um cron após ~60 dias de inatividade, e isso, de outra forma, derrubaria as verificações de PR junto |
| `Release` (`release.yml`) | Um pull request **a partir de `dev`** é mesclado em `main`, ou disparo manual | Incrementa a versão, faz commit dela de volta com `[skip ci]`, troca `stable.toml` → `pyproject.toml`, compila sdist + wheel, envia ao PyPI como `frontengine`, cria um release no GitHub com a tag `v<version>`, e faz o fast-forward de `dev` |

A publicação acontece **apenas quando `dev` é mesclado em `main`**. Recursos
chegam em `dev` sem cunhar uma versão, e um lançamento é um pull request
deliberado `dev → main`. Um PR de recurso apontado para `main` por engano ainda
assim mescla, mas não publica — a direção da falha é um lançamento faltante, não
um indesejado.

O segmento de patch é incrementado automaticamente; para um lançamento minor ou
major, execute *Actions → Release → Run workflow* e escolha o segmento. Esse
caminho também reexecuta uma publicação que falhou sem precisar de um novo merge.

As versões vivem em dois arquivos: `pyproject.toml` é o pacote de dev
(`frontengine_dev`) e `stable.toml` é o publicado (`frontengine`).

Um segredo de repositório é necessário: `PYPI_API_TOKEN`, um token do PyPI com
escopo para o projeto `frontengine`. O workflow usa `__token__` como o nome de
usuário do twine, então apenas o próprio token precisa ser armazenado.

---

## Segurança

Reporte vulnerabilidades em particular. A política, as versões suportadas e as notas para operadores estão em [SECURITY.md](../SECURITY.md).

## Licença

Veja [`LICENSE`](../LICENSE). As expectativas da comunidade estão em
[`Contributor_Covenant_Code_of_Conduct.md`](../Contributor_Covenant_Code_of_Conduct.md).

Os manifestos do Workshop têm versão e são validados antes do uso. JSON de metadados desconhecidos não é tratado como predefinição. Os pacotes rejeitam caminhos inseguros, limites de recursos excedidos e nomes de mídia conflitantes.

Os pacotes de predefinição levam só as mídias que uma página realmente escolheu: os arquivos de vídeo, imagem, GIF e som, a imagem de partículas, a imagem, o script e o som do pet, e uma página web que abre um arquivo local. Textos, rótulos e todos os outros campos ficam exatamente como foram escritos, mesmo quando citam um arquivo. Um pacote fica dentro de 4.096 arquivos e 256 MiB para poder ser importado de novo; uma exportação maior é recusada e um arquivo que já estava no destino fica como estava. Carregar uma predefinição com o campo de mídia vazio limpa o arquivo daquela página. O protetor de tela também inicia a partir de uma página de imagem que tenha só uma pasta de apresentação com imagens. A detecção de reunião nunca desfaz um "Ocultar da captura" que você mesmo ligou, e o aviso dela diz quando algumas ou todas as sobreposições não puderam ser ocultadas. Desligar o registro da área de transferência ou o tempo de tela para a coleta na hora; se a escolha não puder ser salva, um aviso diz que a próxima inicialização ainda pode usar a configuração antiga.

Predefinições → Gerenciar Workshop abre o gerenciador Steam; Cena e Pet também têm atalhos. Windows x64 requer Steam online para App 2793470 e steam_api64.dll. Publique cenas .fescene/JSON ou ZIP de predefinições com prévia PNG/JPEG menor que 1 MB. Pacotes de pets sprite não são mais publicados nem carregados; os assinados aparecem como não suportados. Novos itens são privados; atualizações verificam o proprietário. Os envios mostram progresso e termos, guardam IDs para novas tentativas e continuam com a janela oculta. Verifique no Steam os resultados interrompidos. Assinaturas são validadas e copiadas para pastas de versões separadas; conflitos permitem escolher a versão baixada ou local. Carregar preenche a página correspondente; inicie a reprodução nela. Predefinições exigem nome novo. A importação offline continua disponível. Para Steam, acrescente --steam-runtime CAMINHO_DLL a exe/build_exe.py; a DLL fica ao lado do executável, inclusive com --onefile. SDK e steam_appid.txt de desenvolvimento não são incluídos. Pacotes de móveis e temas do lar dos pets são publicados a partir da pasta do pacote (só `pack.json`, a miniatura e as imagens de móveis são copiados) e uma planta a partir do arquivo dela, reescrita a partir das partes verificadas para que nenhum pet, nome, moeda, chat ou configuração vá junto; os pacotes de conteúdo que uma planta usa ficam listados no manifesto.

Windows inclui winrt-Windows.Media.Control para mostrar música e artista via SMTC no widget de reprodução; winsdk antigo permanece como alternativa. Sem sessão de mídia, o resultado fica vazio; a alternativa do nome do aplicativo de áudio é mantida.

A construção do executável verifica dependências e versões antes de compilar; instale requirements.txt no ambiente de construção primeiro.

Cena → Editor visual oferece lista e prévia de camadas de imagem/GIF/texto, arraste em grupo, tamanho pelo canto, posição/tamanho/escala/rotação/ordem/opacidade, alinhamento, bloqueio, visibilidade, duplicação e 100 etapas de desfazer/refazer (Ctrl+Z/Ctrl+Y). Exporte .fescene diretamente; Script permite editar e aplicar JSON. A reprodução restaura tamanho, escala, rotação e visibilidade explícitos. JSON externo inicia novo histórico e preserva os campos existentes.

Abra Comandos pela caixa de busca da barra lateral ou pressione Ctrl+K / Ctrl+Shift+P no FrontEngine. Pesquise no idioma atual, rótulos ingleses ou nomes estáveis; as setas selecionam e Enter executa. Inclui navegação, captura, notas, filtro, Workshop e ações globais. Predefinição/qualidade aceitam um valor. Favoritos e últimos 20 comandos persistem; argumentos e buscas não são salvos.

Os nomes dos plugins não substituem as entradas das páginas integradas.

As páginas dos plugins carregados também aparecem na busca de comandos. Abrir um resultado retorna à página existente e mantém o conteúdo digitado.

Um nome exato no idioma atual aparece antes dos favoritos e comandos recentes. Alterar a busca seleciona o melhor resultado; atualizar favoritos ou o idioma sem alterar a consulta mantém o comando selecionado e seu argumento.

As configurações ficam em cartões: ações frequentes permanecem visíveis e comandos secundários ficam em More actions. Show details expande ferramentas avançadas e mensagens. O editor de cenas coloca a tela ao lado das abas Properties, Preview e Animation. Em janelas estreitas, campos e controles quebram a linha; a ação inferior continua visível. A busca mostra favoritos e dicas de teclado. Uma falha preserva a entrada para tentar novamente; escolher outro comando limpa o argumento anterior.

Texto → TXT / JSON / CSV local exibe UTF-8 com campo e intervalo de 1–3600 segundos. JSON: /chave/índice (ex. /build/tasks); CSV: cabeçalhos únicos, coluna por linhas. Campo vazio: arquivo inteiro. Leitura em segundo plano, uma tarefa por fonte, limite 1 MiB e 65.536 caracteres. Erros de arquivo/campo, formato, acesso e tamanho são explícitos; correções recuperam o resultado. Predefinições salvam arquivo/campo/intervalo. Cenas portáteis copiam o arquivo: compartilhar o pacote compartilha esse retrato dos dados.

Ferramentas → Paleta de cores coleta cliques consecutivos quando ativada. Nomeie/agrupe, edite hex exatos, pesquise, copie e remova; reutilize amostras recentes. Até 512 cores e 50 amostras distintas ficam salvas localmente. Nomes únicos por grupo, sem distinguir maiúsculas; duplicados são rejeitados. CSS/JSON preservam RGB; colisões CSS recebem números. Exportação atômica. Comandos também abre a paleta.

A exportação de paletas recusa nomes reservados para configurações, lar, backups, arquivos temporários e de bloqueio, além de arquivos de destino vinculados.

Predefinições → Versões das predefinições mantém até 50 instantâneos distintos por predefinição entre reinicializações. Ao salvar, registra as configurações anterior e nova sem duplicatas. Selecionar uma versão mostra diferenças dos campos em relação às configurações atuais das páginas. A prévia aplica essa configuração aos controles; Cancelar, Escape ou fechar restaura os ajustes originais. Restaurar aplica e salva a versão, revertendo os ajustes das páginas se a aplicação ou gravação falhar. Os instantâneos contêm caminhos de mídia, sem copiar arquivos; a prévia não abre sobreposições. Predefinições JSON/ZIP existentes continuam compatíveis. O histórico em presets/.versions permanece após a exclusão para reutilizar o nome.

Pet → Identidades salva UUID, nome, humor, saciedade e afeição independentes para cada pet em camadas ou Puppet. Antes de criá-lo, selecione uma identidade salva para continuar após reiniciar; Novo pet começa do zero. Só a primeira identidade migra uma vez os valores compartilhados antigos. Clonar copia os valores atuais para uma nova identidade; alimentar não muda outros pets. Renomeie, atualize, exporte ou importe salvamentos JSON individuais; importar sempre cria uma nova identidade. Uma identidade só pode estar ativa uma vez. Os salvamentos não contêm arquivos de recursos, scripts ou conversas; predefinições portáteis excluem IDs locais. Até 256 identidades ficam nas configurações; alterações do pet da área de trabalho são salvas após breve espera e ao fechar. Alimentar um puppet só muda valores salvos, não movimentos nem tamanho do Rigora.

Exporte os arquivos salvos dos pets com outro nome de arquivo. A exportação recusa nomes reservados para configurações, lar, backups, arquivos temporários e de bloqueio, além de arquivos de destino vinculados.

Imagem → Comparar imagens exibe duas referências com zoom/deslocamento compartilhados: lado a lado, sobreposição transparente, divisor deslizante ou diferença absoluta RGB. Alinhe no canto superior esquerdo ou no centro sem escala, ou ajuste B dentro de A proporcionalmente. A roda amplia ambas; o controle regula opacidade de B ou divisor. Transparência e margens são comparadas sobre branco; preto significa RGB iguais. Só o primeiro quadro animado é usado. Decodificação, alinhamento e cálculo ocorrem em segundo plano com uma solicitação por vez e apenas a seleção mais recente aplicada; opacidade/divisor reutilizam imagens. Limites: 64 MiB por arquivo, 8.192 pixels por lado e 16.777.216 por imagem/tela. Falhas preservam o par anterior; fechar libera imagens e ignora resultados atrasados.

Configurações → Regras adiciona prioridade (-1000…1000), espera (0…86400 segundos inteiros), prévia de condições e histórico da sessão. Regras acionadas vão da prioridade baixa à alta; empates mantêm a ordem da tabela. A espera usa relógio monotônico: consome transições bloqueadas e não executa ao vencer se as condições continuarem verdadeiras. A prévia verifica linhas não salvas sem ações nem consumo de transições. Os últimos 200 registros preservam condições, contexto e resultados enviado/executado/falha/espera somente na memória. Linhas nomeadas inválidas impedem salvar. Até 200 regras possuem identidades distintas mesmo com nomes iguais; condições fora da tabela são preservadas. Falhas informadas pelas ações são registradas e não interrompem regras posteriores.

As regras carregam, reproduzem ou param cenas e mostram, ocultam, movem ou alteram a opacidade de camadas nomeadas. Selecione a linha e Escolher cena / camada para procurar JSON, .fescene ou .puppet, escolher tela principal/todas/índice e camada do editor. Caminho vazio reproduz a cena atual. Arquivos são lidos em segundo plano; falha ao preparar preserva a reprodução existente. A última solicitação substitui as pendentes; ações de camada seguintes esperam e falham junto com ela. Camadas bloqueadas ou ausentes são rejeitadas. Alterações podem ser desfeitas e atualizam a reprodução; opacidade 0–100, posição ±100000. Parar cancela solicitações e fecha a reprodução; recursos do editor ficam até substituição ou encerramento. O histórico registra o resultado assíncrono real. Paleta de comandos: caminho ou {"path":"scene.fescene","screen":"primary"}, chave para mostrar/ocultar, {"layer":"title","opacity":50} ou {"layer":"title","x":20,"y":30}.

Cena → Script → Modelos de cena (também na paleta de comandos) oferece Desktop de trabalho, Ensino e Foco com texto traduzido editável. Visualize e escolha tela principal ou número antes de Aplicar e reproduzir; as proporções se ajustam ao tamanho lógico disponível. Todos os recursos estão incluídos; ausentes são listados por camada/campo/caminho e bloqueiam a aplicação. A transação de cena substitui editor e reprodução; falha na preparação mantém a cena anterior. Edite texto, adicione mídia e exporte JSON ou .fescene portátil. Fechar a biblioteca cancela apenas sua aplicação pendente. Foco inclui lembretes editáveis; agendamento e temporizadores continuam ferramentas separadas.

Cena → Editor visual adiciona vídeo, web, Puppet e áudio a imagem/GIF/texto. Ative as prévias explicitamente: até oito fontes, sem som antes de Ouvir, pausadas quando ocultas e liberadas ao desativar ou fechar. Quadros limitados a 1280 pixels por lado; erros visíveis. Cenas com camadas nomeadas compõem vídeo, superfície própria web e quadros Puppet fora da tela Rigora com todas as camadas visuais na ordem z; áudio invisível. Clique duplo em web/Puppet na reprodução ou Interagir no editor abre a mesma janela nativa. Puppet exige OpenGL nativo e runtime opcional; a prévia não executa scripts e pets de cena usam estado temporário. Janelas web/vídeo/Puppet independentes disponíveis. JSON/.fescene mantém tipos e referências compatíveis.

Ferramentas → Gravar área oferece GIF ou AVI sem som (Motion JPEG), 1–20 fps, Pausa/Continuar e Cancelar. Status mostra segundos efetivos, quadros aceitos e descartados. Pausas não contam na reprodução nem no limite; é possível parar em pausa. AVI: uma hora, 72.000 quadros e 2 GiB; GIF: 120 segundos/600 quadros. Ambos usam fila de três quadros/64 MiB e saída atômica. AVI guarda um JPEG e escreve índice no disco; intervalos descartados repetem a última imagem. Falhas de codificação, tamanho, disco e cancelamento preservam o destino existente. Sem áudio.

Cena → Editor visual → Linha de animação edita x/y/opacidade de uma camada desbloqueada com modelos de entrada suave ou deslizante. Tempos únicos crescentes: 0–3600 segundos, 128 chaves por camada; opacidade 0–100, posição ±100000, linear/smooth. Células vazias mantêm o canal. Aplicar permite desfazer; JSON/.fescene conserva trilhas. Explore, reproduza, pause, continue ou repita sem salvar posições temporárias; redefina antes de editar. Reprodução: controles próprios e relógio monotônico compartilhado entre telas. Ocultar pausa o tempo; pausa explícita persiste ao mostrar. Mídias acompanham a pausa; repetição controla trilhas. Ações de cena misturam um instantâneo anterior por 0,5 segundo, liberam motores antigos e começam do zero. Cenas antigas compatíveis.

Cena → Saída independente mostra a cena do editor a 640×480, 1280×720 ou 1920×1080 pixels, independente de posição, oclusão e DPI. Prévia sem câmera; envio explícito exige pyvirtualcam e driver compatível. Abrir/enviar/fechar em um worker com último RGB pendente; dispositivos lentos pulam intermediários. Sem áudio. IMAGE/GIF/TEXT e VIDEO/WEB/PUPPET nativos seguem ordem; SOUND invisível. Puppet exige runtime opcional e OpenGL nativo; erros visíveis. Até 256 camadas, oito fontes nativas e 16 megapixels de raster total. Parar, Escape, fechar ou editar libera motores e solicita fechamento da câmera; reinicie após editar. Leitores fechados antes de liberar pacotes.

Ferramentas → Editar última captura abre cópia com recorte, setas, números, texto e ocultação preta opaca. Arraste na prévia escalada; coordenadas/saída permanecem pixels físicos. Desfazer/redefinir e original somente leitura. Copiar/salvar PNG/fixar usam mesmo resultado plano mesmo vendo original. Ocultação desenhada por último; PNG sem original/camadas ocultas. Captura original separada em memória. Gravação PNG atômica. Limites: 16 megapixels, 1000 marcas, 2000 caracteres/texto, 20 estados de desfazer. Fechar/substituir libera documento.

Apresentação → Quadro adiciona páginas editáveis independentes, desenho/seleção, seleção múltipla Shift, mover/excluir traços e 20 estados de desfazer totais. Botão central move e roda amplia; seleção/movimento em coordenadas da tela, vista por página. .fewhiteboard JSON versionado guarda vetores/vistas para reeditar. Um worker valida/lê/grava; erros preservam quadro/arquivo. PNG só da página escolhida, sem controles/seleção/transformações, com margem completa da caneta. Limites: 50 páginas, 2000 traços/página, 100000 pontos, oito MiB JSON; PNG 8192 pixels/lado e 16 megapixels. Fechar/Escape cancela gravação e ignora leituras tardias. Os controles do quadro branco permanecem acima da tela e legíveis ao mudar o mecanismo de renderização.

Configurações → Histórico de imagens é ativado à parte e vem desligado. Abrir não monitora/lê área de transferência. Aplicar ativa gravação e SQLite local opcional. 10–200 imagens, 8–128 MiB PNG; favoritos protegidos mas contam, capacidade cheia de favoritos rejeita novas. Imagem até 16 MP/oito MiB codificada. Um worker comprime/reduz/grava, só última imagem pendente e resultados agrupados; pula intermediárias se lento. Favoritos/excluir/limpar, copiar original, fixar e quadro em memória. Limpar inclui favoritos/libera páginas; desativar gravação elimina banco mantendo memória. clipboard-images.sqlite3 junto configurações, banco até 132 MiB mais possíveis journals temporários. Sem upload/OCR automático. Sair desconecta e solicita limpeza assíncrona.

Ferramentas → OCR atualizado mostra texto junto à região fixa. Inicialmente manual/local; auto explícito 5–60 segundos, cópia de texto atual/histórico e vinte resultados únicos em memória. Igual/vazio não duplica. Quatro janelas, um job cada, captura 16 MP/oito MiB codificada, 20000 caracteres; jobs lentos pulam repetições. Local nunca usa nuvem mesmo com consentimento global. Nuvem explícita usa consentimento de capturas/credenciais ScreenTextService e revisão à parte, sem diálogo automático/tradução/upload de texto. Cada atualização pode enviar região. Rejeita sobreposição contra realimentação. Windows/X11: Qt local tela; Mac: captura nativa assíncrona única, fluxo parado após imagem. Ocultar para captura/timer; fechar/Escape libera fontes/histórico e ignora resultados tardios sem esperar. API já enviada pode terminar. Limpeza coletiva inclui janelas, sem reabertura automática de captura.

Configurações → Histórico e busca de capturas é ativado à parte; abrir não salva/reconhece. Apenas capturas explícitas de região em Ferramentas, OCR local no worker sem área de transferência/nuvem. Busca sem distinguir maiúsculas; erro OCR mantém imagem com motivo no tooltip. Data local exata YYYY-MM-DD, vazio mostra tudo. Copiar, fixar, referências, favoritos e excluir. capture-history.sqlite3 opcional junto ajustes: 10–200 capturas / PNG 8–128 MiB, cada uma 16 MP/oito MiB, banco até 132 MiB mais journals. Excluir remove texto; limpar inclui favoritos; desativar persistência exclui banco. Só última captura pendente, pula intermediárias; fechar descarta pendentes/resultados sem esperar OCR ativo.

Widgets → Tarefas e calendário oferece caixas, prazo local opcional e importação UTF-8 .ics local de VEVENT/VTODO individuais. Hoje mostra incompletas sem data/vencidas/do dia e eventos sobrepostos; finais de dia inteiro/meia-noite exclusivos. IANA TZID conhecida via Qt, UTC exibido local, floating local e datas não mudam. DST: primeira repetição/offset antes do salto; dias DURATION nominais. UID+RECURRENCE-ID atualiza, SEQUENCE inferior ignorada, preserva caixas, CANCELLED exclui. Folding/escapes TEXT; nunca abre links/alarmes/anexos. RRULE/RDATE/EXDATE/zonas desconhecidas rejeitadas atomicamente; exporte ocorrências individuais. tasks.json junto ajustes: 500 itens/quatro MiB, título 1000/descrição 2000 caracteres; escrita atômica preserva anterior se falhar. Entrada quatro MiB/linha 8192, sem rede/sync/alarmes. Worker sob demanda serializa arquivos; fechar para timers/resultados tardios. Hoje participa em fechamento/ocultação global, abertura explícita sem restauração automática; dados persistem.

Registros de cancelamento contam em 500 e impedem que imports antigos restaurem eventos. Limpar tudo pede confirmação e exclui tarefas, eventos e cancelamentos. Hoje usa pintura Qt software normal para não cobrir controles com compositor.

Configurações → Biblioteca de recursos: imagens/GIF, texturas .puppet, cenas JSON/.fescene com miniaturas estáticas, tags, busca sem maiúsculas e favoritos. Não copia/exclui/executa; esquecer remove catálogo. asset-library.json junto ajustes: 200 entradas/um MiB, 32 tags de 40 caracteres; imagem 64 MiB/16 MP, arquivo 256 MiB, cena 256 camadas. Cena estática com substitutos de mídia, Puppet primeira textura. Referências: cena atual, presets locais ativos, JSON registrados (200/16 MiB), caminhos ausentes mantidos. Relocalizar valida tipo/confirma referências, edição desfazível atual e reparo JSON/presets graváveis no espaço local e catálogo. Texto, histórico imutável, pacotes, cenas externas/Workshop só leitura; cópias importadas locais possíveis. Mudanças paralelas abortam. 50 arquivos/16 MiB com journal atômico .asset-relink.json, recuperação antes do próximo job; conflito mantém journal. Lock OS .asset-library.lock protege outras instâncias. Worker sob demanda decodifica/lê/grava; fechar cancela escritas pendentes/restaura edição sem mudanças adicionais, ignora resultados tardios. Reinicie reprodução após trocar caminho.

Centro de controle → Seguir janela escolhe overlay registrado top-level e alvo Windows visível. Offset inicial proporcional segue movimento/tamanho; overlay lógico e posição física sem ativar/redimensionar, limitada área do monitor, verificação 250 ms. Minimizar oculta, restaurar respeita ocultação manual/global; fechar/ocultar/perder identidade desvincula. Propriedade única reversível + PID/thread evita HWND reutilizado; UIPI/alvo elevado pode negar. Desvincule antes de arrastar novo offset. 64 vínculos temporários sem restaurar sessões; fechar/todos/sair tira cookies/para timer. Apenas adaptador Windows verificado, outros mostram motivo. Janelas próprias em um display 125% verificadas; DPI mistos entre monitores exige outro display.

Centro de controle → Perfis de monitor salva/restaura combinações (20 perfis/200 janelas/512 KiB local monitor-profiles.json). Posição proporcional adapta resolução/principal/DPI, tamanho lógico preservado; combinação nova devolve janelas ao principal. Automático opt-in separado, eventos Qt/novos overlays agrupados 500 ms, sem alterar OS. Hardware ambíguo gera erro; mesmo tipo/nome não é salvo mas pode voltar. Tela cheia/cenas/seguidores excluídos; não cria overlays nem adivinha handles. Apenas coordenadas lógicas Qt. Nativo verificado num Windows125%; conexão/remoção, principal e DPI mistos requerem hardware adicional.

Composição estática software reutiliza um frame ≤16 MP; conteúdo/DPR, transformação, opacidade, ordem, clip, tamanho/DPI invalidam. Sem mudanças não redesenha, vídeo/animação atualiza; GPU readback igual. Sair/Fechar todos compartilham registro: fechar uma vez antes de limpar, reset de fundos/cleanup antes dos assets. Timer sem bloqueio mantém Qt até trabalhos locais cancelados terminarem. Manifest API v1; examples/plugins/clock mostra QWidget overlay_widgets, release_overlay_resources/shutdown opcionais e get_state/set_state. Presets dos plugins carregados sob plugin:<nome página>, rollback transacional, sem carregar código. Copiar a plugins/, ativar e aprovar digest, sem sandbox OS. Benchmark py -m benchmarks.scene_composition --output build/scene-benchmark.json, --baseline-file confiável opcional compara pixels; dados/procedimento docs/benchmarks/README.md.

Ajuda → Capacidades plataforma lê requisitos/erros sem captura/listeners. Linux requer pulseaudio-utils (parec), PulseAudio/PipeWire-Pulse; monitor saída padrão para espectro/reação, micro para lábios. Diferente do peak Windows lê amostras reais; primeira consulta ativada inicia worker/filho próprio, só2048 float saneados RAM, descarta antigos, sem salvar/enviar. Stop/fechar/sair termina só filhos próprios sem GUI join, erros de dispositivo/servidor/permissão visíveis. Janelas/layout/topmost/monitor via python-xlib Linux, EWMH/XRandR físico, opacidade requer compositor. X11 pynput precisa DISPLAY/acesso; posicionamento Wayland arbitrário/input global não disponível mesmo Xwayland, UI explica/recusa perfis, não afirma observar outros apps Wayland. Validação protocolos usa X11/Wayland isolados/Pulse virtual, hardware áudio/multimonitor Linux e Mac pendentes.

O medidor encerra sua captura em até 1,25 segundo após cessarem as consultas reativas; uma nova consulta ativada pode reiniciá-la.

Builds Windows compartilham --preset e --debug com a CLI Python. Instalar Rigora no ambiente build para validar pacote nativo; decodificadores Pillow e dados Rigora instalados são incluídos. Gerar entradas locais com `py tests/integration/scene_build_fixtures.py FIXTURES --puppet SAMPLE.puppet` (PyAV para gerar vídeo). No desktop nativo executar `FrontEngine.exe --verify-scene-build FIXTURES REPORT` com pasta nova. Teste fixo isola configurações temporárias, mantém silêncio e abre só suas janelas cena/editor. Verifica sete tipos, JSON antigo/versionado, exportação/recarga, GIF animado, interação web, desfazer/refazer, pausa/retomada e liberação; escreve result.json e PNG e sai. Não executa scripts Python fornecidos. Conferir relatório e código saída; falta de runtime/renderização nativa falha explicitamente.

Selecione uma identidade na página Pet e abra Personalizar pet, também disponível no menu do pet. Cada identidade mantém tamanho (16–512), velocidade (1–20), comportamento no chão/passeio/perseguição, escalada, descanso sobre janelas, balões de fala, volume (0–100), sossego ao digitar, descanso automático, arremessos e interações sociais. Usar padrões da página herda seus ajustes de apresentação; clonagem e importação mantêm os ajustes individuais. Aplicar salva atomicamente antes de atualizar o pet ativo. Cancelar não altera nada; restaurar padrões exige Aplicar. Falhas ao salvar ou conflitos mantêm o rascunho. Puppet desativa controles incompatíveis e aplica apenas tamanho, balões de fala e sossego ao digitar entre os ajustes de apresentação. O guarda-roupa nativo e a arte em camadas ainda não foram concluídos.

Identidades dos pets → Guarda-roupa abre uma prévia animada separada. Instalar pasta valida layered-pet.json e copia os recursos para pet-assets junto das configurações locais. Escolha cabeça, pescoço, corpo e costas, ação e direção; salve até 20 conjuntos por pet. Equipar uma peça substitui o que ocupa os mesmos espaços e informa o que foi trocado; Cancelar restaura. Só aparecem peças para o corpo atual, e as que não têm todas as animações ficam desativadas. Experimentar uma peça mostra um breve desfile, e Fixar para comparar mantém o visual atual ao lado do rascunho. Um pet sendo arrastado ou em interação troca de roupa ao terminar. Um pet que ainda não tem personagem é orientado a escolher um antes. Aplicar salva e atualiza o pet na área de trabalho; Cancelar descarta alterações desde a última aplicação. Referências ausentes são preservadas: repare os arquivos e atualize. Puppet não aceita essas roupas em camadas. Adicionar personagem integrado desenha um de seis personagens INKSIDE (MOCHI, MOSS, PIP, BOLT, INK ou GILL) com trinta peças de catorze conjuntos ajustadas ao corpo dele e as instala em segundo plano com a mesma validação; fechar o guarda-roupa cancela. Cada personagem oferece variações de olhos, boca e três partes do corpo, além de regiões recoloríveis, e cada peça acompanha todas as animações. Os nomes de partes e peças seguem o idioma da interface. O guarda-roupa embutido tem dezenove looks em 43 peças, entre eles Passeio de inverno, Cozinha, Festa, Dia de escola e Dia de praia; cada peça serve em todos os corpos embutidos. Abrir o guarda-roupa de um pet com personagem embutido adiciona sozinho as roupas trazidas por um FrontEngine mais novo.

Os personagens integrados andam, escalam e fazem cada pose a partir das camadas, então roupas, peças trocadas e cores sempre ficam ajustadas.

Os pets de área de trabalho sempre desenham pela pintura comum do Qt, seja qual for a renderização de sobreposições: um pet move a janela a cada tick e, no caminho por GPU, seus quadros de animação paravam de mudar durante o movimento.

Os pets assumem posturas adequadas: o modo Trabalho os faz sentar, entrar em Descanso toca um breve clipe de adormecer e sair dele, um de despertar. Brincar, bola, buscar e pega-pega gastam um pouco de energia; abaixo de 20, um pet ocioso se senta mesmo com o descanso automático desligado e continua obedecendo a todos os comandos. Pousar após soltar ou lançar, pegar uma bola lançada e encontrar outro pet mostram breves reações de pouso, pegada e aceno sem interromper o movimento, os brinquedos ou seus comandos. Personagens de terceiros sem esses clipes usam sua animação de repouso ou sono. A higiene termina com um alongamento, e pets que se encontram toda hora acenam um para o outro no máximo uma vez por minuto.

O vínculo cresce com o afeto em quatro estágios: Recém-conhecidos, Familiar (20), Próximo (100) e Em sintonia (250). O estágio aparece no Status. Cada estágio tem sua saudação, pets próximos acenam e os em sintonia pulam de alegria; alcançar um estágio é comemorado uma única vez e nada é bloqueado ou perdido. Um pet salvo invocado de novo dá boas-vindas, e Fechar pelo menu do próprio pet acena antes de fechar a janela. Puppet agora diferencia clique e arraste como os pets em camadas: um clique cumprimenta ao soltar e só um movimento além da distância de arraste do sistema move a janela, sem recompensas.

Personalizar pet também ajusta Conversa (Desligada, Raramente, Normal, Frequente) para frases que o pet inicia sozinho e Tamanho da animação (Calmo, Normal, Animado) para o pulso de áudio e as breves reações de pouso e pegada, separados dos balões de fala e do volume. Respostas ao que você faz continuam aparecendo com a conversa desligada. Puppet aplica Conversa às falas programadas do script. Apresentações salvas antes continuam valendo e usam Normal para ambos.

A lista de interações do gerenciador também oferece os comandos de menu do pet ativo selecionado: foto, status, lembrete, chat quando houver um serviço conectado, clonar e fechar, além de cada movimento e expressão de um modelo Puppet. Assim, todo o menu de contexto pode ser usado pelo teclado.

Usar personagem integrado, na página do pet, instala em segundo plano o personagem INKSIDE escolhido com o guarda-roupa e o seleciona como origem. Iniciar cria então um pet com esse personagem: ele pode ser vestido no guarda-roupa e mantém a roupa se já usa esse personagem. Usar modelo Puppet integrado, ao lado, continua gerando a versão Rigora Puppet. O personagem é instalado primeiro, então um pet criado por um cartão aparece em um ou dois segundos; as roupas terminam de instalar em segundo plano, e o guarda-roupa acrescenta as que ainda faltarem ao abrir.

Usar modelo Puppet integrado, na página do pet, desenha em segundo plano o personagem INKSIDE escolhido como modelo Rigora .puppet: cabeça, braços, cauda e corpo com rig, dez movimentos, três expressões e um script que liga as ações do companheiro a eles. Ele é salvo em pet-assets/puppets e escolhido como fonte com seu script, então Iniciar o cria como pet Puppet.

Com vários monitores em escalas diferentes, um pet arrastado ou trazido de volta para outro monitor mantém o tamanho, fica dentro da área de trabalho desse monitor e anda por lá. As bordas de janela em monitores com escala são medidas nas mesmas coordenadas do pet, que pousa exatamente sobre as janelas.

O guarda-roupa mostra as regiões de cor declaradas pelo personagem ou roupa. Escolha região e cor ou restaure a original. Somente as camadas de máscara indicadas são tingidas; contornos e outros detalhes são preservados. As cores são exibidas antes de aplicar e salvas por identidade e conjunto, inclusive na exportação/importação. Sem regiões declaradas, os controles ficam desativados.

Se o salvamento falhar ao fechar, o pet fica aberto com o estado atual e o temporizador de nova tentativa. Fechar tudo mantém os pets que não puderam fechar; sair aguarda o salvamento antes de liberar recursos. O afeto para no limite suportado para que novas recompensas não impeçam salvar.

Saudações e pega-pega exigem dois pets visíveis em modo de brincar, sem interação ativa, com socialização permitida e sem arrasto ou pausa ao digitar. Pets indisponíveis deixam de ser alvos ou participantes. O jogo pausa com menos de dois participantes aptos e retorna quando eles ficam disponíveis. Desativar balões só oculta o texto, não as recompensas sociais.

O timer de foco coloca pets visíveis sem interação ativa em Trabalho e depois Descanso nas pausas. Parar restaura os modos anteriores, exceto mudanças manuais. Cada rodada completa dá uma vez 3 de afeto e 5 de humor aos companheiros visíveis aptos; parar antes ou ocultar não dá prêmio. Trabalho/Descanso silencia conversas espontâneas. O timer usa tempo decorrido monotônico, independente do relógio do sistema.

Ao iniciar o foco, os pets ficam no canto inferior direito da área útil da própria tela se houver espaço. Parar restaura a posição anterior apenas sem movimento ou mudança de modo manual.

Personagens em camadas podem oferecer variantes de rosto e corpo. O guarda-roupa mostra a prévia por pet; Aplicar salva a seleção e os conjuntos guardam personagem e partes. Cada variante deve cobrir todos os quadros. A arte final dos seis personagens ainda está pendente.

O menu do pet em camadas permite fotografar a aparência atual ou escolher uma pose em camadas e salvar um PNG transparente. A área de trabalho e os balões ficam de fora. Fotos Puppet usam um renderizador Rigora compatível e inicializado para uma imagem transparente fixa sem capturar a área de trabalho. A validação GL nativa segue pendente.

Nos pets em camadas escolha acariciar e mova o ponteiro de um lado para o outro. Três movimentos claros iniciam uma reação; tremores não contam. Arrastar e brincar com outros pets ficam pausados. Sair, ocultar, mudar de modo ou terminar cancela a carícia incompleta. Prêmios exigem conclusão e intervalo.

Os pets em camadas podem lançar e guardar uma bola. Arraste e solte para relançar; botão direito para guardar. O pet a devolve ao início e ganha 1 afeto com 30 segundos ativos de intervalo. Trabalho/descanso, outras ações, ocultar, pausa ao digitar ou timeout cancelam sem prêmio. Puppet também busca a bola (veja abaixo).

Pets de chão descem das janelas para buscar a bola. Pousar em janelas fica pausado durante o jogo e volta depois; o retorno é no chão perto da posição horizontal inicial.

O ponto de luz é um alvo pequeno arrastável a uma distância limitada. Pets de chão o seguem pelo chão. Solte o alvo e deixe o pet alcançá-lo para iniciar uma reação curta, premiada ao terminar com o intervalo habitual. Botão direito ou Guardar encerra. Apenas um brinquedo por pet.

Clonar usa personagem/modelo, aparência, preferências e biblioteca do pet original, mesmo que os ajustes selecionem outro recurso. O clone recebe nova identidade; mudanças não afetam o original. Clones Puppet mantêm script, parâmetros e expressões ativas.

Concluir uma sessão válida solicita celebrate e depois Descanso. Aplicar um figurino alterado solicita outfit_show. Duram dois segundos ativos, sem prêmios extras nem salvamento; ações ou modos manuais interrompem. Animações ausentes usam idle. Arte final e adaptação Puppet seguem pendentes.

Selecione uma identidade ativa e Trazer pet para movê-la à área útil do monitor escolhido. Pets ocultos reaparecem, ações incompletas e brinquedos param e os limites físicos do pet em camadas são atualizados. Aparência e valores não mudam. Inicie os inativos e reduza os grandes demais.

Scripts Puppet podem usar frontengine_actions para ligar estados a movimentos e expressões existentes. Nomes são validados antes de iniciar; animações não são adivinhadas. Ao terminar, efeitos da reação são liberados e escolhas manuais mantidas. Formato: docs/formats/puppet-companion-actions.md. Validação visual nativa pendente.

Após escolher acariciar, Puppet espera movimentos de ida e volta do ponteiro. Sair, Esc, ocultar, mudar de modo ou ficar quieto cancela o carinho incompleto. A janela não é arrastada durante o carinho. Validação nativa dos gestos pendente.

O guarda-roupa oferece seis cores rápidas para a região declarada selecionada. Pré-visualize e aplique; Cancelar mantém a aparência salva. A escolha livre e a restauração da cor original continuam disponíveis.

Os menus dos pets em camadas e Puppet oferecem quatro petiscos fictícios sem arrastar arquivos. Compartilham conclusão, limite de saciedade e espera. Alimentar encerra o carinho incompleto sem recompensa, e os brinquedos do pet em camadas são guardados.

Cada pet pode salvar um petisco favorito e outro diferente de que gosta menos. Só o humor muda após a refeição; saciedade, afeto e espera não mudam. Edições durante a refeição valem na próxima. Perfis antigos são neutros. food_like e food_dislike são opcionais; animações finais pendentes.

Vem aqui faz o pet em camadas seguir um marcador próximo arrastável. O modo chão segue o piso e os modos livres usam dois eixos. Ao chegar, cumprimenta com a espera normal. Clique direito ou Encerrar interação cancela, assim como trabalho/descanso, ocultar, alimentar ou trocar brinquedo.

A seção de identidades permite escolher e executar interações no pet ativo selecionado. Pelo teclado é possível cumprimentar, acariciar brevemente, cuidar, dar petiscos, mudar brincar/trabalhar/descansar ou cancelar. O carinho usa as regras temporizadas sem gestos do ponteiro. Pets ocultos ou inativos não são iniciados.

Mudar o idioma com o guarda-roupa aberto atualiza as opções Nenhum, Ausente e Restaurar padrões. Preserva cores, peças, nomes de conjuntos pendentes e a posição da prévia. Os nomes dos recursos mantêm o texto do autor.

Para escolher o destino pelo teclado, selecione Venha aqui no gerenciador e informe deslocamentos horizontal/vertical em pixels lógicos. Valores negativos indicam esquerda/cima. O destino fica na área próxima; o modo chão ignora o deslocamento vertical. Executar inicia a chamada e encerrar interação a cancela. Pets ocupados ou incompatíveis mantêm a interação atual.

Puppet também aceita Vem aqui pelo menu ou pelos deslocamentos de teclado do gerenciador. A janela inteira e o marcador ficam na área de trabalho. O centro chega ao destino por meio segundo antes do cumprimento compartilhado. Arrastar, cuidar, mudar modo, ocultar, redimensionar, alterar a área ou usar comandos manuais cancela. Usa a reação walk declarada; sem ela mantém o aspecto nativo. O temporizador roda apenas durante a chamada. Validação nativa GL/foco pendente.

Puppet pode perseguir um ponto de luz arrastável pelo menu. O gerenciador permite a pets em camadas e Puppet posicioná-lo pelo teclado. Soltá-lo perto por meio segundo inicia a brincadeira compartilhada de três segundos; o afeto chega apenas ao concluir, com a espera normal. Chamada e luz usam um alvo. Guardar, encerrar, cuidar, arrastar, mudar modo ou ocultar cancela.

O menu Puppet também oferece Lançar uma bola, e os gerenciadores de pets em camadas e Puppet podem lançá-la para a identidade escolhida. Física, relançar arrastando, guardar com botão direito, 1 afeto e 30 segundos de intervalo são compartilhados com os pets em camadas; a janela Puppet persegue a bola, pega e a traz de volta ao centro original sem sair da área de trabalho. Cada relançamento reinicia o tempo limite. Bola, luz e Venha cá usam um alvo: iniciar um substitui o outro. Cuidar, arrastar, mudar modo ou ocultar cancela sem prêmio. A animação própria de buscar ainda está pendente.

O seletor de modo nas configurações da casa continua disponível quando o modo Reunião selecionado manualmente oculta a faixa da área de trabalho. Desfazer e refazer têm um histórico por cômodo; se faltarem móveis ou eles não couberem mais, a disposição e o histórico são mantidos para tentar novamente. Esc cancela a decoração e o desenho de áreas. Fotos consecutivas são salvas em arquivos separados. Eventos únicos continuam registrados após saírem do histórico recente, e melhorias pagas das estações são preservadas quando um pacote de móveis é removido temporariamente. Salvamentos antigos só podem recuperar os eventos que ainda contêm.

Se o trabalho autônomo não puder começar por falta de materiais, ausência de uma estação de trabalho ou porque ela está ocupada, o cartão do morador mantém o motivo visível durante a atividade de lazer escolhida no lugar. Ao retomar o trabalho, o motivo anterior é apagado.

Se um comando na fila for recusado na execução porque as condições mudaram, o cartão do morador mantém o motivo visível durante a atividade substituta. A próxima atividade aceita apaga esse motivo.

Um comando manual de trabalho na fila também informa, ao iniciar, a falta de materiais e a ausência ou ocupação da estação de trabalho. O motivo aparece no cartão do morador; depois de resolver o problema, é possível repetir o comando.

A cena da casa e sua barra de ferramentas permanecem em linhas separadas quando a altura da lista de itens pendentes muda.

Ao concluir um trabalho, a estação exibe brevemente uma marca de conclusão, inclusive após a última unidade da tarefa. Uma estação guardada antes da exibição do evento não recebe a marca.

Mochila, Objetivos, links de itens pendentes e a navegação da barra da área de trabalho rolam a aba escolhida do lar para deixá-la visível, mesmo quando já estava selecionada. A navegação também mostra o conteúdo selecionado quando usada logo após a página da casa aparecer.

O desejo de brincar só se realiza quando aquele mascote termina de brincar. O desejo de compartilhar uma refeição vale apenas para os mascotes que comem à mesma mesa, não para espectadores ou brincadeiras em grupo. Brincadeiras interrompidas não dão recompensa; desejos e intervalos salvos são preservados.

A casa gerenciada e a de decoração livre mantêm históricos e contadores de mensagens não lidas separados durante a sessão. Ao voltar, as mensagens e seu estado de leitura são restaurados; se a troca falhar, a caixa atual é mantida. Uma casa nova começa com um histórico vazio.

A decoração livre mantém atividades, itens e progresso local sem ganhar ou gastar moedas. Preços, recompensas e avisos refletem essa regra. Ao carregar um salvamento antigo desse modo, o saldo passa a zero e os itens e o histórico de transações são preservados; o saldo da casa gerenciada não muda.

O aniversário de cada morador é celebrado uma vez a cada sete dias de jogo desde sua chegada. A mudança de dia ou a reabertura do jogo salvo não repete a recompensa de humor nem a mensagem do mesmo aniversário.

Os nomes dos moradores visíveis ficam dentro da visão da casa e da faixa da área de trabalho nas duas bordas. Nomes longos usam reticências, e o fundo do nome acompanha o texto exibido.

Os balões de atividade ficam dentro das duas bordas da faixa da área de trabalho; textos largos demais usam reticências. Os balões de moradores fora da área visível ficam ocultos. Os modos Foco e Reunião ocultam imediatamente os balões já exibidos.

A ordem de dormir continua com o descanso após o retorno à área da própria cama, mesmo com bastante energia. Parar ou receber outra ordem cancela o trajeto. Se a cama for guardada durante o caminho, o pet cochila no chão ao chegar.

Ao selecionar um morador de outra área, a visão geral da casa muda para essa área. Selecionar um morador da área atual ou limpar a seleção mantém a visualização atual da disposição.

Se o perfil do pet não puder ser salvo ao sair da casa, o morador permanece selecionado para que você possa tentar novamente quando o acesso de gravação for restabelecido. Se a entrada de um pet salvo ou novo for recusada, a seleção atual também será mantida; o novo morador só será selecionado após entrar com sucesso.

Se o perfil de um novo pet não puder ser salvo, a casa exibirá um erro e nenhum morador será adicionado. Restabeleça o acesso de gravação e tente novamente com Novo pet. Se isso ocorrer ao criar a primeira casa, a casa vazia continuará disponível e a nova tentativa não concederá o kit inicial outra vez.

Ao mudar o idioma da interface, as opções de qualidade, modo de medição, leitura de texto, formato da moldura da câmera e estilo do espectro também são atualizadas. Os valores selecionados são mantidos, e a mudança de idioma não aplica outra configuração às ferramentas.

Ao mudar o idioma da interface, as opções de ferramenta de transformação, eixo, espaço de coordenadas, projeção e tipo de luz do editor 3D também são atualizadas. Os valores selecionados, o conteúdo da cena e o histórico de desfazer permanecem iguais.

Os rótulos das subabas de script de cena e de mídia também acompanham o idioma da interface, sem mudar a aba selecionada nem recriar sua página. O conteúdo da cena e o histórico de desfazer são preservados.

Ao mudar o idioma da interface, as opções do monitor de destino e a indicação de arquivos recentes são atualizadas. Os monitores de destino, nomes e caminhos dos arquivos e valores selecionados permanecem iguais. Isso também funciona após recarregar a lista de arquivos recentes.

As indicações de duração automática e ausência de objeto pai no editor 3D acompanham o idioma da interface. A duração e as relações entre objetos permanecem iguais, inclusive após selecionar outro objeto e voltar.

Ao adicionar um personagem integrado, uma barra mostra o progresso da geração e da instalação validada do personagem e das roupas. A porcentagem indica etapas concluídas, não o tempo restante. A barra desaparece após sucesso ou falha. Fechar o guarda-roupa cancela o trabalho pendente.

As mensagens de interação aparecem acima do botão de execução, perto do foco do teclado. Em janelas estreitas, os títulos das seções e os botões de detalhes passam para outra linha. Os campos de identidade e interação mantêm uma largura mínima legível e ficam abaixo dos rótulos quando necessário. A seleção, os valores e os comandos são preservados.

Os campos de personalização expõem os rótulos visíveis pela acessibilidade do Qt. Os nomes de petiscos favoritos e rejeitados, tamanho, velocidade, volume, comportamento, conversa e amplitude da animação acompanham o idioma da interface.

Os campos de guarda-roupa e fotos expõem os rótulos visíveis pela acessibilidade do Qt, incluindo espaços de roupas, trajes salvos, pose e tempo da pose. Os nomes acompanham o idioma sem alterar o rascunho ou a foto.

A opção de pose capturada acompanha o idioma da interface e preserva a pose selecionada, seu tempo e a foto.

Se a janela da foto fechar durante a escolha do local de salvamento, o caminho retornado será ignorado. Nenhuma foto será criada e os arquivos existentes serão preservados. A janela fechada também rejeita pedidos posteriores de salvamento.

Fechar o guarda-roupa durante a escolha de uma pasta ou cor descarta o resultado. Nenhuma instalação é iniciada e a cor não muda. Pedidos posteriores de seleção do guarda-roupa fechado também são ignorados.

Se o editor de capturas for fechado durante a escolha do local de salvamento, o destino será ignorado sem criar ou sobrescrever arquivos. Fechá-lo durante a entrada de texto também descarta o texto retornado. Cancelar apenas a janela de salvamento ou de texto permite tentar novamente no editor.

Se a biblioteca de recursos for fechada durante a escolha de um arquivo ou pasta, a seleção retornada será ignorada. Fechá-la durante a confirmação de um novo vínculo também impede que essa confirmação envie alterações. Cancelar apenas o seletor ou a confirmação permite tentar novamente na biblioteca.

Se o editor de tarefas for fechado durante a escolha do calendário ou a confirmação de limpeza, a seleção retornada será ignorada e as tarefas salvas serão preservadas. Cancelar apenas o seletor ou a confirmação permite tentar novamente. Ao reabrir, o editor continua sincronizado com a lista compartilhada.

Na paleta de cores, Tab e Shift+Tab movem o foco entre a tabela e os outros controles; as setas mudam de célula. Fechar a paleta durante a escolha do caminho de exportação CSS ou JSON descarta o destino sem criar ou sobrescrever arquivos. Cancelar apenas o seletor permite tentar novamente, inclusive depois de reabrir a paleta.

Se as configurações do controle remoto forem fechadas durante a escolha do caminho de exportação do certificado público, o destino será ignorado. Essa exportação não cria certificados nem arquivos de saída e não sobrescreve arquivos existentes. Cancelar apenas o seletor de arquivos permite tentar novamente na janela de configurações aberta.

No gerenciador do Workshop, Tab e Shift+Tab alternam entre os campos, incluindo a descrição; Enter adiciona uma linha nesse campo. Fechar o gerenciador ao escolher a origem ou a prévia descarta a seleção. Fechá-lo ao inserir o nome de uma predefinição impede essa importação. Após cancelar ou reabrir o gerenciador, é possível tentar novamente. Os envios já iniciados continuam após o fechamento.

Fechar a saída da cena ao escolher a cor de fundo da câmera descarta a cor e interrompe a prévia. Cancelar apenas a seleção de cor mantém a cor atual e a prévia em execução. Reabra a saída da cena para escolher outra cor. A prévia não abre uma câmera.

Fechar a comparação de imagens durante a seleção de arquivos descarta a seleção. Reabri-la pela página Imagem cria uma nova janela de comparação. Cancelar apenas a seleção mantém as imagens atuais; um novo par as substitui após a decodificação bem-sucedida.

Em Regras, Tab sai da tabela para os outros controles; as setas alternam entre células. Fechar o editor de ação de cena durante a seleção de arquivo descarta o caminho. Fechar Regras com o editor de destino aberto impede que o resultado altere a regra. Cancelar mantém o valor anterior; reabra o editor para tentar novamente. Confirmar o destino altera o rascunho. Confirme Regras para salvá-lo.

O consentimento para processar texto reconhecido e capturas na nuvem continua separado. Fechar a janela de origem durante a confirmação descarta a resposta, sem autorizar nem repetir a solicitação. Fechar a página Ferramentas também mantém o texto anterior e não abre um resultado. Com a página aberta, Não mostra o resultado original e Sim repete a solicitação original uma vez.

No editor de texto reconhecido e na lista de predefinições de sinalização, Tab avança para o próximo controle e Shift+Tab retorna sem alterar o texto. Enter continua inserindo uma nova linha. O teclado permite acessar Copiar ou o intervalo de rotação e depois fechar ou cancelar. Cancelar a configuração de sinalização mantém os valores salvos.

Se o salvamento das configurações de sinalização falhar, a janela mostra o erro e mantém suas alterações. As configurações anteriores continuam ativas. Corrija o problema e confirme novamente, ou cancele para descartar as alterações.

O jantar com amigos ocorre quando pelo menos três moradores comem na mesma área. Refeições em áreas separadas não contam como um encontro. O evento é registrado no máximo uma vez por dia da casa, inclusive após salvar e reabrir.

A lista de predefinições de sinalização e o intervalo de rotação usam seus rótulos visíveis como nomes acessíveis. Os nomes acompanham a mudança de idioma sem alterar as configurações.

As predefinições agendadas mostram rótulos separados para hora e minuto. Os campos de predefinição, hora, minuto, tempo ocioso e origem do protetor de tela usam os rótulos visíveis como nomes acessíveis. Os nomes acompanham o idioma sem mudar os valores selecionados.

Se falhar ao salvar as configurações do protetor de tela ou das predefinições agendadas, a janela mostra o erro e mantém suas escolhas. As configurações anteriores continuam ativas. Corrija o problema e confirme novamente para tentar outra vez, ou cancele para descartar as alterações. Os nomes das origens do protetor de tela também acompanham o idioma sem mudar a origem selecionada.

Enquanto você desenha na tela, uma barra sobre o próprio desenho oferece caneta, marca-texto, borracha, cores, desfazer, limpar e terminar; arraste a borda esquerda para afastá-la. Esc também termina e Ctrl+Z desfaz. A pausa inteligente não confunde mais as camadas em tela cheia do FrontEngine com um programa em tela cheia e deixa na tela as ferramentas em uso (desenho, quadro branco, efeitos do cursor, teclas pressionadas, lupa, tela congelada, medição, seleção de área e simulação de visão de cores), então um desenho não some mais pela metade.

A simulação de visão de cores não pisca mais nem deixa suas cores se deslocarem. No Windows a camada fica fora da captura de tela e acompanha a tela a partir de uma thread em segundo plano, redesenhando só o que mudou; por isso capturas e compartilhamento de tela não a mostram. Onde isso não é possível, ela é uma imagem parada, feita ao iniciar e ao mudar uma configuração.

Cada seção da página Ferramentas começa dizendo para que ela serve. Medir, Ler texto e Gravar área também explicam cada passo, conforme o modo, a ação ou o formato escolhido. A camada em tela cheia que elas abrem diz o que fazer e Esc a fecha. Medir agora recebe os cliques no Windows, a régua conta pixels reais em qualquer escala de exibição, e Ler texto guarda separadamente o idioma da tradução e a sua pergunta.

A página Cena traz iniciar e parar a cena no rodapé de cada aba. No editor 3D a vista fica sobre um fundo escuro com grade, então dá para ver uma cena vazia e a direção do olhar; a grade nunca aparece na área de trabalho nem na saída. Uma cena vazia sugere adicionar um objeto 3D.

A janela se recolhe. O botão no topo da barra lateral, ou Ctrl+B, a reduz a uma coluna de ícones; uma janela estreita a recolhe sozinha e a abre de novo ao alargar. Cada seção se recolhe pelo título, e páginas com várias seções têm um botão para recolher ou abrir todas; as duas escolhas são lembradas. Numa janela baixa, o cabeçalho dispensa o subtítulo. A ponta direita da barra de menus diz quantas sobreposições há na tela e permite ocultar, mostrar ou fechar todas; no macOS, que mostra os menus por conta própria, isso fica sob a página. As linhas da barra lateral dividem a altura da janela, então todas as páginas ficam à vista sem rolar, exceto numa janela muito baixa, e o FrontEngine reabre na página em que você o deixou. A imagem atrás da janela é o seu papel de parede, lido neste computador e desfocado; desative em *Configurações → Tema*.

Identidades → Excluir identidade esquece para sempre um pet salvo, após confirmação; se estiver na tela ou morando na casa, guarde-o ou mude-o antes. Um pet volta da área de trabalho para a casa com o afeto que ganhou. “Acalmar ao digitar” faz parte das predefinições, e um personagem incluído escolhido para um pet não veste mais outro.

Uma pasta de papéis de parede pode conter imagens, GIF ou WebP animados e vídeos (MP4, WebM, AVI): os vídeos se repetem sem som, pausam quando ocultos, e um arquivo que não pode ser mostrado é pulado.

Câmera → Atualizar lista as câmeras conectadas depois que a página foi aberta. A régua e o transferidor aparecem em gravações e no compartilhamento de tela; só o conta-gotas fica fora da captura.

Um user_setting.json danificado não impede mais o início: o FrontEngine usa os padrões e mantém o arquivo antigo ao lado como user_setting.damaged-<hora>.json. As configurações exportadas não incluem o histórico da área de transferência, e notas, pets e posição da janela importados sobrevivem ao reinício pedido. Uma predefinição importada nunca substitui a sua: recebe um número. Os nomes aceitam qualquer idioma.
