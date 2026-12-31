# Xerador da web

As páxinas HTML da raíz xéranse desde aquí. Para cambiar un texto, unha páxina ou un debuxo, edita estes ficheiros, non o HTML.

- `montar.py`: textos en galego e castelán, metadatos, cabeceira, pé e as 48 páxinas.
- `escenas.py`: as escenas de cada páxina.
- `libro.py`: o que comparten os contos: o reparto (a nena, a gaivota, o cangrexo, o polbo, as baleas), a caixa, a porta e a maqueta do libro.
- `conto.py`: «A caixa que petou na porta de Miudiños», textos e láminas. Sae en `conto.html` e `conto-es.html`.
- `conto2.py`: «A mesa que non paraba de medrar», textos e láminas. Sae en `conto2.html` e `conto2-es.html`.
- `conto3.py`: «A peza que non tiña oco», textos e láminas. Sae en `conto3.html` e `conto3-es.html`.
- `conto4.py`: «O foguete que deitou os planetas», textos e láminas. Sae en `conto4.html` e `conto4-es.html`.
- `conto5.py`: «A escavadora que falaba baixiño», textos e láminas. Sae en `conto5.html` e `conto5-es.html`.
- `conto6.py` a `conto15.py`: «O dinosauro que non cabía no conto», «O tapón que sostiña o mar», «O caracol que gañou a carreira», «A nube que tragou un trono», «A semente que medrou ao revés», «A nota que escapou da canción», «O calcetín que marchou de vacacións», «A sombra que non quixo erguerse», «O tesouro que quería que o atopasen», «O robot que aprendeu a dicir non». Teñen voz todos menos o tapón, o caracol e a sombra, que aínda non se gravaron.
- `pezas.py`: a biblioteca de ilustración (personaxes, mobles, faro, gaivota…).
- `fragmentos/`: a casa, o cabo e a caixa da portada; `costa.json`, a costa do cuarto conto (Natural Earth, dominio público).
- `compartir.py`: as imaxes que se ven ao compartir unha ligazón: a da casa e a portada de cada conto.

```sh
python3 xerador/montar.py      # escribe as páxinas e o sitemap
node --test tests/site.test.js # comproba ligazóns, idiomas, prezos e metadatos
```

Só precisa Python 3.11 ou posterior; non hai dependencias. Os estilos e as interaccións están en `miudinos.css` e `miudinos.js`. Se cambian, tamén os dos contos, sobe o número `V` en `montar.py` para que os navegadores non usen a versión gardada.

## Os contos

Os quince contos usan o mesmo libro. `libro.js` e `libro.css` pasan as páxinas, encadran as láminas, miden a franxa e atenden o dedo, o botón e o teclado. Cada conto só trae o seu: `conto.js` e `conto.css`, `conto2.js` e `conto2.css`, `conto3.js` e `conto3.css`, `conto4.js` e `conto4.css`, `conto5.js` e `conto5.css`. As funcións que pode ter unha escena están explicadas ao comezo de `libro.js`.

Ao rematar, cada conto convida ao seguinte e o último volve ao primeiro: a orde é a de `CONTOS` en `montar.py`.

No terceiro conto, a forma de cada peza está nun só sitio, `FORMAS` en `conto3.py`. Dela saen a peza, o oco da caixa, o raio de lúa e o cóbado de Nube no que encaixa. Se cambias unha, cambian todas, e a veta da madeira segue casando. Alí tamén están as poses e as caras de cada estado; `conto3.js` só leva a uns e outros dunha á seguinte.

No cuarto conto:

- A lámpada e o foguete son a mesma función, `foguete`. Se cambia unha, cambian en todas as páxinas.
- Os planetas son os do móbil que colga enriba da cama. A orde, o tamaño e a cor están en `PLANETAS`. O móbil está á vista desde a primeira páxina; ningún texto nin descrición o nomea ata que se apaga a luz.
- Todo se vai apagando: cada páxina ten o papel un pouco máis escuro, e a cabeceira e a barra de abaixo van detrás. As cores están ao comezo de `conto4.css`; as probas miran que o texto se siga lendo.
- No achegamento á Terra (`l9`), cada treito está debuxado no seu tamaño arredor da mesma luz, que é Cee. A costa é a de verdade: `costa.json` ten máis puntos canto máis preto. `conto4.js` só di canto medra cada treito.
- A penúltima páxina colle o cuarto da primeira (`#cuarto-4`), para que non pese o dobre.

No quinto conto:

- O brazo da escavadora son tres pezas articuladas. `alcanza`, en `conto5.py`, di que ángulos fan falta para que a pa chegue a un punto; `conto5.js` fai as mesmas contas para que se poida cavar co dedo. As medidas van na lámina, en `data-cava`.
- O ruído é cálido e a calma, fría: as cores de cada páxina están ao comezo de `conto5.css`.
- Nas páxinas de tocar as máquinas (`silencio` e `crac`), `data-maquina` di que frase lle toca a cada unha, na orde de `ATOPADOS`. Pódense tocar en calquera orde.
- A casa que constrúen é a da portada do primeiro conto, coa súa porta amarela e o seu 57. Por iso este leva a aquel.
- En castelán non se di «se calló»: en voz alta soa coma «se cayó».

`contos.html` é a estantería para escollelos. Cada libro leva a súa portada en `images/<conto>-portada.jpg` (600×800, o debuxo da portada sen letras).

Para engadir outro conto fan falta:

1. `xerador/conto16.py`, cun `CONTO` coma o de `conto6.py`: título, páxinas, láminas, marcador e miniaturas.
2. `conto16.js`, cunha escena por páxina, e `conto16.css`, coas cores e o movemento.
3. Nada en `montar.py`: desde o sexto, colle de `CONTO` as claves `meta`, `compartir` e `cor`. Se non hai carpeta en `voz/`, o conto non ofrece a voz.
4. As súas imaxes para compartir, a portada da estantería e a súa parte en `tests/site.test.js`.

Sen JavaScript, os contos lense enteiros en vertical. Por iso cada páxina nace xa rematada no HTML e é `libro.js` quen a leva ao comezo.

## A voz de Inés

`voz.js` le os contos en voz alta, só se alguén o pide: co botón da portada ou co altofalante de cada páxina. As gravacións están en `voz/<conto>-<lingua>/`: `3a.mp3` é o texto da páxina 3, `3b.mp3` a frase de despois do xesto e `7c2.mp3` o segundo achado da 7. `voz/textos.json` garda o que se leu; se cambia un texto e non a súa gravación, as probas avisan.

Son lecturas feitas con ElevenLabs a partir da voz de Inés. A portada leva o crédito «Voz de Inés».

Para gravar de novo, desde unha carpeta de traballo con `ffmpeg` e `faster-whisper`:

1. `frases.py <web>`: saca as frases das páxinas.
2. En ElevenLabs, a lectura enteira dun tirón, con `[long pause]` entre frase e frase. Gárdase en `bruto/<conto>-<lingua>-1.mp3`.
3. `escoita.py <conto>-<lingua> bruto/….mp3`: di se leu cada palabra e onde empeza cada frase.
4. `corta.py`: córtaa en frases, co volume parello. Se o recoñecedor non oe un ruído ao comezo dunha frase, o corte fíxase en `CORTES`.

Os tres están en `xerador/voz/`.

## Ramas

- `main`: o que se publica. GitHub Pages sérvea en https://ariosma.github.io/miudinos-web/
- `develop`: integración.
- `feature/*`: un cambio por rama, desde `develop` e de volta a `develop`.
- `sync/dinahosting-*`: copia do que había no servidor nesa data.
