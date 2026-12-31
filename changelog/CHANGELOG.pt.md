# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- "Reportar bug" agora inclui uma captura da tela do jogo no log, para ver e corrigir problemas visuais com mais facilidade. A imagem viaja só com o log e nunca é salva na sua galeria.
- Relatórios falsos de travamento corrigidos: sair normalmente, reiniciar ou abrir e fechar o launcher não conta mais como travamento. O envio automático do log agora só acontece depois de um fechamento forçado real.

## 1.0.8

- Novo Spawn aleatório no painel Sistema: os pontos iniciais ficam ocultos e as posições são embaralhadas no início da partida. Aliados ficam perto um do outro e, no multiplayer, o dono da sala controla enquanto os convidados seguem automaticamente.
- As posições iniciais no multiplayer agora ficam sincronizadas para todos, incluindo jogadores que entram numa sala manualmente. Pontos de spawn, cores dos jogadores e equipas coincidem em todos os dispositivos, com indicador de sincronização no lobby.
- Busca de salas reparada: salas no Server SEA voltam a ser encontradas de forma fiável, e pedidos de amizade mostram um distintivo vermelho na bolha de chat até aceitares ou recusares.
- Reportar bug agora pode enviar o teu log diretamente ao programador com uma nota curta. O envio automático após um crash é opcional e desligado por omissão, e partilhar o ficheiro de log continua a guardar um zip com o log atual e o anterior em Download.

## 1.0.7

- Novo editor de Ajuste em Ferramentas: alcance, dano, HP, velocidade e custo de 140 unidades e edifícios, até 10x, com valores originais e resultantes, busca, filtros de clã e perfis com nome. Apenas um jogador.
- O multijogador sempre usa estatísticas padrão. Entrar no multijogador com o Ajuste ativo reinicia uma vez com uma explicação clara; seu perfil volta a ficar ativo depois de fechar e reabrir o app.
- Carregamento mais rápido: cada variante de estatísticas tem seu próprio cache, trocar entre padrão, Balance e Ajuste não reconstrói mais tudo.
- Lista de amigos corrigida: a rolagem não pula mais para cima, e um amigo que trocou a foto de perfil não aparece mais duas vezes.
- A seleção de unidade com toque duplo é mais segura com população alta, e todas as telas seguem agora a orientação do lançador.

## 1.0.6

- «Assistir IA contra IA» está completo. Como funciona: ative «Assistir IA contra IA» no painel Sistema antes da escaramuça, escolha uma IA para o slot 1 como nos outros slots e inicie a partida. A névoa abre automaticamente e você só assiste; a câmera, o mapa e o Stats continuam funcionando. Os bônus Insane e Very Hard ficam desligados, para uma partida justa.
- Novo cartão Stats IA: toque no ícone Stats para ver ao vivo arroz, água, unidades e edifícios, mais todas as 14 estatísticas da partida de cada IA. IAs derrotadas ficam riscadas, a IA selecionada se destaca e o menu de pausa fica dentro do cartão. A partida continua enquanto ele está aberto.
- As notificações agora cobrem todas as IAs, com o nome da IA e a cor do slot. A linha padrão sem nome fica oculta.
- Mapa de espectador quadrado como o original: arraste, redimensione, oculte e toque para mover a câmera. O HUD inferior fica oculto enquanto você assiste; o medidor de FPS permanece.
- Câmera Mixed corrigida: belisque para zoom plano, deslize dois dedos para cima para inclinar em 3D e para baixo para voltar ao normal. Os modos de câmera agora são 3D, Normal e Mixed.
- Textos do painel e do launcher organizados nos 13 idiomas. O Server SEA agora mostra quantos jogadores estão conectados.

## 1.0.5

- Download da Steam corrigido: o manifesto certo de setembro agora é verificado primeiro, e a mensagem de erro diz honestamente quando nenhuma versão compatível foi encontrada na Steam em vez de afirmar que um download falhou.
- Corrigido o congelamento do lobby multijogador por vários segundos ao entrar numa sala; os pontos de partida permanecem visíveis durante o carregamento.
- Os rótulos de menus e painéis agora quebram de linha em vez de serem cortados, incluindo os controles de trapaça.
- Novo interruptor “Assistir IA contra IA” no painel Sistema: em Escaramuça, o espaço 1 pode ser entregue à IA e você só assiste. Os bônus de recursos Insane/Very Hard ficam desligados ao assistir, para uma partida justa.

