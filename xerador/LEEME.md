# Xerador da web

As páxinas HTML da raíz xéranse desde aquí. Para cambiar un texto, unha páxina ou un debuxo, edita estes ficheiros, non o HTML.

- `montar.py`: textos en galego e castelán, metadatos, cabeceira, pé e as 18 páxinas.
- `escenas.py`: as escenas de cada páxina.
- `conto.py`: o conto «A caixa que petou na porta de Miudiños», textos e láminas.
- `pezas.py`: a biblioteca de ilustración (personaxes, mobles, faro, gaivota…).
- `fragmentos/`: a casa, o cabo e a caixa da portada.
- `compartir.py`: as imaxes que se ven ao compartir unha ligazón.

```sh
python3 xerador/montar.py      # escribe as páxinas e o sitemap
node --test tests/site.test.js # comproba ligazóns, idiomas, prezos e metadatos
```

Só precisa Python 3.11 ou posterior; non hai dependencias. Os estilos e as interaccións están en `miudinos.css` e `miudinos.js`; os do conto, en `conto.css` e `conto.js`. Se cambian, sobe o número `V` en `montar.py` para que os navegadores non usen a versión gardada.

## Ramas

- `main`: o que se publica. GitHub Pages sérvea en https://ariosma.github.io/miudinos-web/
- `develop`: integración.
- `feature/*`: un cambio por rama, desde `develop` e de volta a `develop`.
- `sync/dinahosting-*`: copia do que había no servidor nesa data.
