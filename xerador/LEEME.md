# Xerador da web

As páxinas HTML da raíz xéranse desde aquí. Para cambiar un texto, unha páxina ou un debuxo, edita estes ficheiros, non o HTML.

- `montar.py`: textos en galego e castelán, metadatos, cabeceira, pé e as 22 páxinas.
- `escenas.py`: as escenas de cada páxina.
- `libro.py`: o que comparten os contos: o reparto (a nena, a gaivota, o cangrexo, o polbo, as baleas), a caixa, a porta e a maqueta do libro.
- `conto.py`: «A caixa que petou na porta de Miudiños», textos e láminas. Sae en `conto.html` e `conto-es.html`.
- `conto2.py`: «A mesa que non paraba de medrar», textos e láminas. Sae en `conto2.html` e `conto2-es.html`.
- `conto3.py`: «A peza que non tiña oco», textos e láminas. Sae en `conto3.html` e `conto3-es.html`.
- `pezas.py`: a biblioteca de ilustración (personaxes, mobles, faro, gaivota…).
- `fragmentos/`: a casa, o cabo e a caixa da portada.
- `compartir.py`: as imaxes que se ven ao compartir unha ligazón: a da casa e a portada de cada conto.

```sh
python3 xerador/montar.py      # escribe as páxinas e o sitemap
node --test tests/site.test.js # comproba ligazóns, idiomas, prezos e metadatos
```

Só precisa Python 3.11 ou posterior; non hai dependencias. Os estilos e as interaccións están en `miudinos.css` e `miudinos.js`. Se cambian, tamén os dos contos, sobe o número `V` en `montar.py` para que os navegadores non usen a versión gardada.

## Os contos

Os tres contos usan o mesmo libro. `libro.js` e `libro.css` pasan as páxinas, encadran as láminas, miden a franxa e atenden o dedo, o botón e o teclado. Cada conto só trae o seu: `conto.js` e `conto.css`, `conto2.js` e `conto2.css`, `conto3.js` e `conto3.css`. As funcións que pode ter unha escena están explicadas ao comezo de `libro.js`.

Ao rematar, cada conto convida ao seguinte e o último volve ao primeiro: a orde é a de `CONTOS` en `montar.py`.

No terceiro conto, a forma de cada peza está nun só sitio, `FORMAS` en `conto3.py`. Dela saen a peza, o oco da caixa, o raio de lúa e o cóbado de Nube no que encaixa. Se cambias unha, cambian todas, e a veta da madeira segue casando. Alí tamén están as poses e as caras de cada estado; `conto3.js` só leva a uns e outros dunha á seguinte.

Para engadir outro conto fan falta:

1. `xerador/conto4.py`, cun `CONTO` coma o de `conto3.py`: título, páxinas, láminas, marcador e miniaturas.
2. `conto4.js`, cunha escena por páxina, e `conto4.css`, coas cores e o movemento.
3. A súa entrada en `FICH`, `META`, `CONTOS`, `COMPARTIR`, `COR` e `PORTAS` de `montar.py`.
4. As súas imaxes para compartir e a súa parte en `tests/site.test.js`.

Sen JavaScript, os contos lense enteiros en vertical. Por iso cada páxina nace xa rematada no HTML e é `libro.js` quen a leva ao comezo.

## A voz de Inés

`voz.js` le os contos en voz alta, só se alguén o pide: co botón da portada ou co altofalante de cada páxina. As gravacións están en `voz/<conto>-<lingua>/`: `3a.mp3` é o texto da páxina 3, `3b.mp3` a frase de despois do xesto e `7c2.mp3` o segundo achado da 7. `voz/textos.json` garda o que se leu; se cambia un texto e non a súa gravación, as probas avisan.

Son lecturas feitas con ElevenLabs a partir da voz de Inés. A páxina ten que dicilo: non quites a nota «Voz de Inés, recreada con IA».

Para gravar de novo, desde unha carpeta de traballo con `ffmpeg` e `faster-whisper`:

1. `frases.py <web>`: saca as frases das páxinas.
2. En ElevenLabs, a lectura enteira dun tirón, con `[long pause]` entre frase e frase. Gárdase en `bruto/<conto>-<lingua>-1.mp3`.
3. `escoita.py <conto>-<lingua> bruto/….mp3`: di se leu cada palabra e onde empeza cada frase.
4. `corta.py`: córtaa en frases, co volume parello.

Os tres están en `xerador/voz/`.

## Ramas

- `main`: o que se publica. GitHub Pages sérvea en https://ariosma.github.io/miudinos-web/
- `develop`: integración.
- `feature/*`: un cambio por rama, desde `develop` e de volta a `develop`.
- `sync/dinahosting-*`: copia do que había no servidor nesa data.