## 1.0.4

- Download from Steam (Experimental): adicionados manifestos candidatos de setembro–outubro para os proprietários obterem a build compatível. Cada candidato é verificado pelo tamanho e hash exatos do exe antes do download completo.

## 1.0.3

- Starting Point Selection: toque nos pontos na prévia do mapa para escolher pontos de surgimento para você, aliados, IA e espaços multijogador. As cores seguem a cor e a equipe escolhidas, e Aliados próximos coloca aliados no ponto mais próximo.
- Role listas de mapas, menus e suspensos arrastando o texto — a barra de rolagem e as setas continuam funcionando.
- Alternância Balance em Ferramentas > Mod: toque na linha para ver todas as mudanças de unidades, a pílula liga/desliga (reinício necessário).
- As cores do lobby mostram salas de amigos, acessíveis, quase cheias e cheias num relance.
- Download from Steam (Experimental) agora verifica manifestos antigos pela build compatível antes de baixar, e erros da Steam vão no log de relatório.
- Gerenciar mods abre o menu de mods direto, o carrossel tem 15 capturas e o log agora é logs/battlerealms.log.

## 1.0.2

- Download da Steam (Experimental): inicia sessão com a tua própria conta Steam (QR ou palavra-passe + Steam Guard) para descarregar a tua cópia, com progresso, cancelar/retomar e verificação de versão. A palavra-passe nunca é guardada nem enviada para o nosso servidor; lembrar a conta guarda apenas um token cifrado no dispositivo.
- Chat global e de amigos: toca numa mensagem para a traduzir para o idioma do launcher e define o tamanho da fonte do chat (Pequeno / Normal / Grande).
- Perfil: escolhe o teu Clan e ele sincroniza com o avatar e a lista online; mudar de Clan já não substitui uma foto de perfil personalizada.
- As bolhas de resposta agora cabem na gaveta de chat e na janela livre sem serem cortadas.
- O Server SEA está ligado por predefinição numa instalação nova; se o tinhas desligado, continua desligado.
- A janela de atualização agora mostra as novidades no teu idioma, com ligação para o registo de alterações completo.

## 1.0.1

- Seletor de pasta corrigido no Android 10: as pastas de armazenamento voltam a ser visíveis e saves/logs podem ser escritos na pasta do jogo.

## 1.0.0

- Primeira versão pública para Android 7 e posterior. Traz a tua própria pasta Battle Realms: Zen Edition — sem ficheiros do jogo incluídos. Seletor manual de pasta, além de deteção no armazenamento interno e Download.
- Campanha, escaramuça e multijogador, incluindo dificuldades de IA Very Hard e Insane.
- Jogo online no Server SEA, com modos LAN e Server SEA + LAN, convites de amigos para a tua sala e estado de ocupação das salas.
- Chat global e DMs de amigos: texto, imagens, notas de voz, emoji, respostas, menções, reações, denunciar e bloquear.
- Perfis de jogador: nickname, avatar do clã ou foto personalizada, bio, estado de presença, lista online e estado da partida em direto com tempo decorrido.
- Controlos táteis e atalhos personalizáveis, cursor trackpad com deslocamento exatamente na borda do ecrã, correr com um toque e botões HP/UI.
- Launcher e painel no jogo: definições gráficas, escala de renderização, paleta de cores, medidor e gráfico de FPS, ping e indicador de bateria.
- Escolha de renderizador (ANGLE sobre Vulkan, Mesa Zink, GLES do sistema Android) e downloads opcionais de drivers GPU adequados ao dispositivo.
- 13 idiomas, intro da fonte oficial e entrada direta no jogo.
- Gestor de mods para importar mods e mapas, pausa offline a partir do painel/chat e logs para relatórios de erros.
- Cheats opcionais para um jogador após acordo por sessão; bloqueados no multijogador.
