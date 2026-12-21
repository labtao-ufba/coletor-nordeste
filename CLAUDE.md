# Coletor Nordeste

Arquivo automático, a cada 3 h, das previsões abertas de nível do mar, correntes, ondas, temperatura da superfície do mar, vento e pressão em 13 pontos da costa do Nordeste (Fortaleza a Ilhéus). Não tem página. É a base do **Artigo 1**: validação e incerteza dos produtos globais contra tábuas de maré da DHN/Marinha e marégrafos oficiais.

## Arquivos

- `scripts/estacoes.json`: estações (id, nome, UF, lat, lon, tipo de costa). Aratu é estação de controle, abaixo da resolução do modelo.
- `scripts/coletar.py`: chama a API marinha (`cell_selection=sea`) e a de previsão em UTC, com 2 dias passados e 10 de previsão (3 até 21/12/2026) e os metadados da rodada em `rodadas`, e grava a resposta **bruta e sem alterações** em `data/AAAA/MM/AAAA-MM-DDTHHMMZ.json.gz`.
- `scripts/ler.py <id>`: monta CSV de nível do mar de uma estação, mantendo para cada hora a coleta mais recente.
- `.github/workflows/coletar.yml`: cron "41 */3 * * *".

## Regras do arquivo de dados

- Nunca reprocesse, renomeie, apague nem comprima de novo arquivos em `data/`. Análises leem o arquivo e escrevem os resultados em outra pasta (por exemplo `analise/`), com o código que os gerou.
- Acrescentar estação: só ao fim de `estacoes.json`, sem mudar ids nem coordenadas das existentes (a série de cada estação precisa ser contínua). Registre a data da mudança no README.
- As velocidades de corrente vêm em km/h na resposta bruta (confira `hourly_units`). A célula usada pelo modelo vem em `latitude`/`longitude` de cada resposta: calcule a distância até a estação e trate-a como fonte de incerteza (em Recife a célula fica a ~17 km mar adentro).
- Métricas previstas: análise harmônica (UTide), erro de amplitude e fase por constituinte (M2, S2, N2, K1, O1), viés, RMSE, erro por horizonte de previsão, orçamento de incerteza no estilo do GUM.
- Ainda sem DOI: fazer release e ativar o Zenodo quando houver ~90 dias de série (previsto para mar/2027).

## Regras comuns (programa Costa em Movimento, LAB.TAO / ICTI-UFBA)

- Responda e escreva em português do Brasil. Coordenador: Prof. André Luis Sousa Sena (ORCID 0000-0001-8370-9987).
- O que se mostra é **previsão de modelo numérico, não medição**. Nunca chame de "ao vivo" ou "tempo real". O aviso "Previsão de modelos numéricos, não medição em tempo real. Não use para navegação." fica sempre visível na página.
- Acessibilidade: o coordenador é daltônico. Toda informação visual precisa estar codificada por forma, padrão, posição, textura ou rótulo, nunca só pela cor. Hoje: correntes em traço contínuo, vento em trilha pontilhada; setas, ▲/▼/◆ e rótulos de texto.
- Um robô (labtao-bot) faz commit em `data/` a cada 3 h. Antes de dar push, rode `git pull --rebase`. Não edite à mão nada dentro de `data/` e não apague arquivos de `data/arquivo/`: é a série histórica usada nos artigos de validação.
- O workflow precisa manter `permissions: contents: write`, porque a organização bloqueia a escrita padrão.
- Fontes via Open-Meteo (uso não comercial; dados CC BY 4.0): nível do mar e correntes Météo-France SMOC / Copernicus Marine (~0,08°), ondas MFWAM, vento e pressão ECMWF/NOAA/DWD. Mantenha os créditos das fontes e "Página produzida com apoio do Claude (Anthropic), sob supervisão do LAB.TAO".
- Código sob Apache-2.0. Os logos do LAB.TAO e da UFBA (`img/`) ficam fora da licença e não devem ser alterados nem recoloridos. O símbolo atual do LAB.TAO é o olho/íris sobre ondas.
- Mudança visível ao público (texto, título, recorte do mapa, nova versão, release) precisa de confirmação do coordenador antes do push. Release no GitHub gera nova versão no Zenodo automaticamente.
- Sem dependências pesadas: a página é HTML/JS estático em GitHub Pages (branch `main`, raiz); scripts em Python só com a biblioteca padrão.
