# Mega Drive Save Hacks

Patches **IPS** de save (SRAM) e idioma para jogos de Mega Drive / Genesis, por **Saddan_Nazik**.

> Este repositório **não contém ROMs nem jogos**. Você precisa da sua própria ROM original, e cada patch indica qual versão usar.

## Patches

| Jogo | Pasta | O que adiciona | ROM base |
|---|---|---|---|
| Sonic the Hedgehog 1 | [`sonic-1`](sonic-1/) | Save automático, tela SAVE DATA, rejogar fases liberadas | Sonic 1 REV 01 (512 KB) |
| Sonic the Hedgehog 2 | [`sonic-2`](sonic-2/) | Save, CONTINUE, tela SAVE DATA, idioma English/Português | Sonic 2 (World) Rev 01, `.bin`, CRC32 `1E9A2E0D` |
| Comix Zone | [`comix-zone`](comix-zone/) | Save por fase, menu em português, HP Extra e Vida Extra | Comix Zone (BR), CRC32 `CB152165` |
| Aladdin | [`aladdin`](aladdin/) | Save, CONTINUE, idioma EUA / PT-BR, tradução completa | Disney's Aladdin (Mega Drive, 2 MB) |
| Streets of Rage | [`streets-of-rage-1`](streets-of-rage-1/) | Save de 3 slots, idioma English / Português | Rev 0 (`MK 00001019-00`) ou Rev 1 (`MK 00001019-01`) |

Cada pasta tem o arquivo `.ips` e um texto **LEIA-ME** com todos os detalhes, controles e códigos.

## Como aplicar um patch

1. Pegue a **ROM original** certa para o patch (veja a tabela e o LEIA-ME da pasta).
2. Aplique o `.ips` na ROM **limpa**, nunca em uma ROM já modificada. Você pode usar o
   [Aplicador de IPS](ferramentas/aplicador-ips/) deste repositório, o Lunar IPS ou o Floating IPS.
3. Abra a ROM nova em um emulador com **SRAM (save de bateria) ativada**. Os patches foram testados principalmente no BizHawk, PicoDrive e BlastEm.

## Ferramentas

- [`ferramentas/aplicador-ips`](ferramentas/aplicador-ips/): programa para Windows com janela simples que aplica o IPS e cria uma ROM nova, sem alterar a original. Inclui o código-fonte em Python e o script para gerar o `.exe`.

## Créditos

- Hacks, ideias, design das telas e testes: **Saddan_Nazik**
- Programação em assembly 68000 e ferramentas: desenvolvido com apoio do Claude (Anthropic)
- Jogos originais: SEGA e seus respectivos desenvolvedores

Projetos de fã, sem fins lucrativos e sem afiliação com a SEGA, a Disney ou outras empresas citadas. Sonic the Hedgehog, Streets of Rage, Comix Zone e Aladdin são marcas de seus respectivos donos.
