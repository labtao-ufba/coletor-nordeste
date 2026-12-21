# Coletor Nordeste

Arquivo automático, a cada 3 horas, das previsões abertas de **maré (nível do mar), correntes, ondas, temperatura da superfície do mar, vento e pressão** para 13 pontos da costa do Nordeste, de Fortaleza a Ilhéus. LAB.TAO / ICTI-UFBA.

O objetivo é científico. A série serve para medir o erro e a incerteza desses produtos globais, comparando-os com as tábuas de maré da Marinha (DHN) e com marégrafos oficiais. Métricas: erro de amplitude e fase por constituinte harmônica, viés, RMSE e erro em função do horizonte de previsão. Não há página nem mapa; os painéis de divulgação ficam em [BTS em movimento](https://labtao-ufba.github.io/bts-ao-vivo/) e [Costa em Movimento](https://labtao-ufba.github.io/costa-em-movimento-pb/).

## Estações

Definidas em `scripts/estacoes.json`: Fortaleza, Pecém, Areia Branca, Natal, Cabedelo, Recife, Suape, Maceió, Aracaju, Barra dos Coqueiros, Salvador, Aratu e Ilhéus. Os pontos ficam junto a portos com previsão de maré oficial e cobrem morfologias diferentes: costa aberta, estuário, recife, baía semifechada. Aratu fica dentro da Baía de Todos os Santos, abaixo da resolução dos modelos globais, e serve de controle para mostrar onde eles deixam de representar a água.

A API escolhe a célula de mar mais próxima de cada ponto (`cell_selection=sea`). A latitude e a longitude da célula usada vêm gravadas na resposta, para calcular a distância até a estação de referência.

## Arquivo

`data/AAAA/MM/AAAA-MM-DDTHHMMZ.json.gz`, uma coleta por arquivo, com a resposta bruta da API sem alterações. Tempo em UTC. Cada coleta traz os 2 dias anteriores e a previsão de 10 dias (contando o dia da coleta), o que permite estudar o erro por horizonte de previsão. O campo `rodadas` guarda os metadados da última rodada de cada modelo marinho: `last_run_initialisation_time` é a hora de referência da rodada, em segundos Unix (UTC).

### Mudanças na coleta

- **21/12/2026:** a previsão passou de 3 para 10 dias e o campo `rodadas` foi acrescentado. As coletas anteriores não mudaram: têm 3 dias e não têm esse campo. Para saber o alcance de cada arquivo, leia `parametros.forecast_days`.

Exemplo de leitura: `python scripts/ler.py cabedelo > cabedelo.csv`

## Fontes

Dados: [Open-Meteo](https://open-meteo.com/) (CC BY 4.0, uso não comercial). Mar: Copernicus Marine Service, Météo-France SMOC e MFWAM. Atmosfera: modelos ECMWF, NOAA NCEP e DWD via Open-Meteo.

## Licença

Código sob Apache-2.0 (arquivo `LICENSE`). Os dados arquivados seguem a licença das fontes (CC BY 4.0, Open-Meteo e Copernicus).

Autor: André Luis Sousa Sena, LAB.TAO / ICTI-UFBA, ORCID [0000-0001-8370-9987](https://orcid.org/0000-0001-8370-9987).
