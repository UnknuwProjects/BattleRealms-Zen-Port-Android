[![English](https://flagcdn.com/w20/gb.png) English](../README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md)

# Idiomas do Battle Realms

Todos os textos visíveis do port Android, um arquivo por idioma: [`pt/strings.txt`](../pt/strings.txt) guarda o launcher e o painel, o texto do jogo e as legendas dos diálogos. Se este idioma soa estranho no port, é esse arquivo que se corrige. [`index.txt`](../index.txt) lista os idiomas e o que cada um cobre.

**[Abrir o arquivo de texto em português](../pt/strings.txt)**

Aqui não há recursos do jogo. Não há áudio, imagem nem arquivo original do jogo nesta pasta — só texto traduzido. O inglês é o padrão e a fonte do texto do launcher e do painel. O texto original em inglês do jogo e das legendas não é publicado aqui; fica na sua própria cópia do jogo, então o pack indonésio é a referência de estrutura e rótulos dessa área, para traduzir contra a sua cópia.

## Cobertura

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

Um conjunto completo tem 7.240 textos: 917 do launcher e do painel, 4.206 do jogo e 2.117 linhas de legendas. “Neste pack” conta o texto traduzido guardado aqui. “Visível no jogo” conta tudo o que o jogador vê: quando um pack ainda não tem texto próprio do jogo ou das legendas, o port mostra o texto original dos arquivos do jogo do próprio jogador — o texto existe, só não é uma tradução guardada neste pack.

| Idioma | Launcher e painel | Texto do jogo | Legendas | Neste pack | Visível no jogo |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](../README.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) | 917 | 4.206 | 2.117 | 7.240 | 7.240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 | 3.034 | 7.240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 | 3.034 | 7.240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 | 3.034 | 7.240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md) | 917 | 4.206 · dos arquivos do jogo | 2.117 · dos arquivos do jogo | 917 | 7.240 |

## Como corrigir uma tradução

Não precisa programar — o trabalho todo é editar texto num arquivo.

1. Abra [`pt/strings.txt`](../pt/strings.txt).
2. Clique no ícone do lápis para editar aqui mesmo no GitHub.
3. Encontre a linha e mude só o texto depois do sinal `=`:

   ```ini
   send_log_now = Enviar log agora
   ```

   A palavra antes de `=` (`send_log_now`) é um rótulo que o port procura. Nunca mude, e nunca apague uma linha.
4. Algumas linhas têm códigos como `%s` ou `%d`. O port troca-os por um nome ou número enquanto o jogo roda, então mantenha-os como estão e traduza só as palavras em volta:

   ```ini
   cheat_s_on = Cheat: %s ligado
   ```
5. Quando terminar, desça, escreva uma linha curta sobre a sua mudança e escolha **Propose changes**, depois **Create pull request**. A sua edição chega para revisão; ao ser incorporada entra na próxima versão e o seu nome vai para a lista de contribuidores abaixo.

É só isso. Um verificador automático roda no seu pull request e aponta a linha exata se um rótulo ou código `%s` mudar por acidente.

## Formato do pack

Este pack (`pt/strings.txt`) começa assim:

```ini
[language]
code = pt
name = Portuguese
ui = complete
game = fallback-stock
subtitle = complete

[ui]
send_log_now = Enviar log agora
[game]
!untranslated fallback=stock-game
[subtitle:Dragon_Dialogue/Arah]
e0000@210:0 = Então, nossos caminhos se cruzam de novo.
```

- `[ui]` — launcher, painel e configurações. O inglês é a fonte; cada idioma traz os mesmos rótulos na mesma ordem.
- `[game:<file>]` e `[subtitle:<folder>/<file>]` — texto do jogo e legendas dos diálogos. O rótulo traz a entrada que o texto substitui (`e0001@1:0`); nunca mude.
- Um idioma sem texto próprio do jogo ou das legendas diz isso claramente com o marcador `!untranslated`. O port mostra então o texto original dos arquivos do jogo do jogador. Traduzir essa área é trocar o marcador pelas seções do pack indonésio, traduzidas contra a sua cópia, e marcá-la `complete` em `[language]` e `index.txt`.

Edite só o texto depois de ` = `. Mantenha marcadores como `%s`, `%d` e `%1$s` como estão. Escapes: `\\` para barra invertida, `\n` para quebra de linha, `\t`, `\r` e `\s` para espaço na borda do texto. Rótulos curtos devem continuar curtos — um botão com o dobro do comprimento do inglês não cabe na tela do celular.

## Adicionar um idioma

Copie a pasta `en/` e renomeie a cópia com o código do seu idioma (por exemplo `ja/` para japonês). Na cópia, defina `code` e `name` na seção `[language]` no topo e traduza o texto depois de cada `=` em `[ui]`. Os marcadores `[game]` e `[subtitle]` podem ficar — o port mostra o texto dos arquivos do jogo do jogador até alguém traduzir essa área também. Adicione uma linha do seu idioma ao `index.txt` e abra um pull request, um idioma por pedido. Um idioma novo do launcher também precisa de item de menu, que adicionamos ao incorporar a tradução.

[`glossary.md`](../glossary.md) lista os termos que devem ficar como estão, e [`tools/validate.py`](../tools/validate.py) é o verificador que o CI roda em cada pull request.

## Contribuidores

Tradutores são creditados aqui e nas notas da versão.

- Texto do jogo e legendas em indonésio, tcheco, filipino e português, e texto do launcher em 13 idiomas: UnknuwProjects
