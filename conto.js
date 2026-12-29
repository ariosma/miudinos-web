(() => {
  'use strict';
  // Vai na cabeceira da páxina: se este ficheiro non chega, o conto queda enteiro en vertical
  const raiz = document.documentElement;
  raiz.classList.add('con-conto');

  const iniciar = () => {
    const libro = document.querySelector('.libro');
    const $ = (selector, base = libro) => base.querySelector(selector);
    const $$ = (selector, base = libro) => [...base.querySelectorAll(selector)];
    const lista = $('.paxinas');
    const paxinas = $$('.paxina');
    const atras = $('.atras');
    const adiante = $('.adiante');
    const puntos = $('.puntos');
    const contador = $('.puntos .oculto');
    const ultima = paxinas.length - 1;
    const menosMovemento = matchMedia('(prefers-reduced-motion: reduce)');
    const quieto = () => menosMovemento.matches || raiz.classList.contains('escampou');
    const limitar = (valor, min, max) => Math.min(max, Math.max(min, valor));
    let actual = 0;

    // Todo o que está en marcha na páxina: ao saír dela, para
    const esperas = new Set();
    const marchas = new Set();
    const agardar = (ms, fn) => {
      const id = setTimeout(() => { esperas.delete(id); fn(); }, ms);
      esperas.add(id);
    };
    const pausa = ms => quieto() ? 0 : ms;
    const animar = (ms, paso, fin = () => {}) => {
      if (quieto()) { paso(1); fin(); return; }
      const marcha = { viva: true };
      marchas.add(marcha);
      let inicio;
      const cadro = agora => {
        if (!marcha.viva) return;
        inicio ??= agora;
        const t = quieto() ? 1 : Math.min(1, (agora - inicio) / ms);
        paso(t);
        if (t < 1) return requestAnimationFrame(cadro);
        marchas.delete(marcha);
        fin();
      };
      requestAnimationFrame(cadro);
    };
    const parar = () => {
      esperas.forEach(clearTimeout);
      esperas.clear();
      marchas.forEach(marcha => { marcha.viva = false; });
      marchas.clear();
    };
    const suave = t => t < .5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2;
    const mola = t => 1 - Math.exp(-6.5 * t) * Math.cos(t * 13);
    const reactivar = (elemento, clase) => {
      elemento.classList.remove(clase);
      void elemento.getBoundingClientRect();
      elemento.classList.add(clase);
    };

    // Encadre: a acción de cada lámina vese enteira e o máis grande posible; o fondo enche o resto
    const encadrar = paxina => {
      const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
      const [ancho, alto] = [lamina.clientWidth, lamina.clientHeight];
      if (!ancho || !alto) return;
      const cuberta = $('.rotulo', paxina);
      const enColumna = getComputedStyle(libro).getPropertyValue('--en-columna').trim();
      let [ax, ay, aw, ah] = debuxo.dataset.accion.split(' ').map(Number);
      let [esq, arriba, der, abaixo] = [0, 0, 0, 0];
      if (cuberta) {
        // Na portada, o debuxo vai onde non hai letras: debaixo do rótulo ou á súa dereita
        const marco = lamina.getBoundingClientRect();
        const caixa = selector => $(selector, cuberta).getBoundingClientRect();
        if (enColumna) {
          arriba = caixa('p').bottom - marco.top + 8;
          abaixo = marco.bottom - caixa('.comezar').top + 8;
        } else {
          esq = cuberta.offsetWidth + Math.min(40, ancho * .02);
          // Se hai sitio, entra tamén a fiestra acesa
          const ancha = debuxo.dataset.ancha.split(' ').map(Number);
          if ((ancho - esq) / ancha[2] > .72 * alto / ancha[3]) [ax, ay, aw, ah] = ancha;
        }
      } else if (paxina.classList.contains('c-fin')) {
        const lado = Math.min(ancho, alto);
        [esq, der, arriba, abaixo] = [lado * .11, lado * .11, lado * .13, lado * .27];
      }
      const escala = Math.min((ancho - esq - der) / aw, (alto - arriba - abaixo) / ah);
      const [w, h] = [ancho / escala, alto / escala];
      // En pantallas anchas a composición vólvese centrar na lámina completa
      const centro = ax + aw / 2 + (cuberta ? 0 : (600 - ax - aw / 2) * limitar((w / aw - 1.3) / .6, 0, 1));
      const x = centro - (esq + (ancho - esq - der) / 2) / escala;
      const y = ay + ah - (alto - abaixo) / escala;
      debuxo.setAttribute('viewBox', [x, y, w, h].map(valor => valor.toFixed(1)).join(' '));
    };

    // Punto da pantalla → coordenadas da lámina
    const punto = (paxina, evento) => {
      const debuxo = $('.debuxo', paxina);
      return new DOMPoint(evento.clientX, evento.clientY).matrixTransform(debuxo.getScreenCTM().inverse());
    };

    /* ---------- A caixa: choutar e abrir ---------- */
    const solapas = (caixa, esq, der = esq) => {
      caixa.angulos = [esq, der];
      $$('.solapa', caixa).forEach(solapa => {
        const [lado, w, h, d, e] = ['lado', 'w', 'h', 'd', 'e'].map(dato => Number(solapa.dataset[dato]));
        const angulo = (lado < 0 ? esq : der) * Math.PI / 180;
        const [hx, bx] = [lado * w / 2, lado * (w / 2 - e)];
        const [fx, fy, k] = [-lado * w / 2 * Math.cos(angulo), -w / 2 * Math.sin(angulo), (w / 2 - e) / (w / 2)];
        solapa.setAttribute('d', `M${hx} ${-h}L${bx} ${-h - d}L${bx + fx * k} ${-h - d + fy * k}L${hx + fx} ${-h + fy}Z`);
        solapa.style.fill = lado < 0 && angulo > 1.2 ? '#a9743f' : '#ddb07a';
      });
    };
    const moverSolapas = (caixa, esq, der, ms = 700, curva = mola) => {
      const [a, b] = caixa.angulos;
      animar(ms, t => {
        const k = t === 1 ? 1 : curva(t);
        solapas(caixa, Math.max(0, a + (esq - a) * k), Math.max(0, b + (der - b) * k));
      });
    };
    const choutar = (grupo, alto = 24, xiro = -3) => {
      if (quieto()) return;
      grupo.animate([
        { transform: 'none', offset: 0 },
        { transform: 'scale(1.1, .82)', offset: .17 },
        { transform: `translateY(${-alto}px) rotate(${xiro}deg) scale(.95, 1.08)`, offset: .45 },
        { transform: 'scale(1.11, .84)', offset: .72 },
        { transform: 'scale(.98, 1.04)', offset: .87 },
        { transform: 'none', offset: 1 }
      ], { duration: 640, easing: 'ease-out' });
    };
    const batelas = caixa => {
      const [esq, der] = caixa.angulos;
      animar(640, t => solapas(caixa, esq + 16 * Math.sin(Math.PI * t) ** 2, der + 12 * Math.sin(Math.PI * t) ** 2));
    };

    /* ---------- O que pasa en cada páxina ----------
       reiniciar: volve ao comezo. entrar: o que se move só.
       paso: un paso do xesto; devolve canto hai que agardar para contar o que segue.
       extra: tocar a lámina cando o xesto xa está feito. */
    const escenas = {};

    escenas.cuberta = (paxina => {
      const [grupo, caixa] = [$('.chouta', paxina), $('.caixa-c', paxina)];
      const bote = () => { choutar(grupo, 30, Math.random() < .5 ? -4 : 4); batelas(caixa); };
      const rolda = ms => agardar(ms, () => {
        if (!quieto() && !document.hidden && !libro.classList.contains('lonxe-da-vista')) bote();
        rolda(3600);
      });
      return { reiniciar: () => solapas(caixa, 0), entrar: () => rolda(1700), extra: bote };
    })($('.c-cuberta'));

    escenas.porta = (paxina => {
      const folla = $('.folla3d', paxina);
      const [bisagra, cx, cy, distancia] = folla.dataset.camara.split(' ').map(Number);
      const pezas = $$('path', folla).map(peza => ({ peza, uv: peza.dataset.uv.split(' ').map(Number), grosor: Number(peza.dataset.g) }));
      const xirar = graos => {
        const [seno, coseno] = [Math.sin(graos * Math.PI / 180), Math.cos(graos * Math.PI / 180)];
        pezas.forEach(({ peza, uv, grosor }) => {
          let d = '';
          for (let i = 0; i < uv.length; i += 2) {
            const escala = distancia / (distancia - uv[i] * seno - grosor * coseno);
            const x = cx + (bisagra + uv[i] * coseno - grosor * seno - cx) * escala;
            d += `${i ? 'L' : 'M'}${x.toFixed(1)} ${(cy + (uv[i + 1] - cy) * escala).toFixed(1)}`;
          }
          peza.setAttribute('d', `${d}Z`);
        });
      };
      const [grupo, caixa] = [$('.chouta', paxina), $('.caixa-c', paxina)];
      const bote = () => { choutar(grupo, 20); batelas(caixa); };
      return {
        reiniciar: () => { xirar(0); solapas(caixa, 0); },
        paso: () => {
          animar(1050, t => xirar(104 * (1 - Math.exp(-5.5 * t) * Math.cos(t * 7)) * Math.min(1, t * 6)), () => xirar(104));
          agardar(pausa(1500), bote);
          return 750;
        },
        extra: bote
      };
    })($('.c-porta'));

    escenas.achis = (paxina => {
      const [grupo, caixa] = [$('.chouta', paxina), $('.caixa-c', paxina)];
      const aperturas = [0, 24, 54, 124];
      return {
        reiniciar: () => solapas(caixa, 0),
        paso: n => {
          choutar(grupo, 14 + n * 9, n % 2 ? -3 : 3);
          reactivar(paxina, 'salpica');
          moverSolapas(caixa, aperturas[n], aperturas[n], 900);
          return n === 3 ? 700 : 0;
        },
        extra: () => { choutar(grupo, 16); reactivar(paxina, 'salpica'); }
      };
    })($('.c-achis'));

    escenas.toalla = (paxina => {
      const [lamina, toalla, pluma, testa] = ['.lamina', '.toalla', '.pluma', '.testa-m'].map(selector => $(selector, paxina));
      const [cx, cy] = pluma.dataset.c.split(' ').map(Number);
      const raios = nome => pluma.dataset[nome].split(' ').map(par => par.split(',').map(Number));
      const [molladas, fofas] = [raios('mol'), raios('fofa')];
      const total = molladas.length;
      const CENTRO = { x: 566, y: 388 };
      const REPOUSO = { x: 700, y: 520 };
      let nivel = 0;
      let agarre = null;
      const secar = valor => {
        const mestura = (k, i) => molladas[k % total][i] + (fofas[k % total][i] - molladas[k % total][i]) * valor;
        const xy = (raio, angulo) => `${(cx + raio * Math.cos(angulo)).toFixed(1)} ${(cy + raio * Math.sin(angulo)).toFixed(1)}`;
        const curva = .35 + .5 * valor;
        let d = '';
        for (let k = 0; k < total; k++) {
          const [a0, a1, a2] = [0, 1, 2].map(i => Math.PI * (2 * k + i) / total + (i === 1 ? .07 * valor : 0));
          const [b0, punta, b2] = [mestura(k, 0), mestura(k, 1), mestura(k + 1, 0)];
          if (!k) d = `M${xy(b0, a0)}`;
          d += `Q${xy(b0 + (punta - b0) * curva, a0 + (a1 - a0) * .28)} ${xy(punta, a1)}Q${xy(b2 + (punta - b2) * curva * .7, a1 + (a2 - a1) * .92)} ${xy(b2, a2)}`;
        }
        pluma.setAttribute('d', `${d}Z`);
        testa.style.transform = `translate(${8 * (1 - valor)}px, ${-60 * (1 - valor)}px)`;
      };
      const levar = (x, y, xiro = 0) => {
        toalla.punto = { x, y };
        toalla.style.transform = `translate(${x - REPOUSO.x}px, ${y - REPOUSO.y}px) rotate(${xiro}deg)`;
      };
      const devolver = () => {
        const { x, y } = toalla.punto;
        animar(420, t => levar(x + (REPOUSO.x - x) * suave(t), y + (REPOUSO.y - y) * suave(t), 0));
      };
      const inchar = ata => {
        const desde = nivel;
        nivel = ata;
        animar(700, t => secar(t === 1 ? ata : desde + (ata - desde) * mola(t)));
      };
      lamina.addEventListener('pointerdown', evento => {
        if (paxina.feitos >= 3 || evento.button) return;
        const p = punto(paxina, evento);
        agarre = { id: evento.pointerId, x: p.x, y: p.y, andado: 0, fregado: nivel };
        lamina.classList.add('fregando');
        lamina.setPointerCapture(evento.pointerId);
      });
      lamina.addEventListener('pointermove', evento => {
        if (!agarre || evento.pointerId !== agarre.id) return;
        const p = punto(paxina, evento);
        const [dx, dy] = [p.x - agarre.x, p.y - agarre.y];
        agarre.x = p.x;
        agarre.y = p.y;
        agarre.andado += Math.hypot(dx, dy);
        if (agarre.andado > 10) levar(p.x, p.y, limitar(dx * 1.4, -22, 22));
        if (paxina.feitos >= 3 || Math.hypot(p.x - CENTRO.x, p.y - CENTRO.y) > 190) return;
        agarre.fregado = Math.min(1, agarre.fregado + Math.hypot(dx, dy) / 1500);
        nivel = agarre.fregado;
        secar(nivel);
        if (nivel >= (paxina.feitos + 1) / 3 - .001) dar(paxina, true);
      });
      const soltar = evento => {
        if (!agarre || evento.pointerId !== agarre.id) return;
        const toque = agarre.andado <= 10 && evento.type === 'pointerup';
        agarre = null;
        lamina.classList.remove('fregando');
        if (toque) return dar(paxina);
        devolver();
      };
      lamina.addEventListener('pointerup', soltar);
      lamina.addEventListener('pointercancel', soltar);
      // Só enriba da gaivota o dedo frega; no resto da lámina a páxina segue baixando
      lamina.addEventListener('touchstart', evento => {
        const p = punto(paxina, evento.touches[0]);
        if (paxina.feitos < 3 && Math.hypot(p.x - CENTRO.x, p.y - CENTRO.y) < 200) evento.preventDefault();
      }, { passive: false });
      return {
        reiniciar: () => { nivel = 0; agarre = null; lamina.classList.remove('fregando'); secar(0); levar(REPOUSO.x, REPOUSO.y); },
        paso: (n, coaMan) => {
          reactivar(paxina, 'salpica');
          if (n === 3) agardar(pausa(coaMan ? 100 : 620), () => reactivar(paxina, 'sacude'));
          if (coaMan) return n === 3 ? 700 : 0;
          inchar(n / 3);
          animar(820, t => {
            const [ida, vaiven] = [Math.sin(Math.PI * t) ** .6, Math.sin(Math.PI * 4 * t)];
            levar(REPOUSO.x + (CENTRO.x + vaiven * 95 - REPOUSO.x) * ida, REPOUSO.y + (CENTRO.y + 20 - REPOUSO.y) * ida, vaiven * 16 * ida);
          }, () => levar(REPOUSO.x, REPOUSO.y));
          return n === 3 ? 1150 : 0;
        },
        extra: () => { if (!agarre) reactivar(paxina, 'sacude'); },
        propio: true
      };
    })($('.c-toalla'));

    escenas.barco = (paxina => {
      const soprar = () => reactivar(paxina, 'sopra');
      return { reiniciar: () => paxina.classList.remove('sopra'), paso: n => { soprar(); return n === 4 ? 900 : 0; }, extra: soprar };
    })($('.c-barco'));

    escenas.onda = (paxina => {
      const caixa = $('.caixa-c', paxina);
      return {
        reiniciar: () => solapas(caixa, 78, 102),
        paso: () => {
          reactivar(paxina, 'salpica');
          moverSolapas(caixa, 157, 157, 1500, suave);
          return 1700;
        }
      };
    })($('.c-onda'));

    escenas.estrelas = (paxina => {
      const buratos = $$('.burato', paxina).map((_, i) => ({ i, partes: $$(`.desde${i + 1}`, paxina), oco: $(`.m${i + 1}`, paxina) }));
      const abertos = new Set();
      return {
        reiniciar: () => { abertos.clear(); $$('.desde', paxina).forEach(parte => parte.classList.remove('si')); },
        paso: (n, _, evento) => {
          let libres = buratos.filter(burato => !abertos.has(burato.i));
          if (evento) {
            // O que cadre máis preto de onde se tocou
            const lonxe = ({ oco }) => {
              const r = oco.getBoundingClientRect();
              return Math.hypot(r.x + r.width / 2 - evento.clientX, r.y + r.height / 2 - evento.clientY);
            };
            libres = libres.sort((a, b) => lonxe(a) - lonxe(b));
          }
          const { i, partes } = libres[0];
          abertos.add(i);
          partes.forEach(parte => parte.classList.add('si'));
          return n === 6 ? 1500 : 0;
        }
      };
    })($('.c-estrelas'));

    escenas.faro = (paxina => {
      const debuxo = $('.debuxo', paxina);
      const lamina = $('.lamina', paxina);
      const formas = $$('.feixe-l', paxina);
      const frases = $$('.atopados li', paxina);
      const estrelas = $$('.conta i', paxina);
      const [fx, fy] = debuxo.dataset.foco.split(' ').map(Number);
      const cara = (x, y) => {
        const graos = Math.atan2(y - fy, x - fx) * 180 / Math.PI;
        return x < fx && y < fy ? -42 : limitar(graos, -42, 84);
      };
      const alvos = debuxo.dataset.alvos.match(/\S+ \S+/g).map(par => cara(...par.split(' ').map(Number)));
      const XUNTAS = cara(620, 594);
      const COMEZO = -24;
      const vistos = new Set();
      let [angulo, meta, ancho, anchoMeta] = [COMEZO, COMEZO, 7.5, 7.5];
      let [viva, modo, presa, mirando, desde, antes, mexido] = [false, 'libre', -1, -1, 0, 0, 0];
      let [pendentes, finReencontro] = [0, 0];

      const pintar = () => {
        const xy = (raio, graos) => `${(fx + raio * Math.cos(graos * Math.PI / 180)).toFixed(1)} ${(fy + raio * Math.sin(graos * Math.PI / 180)).toFixed(1)}`;
        const d = `M${xy(9, angulo - 90)}L${xy(1700, angulo - ancho)}L${xy(1700, angulo + ancho)}L${xy(9, angulo + 90)}Z`;
        formas.forEach(forma => forma.setAttribute('d', d));
      };
      const descubrir = k => {
        if (vistos.has(k)) return;
        vistos.add(k);
        paxina.classList.add(`v${k}`);
        frases.forEach((frase, i) => { frase.hidden = i !== k; });
        estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < vistos.size));
        dar(paxina, true);
      };
      const buscar = agora => {
        const k = alvos.findIndex((alvo, i) => !vistos.has(i) && Math.abs(alvo - angulo) < 6);
        if (k !== mirando) [mirando, desde] = [k, agora];
        // Hai que deixar a luz quieta un chisco: pasar correndo non conta
        if (k >= 0 && (quieto() || agora - desde > 240)) descubrir(k);
      };
      const cadro = agora => {
        if (!viva) return;
        requestAnimationFrame(cadro);
        const dt = Math.min(50, agora - antes);
        antes = agora;
        if (quieto()) return;
        const vagar = modo === 'libre' && agora - mexido > 2600 ? 1.8 * Math.sin(agora / 900) : 0;
        angulo += (meta + vagar - angulo) * (1 - Math.exp(-dt / (modo === 'boton' ? 190 : modo === 'xuntas' ? 420 : 110)));
        ancho += (anchoMeta - ancho) * (1 - Math.exp(-dt / 400));
        pintar();
        if (modo === 'libre') buscar(agora);
        else if (modo === 'boton' && Math.abs(meta - angulo) < 1) {
          modo = 'libre';
          descubrir(presa);
        }
      };
      const apuntar = graos => {
        if (modo === 'xuntas') return;
        modo = 'libre';
        mexido = performance.now();
        meta = graos;
        if (quieto()) { angulo = graos; pintar(); buscar(0); }
      };
      const xuntar = () => {
        [modo, meta, anchoMeta] = ['xuntas', XUNTAS, 11];
        finReencontro = performance.now() + pausa(4600);
        if (quieto()) { [angulo, ancho] = [meta, 11]; pintar(); }
        agardar(pausa(500), () => paxina.classList.add('xuntas'));
        agardar(pausa(3100), () => paxina.classList.add('bico'));
        agardar(pausa(5000), () => {
          [modo, anchoMeta, mexido] = ['libre', 7.5, performance.now()];
          for (let k = 0; k < pendentes; k++) agardar(pausa(k * 1100), mover);
          pendentes = 0;
        });
      };
      // Desde o botón: a luz vai soa ata o seguinte
      const mover = () => {
        if (modo === 'boton') descubrir(presa);
        if (modo === 'xuntas') { pendentes = Math.min(2, pendentes + 1); return; }
        const k = alvos.findIndex((_, i) => !vistos.has(i));
        if (k < 0) return;
        [modo, presa, meta, anchoMeta] = ['boton', k, alvos[k], 7.5];
        if (quieto()) { angulo = meta; pintar(); modo = 'libre'; descubrir(k); }
      };
      ['pointerdown', 'pointermove'].forEach(tipo => lamina.addEventListener(tipo, evento => {
        const p = punto(paxina, evento);
        apuntar(cara(p.x, p.y));
      }));
      return {
        reiniciar: () => {
          vistos.clear();
          paxina.classList.remove('v0', 'v1', 'v2', 'v3', 'xuntas', 'bico');
          frases.forEach(frase => { frase.hidden = true; });
          estrelas.forEach(estrela => estrela.classList.remove('si'));
          [angulo, meta, ancho, anchoMeta, modo, mirando, viva] = [COMEZO, COMEZO, 7.5, 7.5, 'libre', -1, false];
          [pendentes, finReencontro] = [0, 0];
          pintar();
        },
        entrar: () => { viva = true; antes = performance.now(); mexido = 0; requestAnimationFrame(cadro); },
        sair: () => { viva = false; },
        boton: mover,
        frecha: graos => apuntar(limitar(meta + graos, -42, 84)),
        paso: n => {
          if (vistos.has(0) && vistos.has(1) && !finReencontro) xuntar();
          return n === 4 ? Math.max(900, finReencontro - performance.now()) : 0;
        },
        propio: true
      };
    })($('.c-faro'));

    escenas.caixa = (paxina => {
      const [grupo, caixa, cangrexo] = [$('.chouta', paxina), $('.caixa-c', paxina), $('.asoma-c', paxina)];
      return {
        reiniciar: () => solapas(caixa, 30, 22),
        paso: () => { choutar(grupo, 8, 0); moverSolapas(caixa, 116, 112, 900); return 1500; },
        extra: () => {
          if (quieto()) return;
          cangrexo.animate([{ transform: 'none' }, { transform: 'translateY(96px)', offset: .3 }, { transform: 'translateY(96px)', offset: .62 }, { transform: 'translateY(-10px)', offset: .84 }, { transform: 'none' }], { duration: 1100, easing: 'ease-in-out' });
        }
      };
    })($('.c-caixa'));

    escenas.fin = { reiniciar: () => {} };

    /* ---------- Xestos ---------- */
    const escenaDe = paxina => escenas[paxina.dataset.paxina];
    let gardaDoFoco = 0;

    // Na franxa hai un só oco: marcha o botón e, cando xa non está, entra a frase
    const despedir = paxina => {
      const [boton, frase] = [$('.facer', paxina), $('.logo', paxina)];
      const trocar = () => {
        const tiñaFoco = document.activeElement === boton;
        boton.classList.remove('sae');
        boton.hidden = true;
        frase.classList.add('agarda');
        // Se o foco vai á frase, xa se le por iso: non fai falta anunciala dúas veces
        lista.setAttribute('aria-live', tiñaFoco ? 'off' : 'polite');
        frase.hidden = false;
        if (tiñaFoco) frase.focus({ preventScroll: true });
      };
      if (quieto()) return trocar();
      boton.classList.add('sae');
      agardar(210, trocar);
    };
    const contar = paxina => {
      $('.logo', paxina).classList.remove('agarda');
      adiante.classList.add('lista');
      lista.setAttribute('aria-live', 'polite');
    };
    // Un paso do xesto da páxina, veña do botón, do dedo ou do teclado
    function dar(paxina, coaMan = false, evento = null) {
      const total = Number(paxina.dataset.pasos || 0);
      if (paxina.feitos >= total) return;
      paxina.feitos += 1;
      paxina.classList.add(`p${paxina.feitos}`);
      const remata = paxina.feitos === total;
      if (remata) paxina.classList.add('feito', 'vai');
      const agarda = escenaDe(paxina).paso(paxina.feitos, coaMan, evento);
      if (!remata) return;
      despedir(paxina);
      agardar(pausa(Math.max(agarda, 320)), () => contar(paxina));
    }
    const reiniciar = paxina => {
      const total = Number(paxina.dataset.pasos || 0);
      paxina.feitos = 0;
      paxina.classList.remove('vai', 'salpica', 'sacude', 'sopra');
      if (total) {
        paxina.classList.remove('feito', ...Array.from({ length: total }, (_, i) => `p${i + 1}`));
        $('.facer', paxina).hidden = false;
        $('.facer', paxina).classList.remove('sae');
        $('.logo', paxina).hidden = true;
        $('.logo', paxina).classList.remove('agarda');
      }
      escenaDe(paxina).reiniciar();
    };

    /* ---------- Pasar páxina ---------- */
    let rematarFolla = () => {};
    const marcar = () => {
      libro.classList.toggle('na-cuberta', actual === 0);
      libro.classList.toggle('ultima', actual === ultima);
      adiante.hidden = actual === ultima;
      adiante.classList.toggle('lista', !paxinas[actual].dataset.pasos);
      puntos.style.setProperty('--n', actual);
      $$('i', puntos).forEach((bola, i) => bola.classList.toggle('lida', i < actual));
      contador.textContent = contador.dataset.texto.replace('#', actual + 1);
      reactivar(puntos, 'chouta-punto');
    };
    // Se a cabeceira e o libro non caben xuntos, o libro sobe ata arriba de todo
    const situar = () => {
      const barra = document.querySelector('.falar').getBoundingClientRect();
      const fondo = barra.width > innerWidth / 2 && barra.bottom <= innerHeight + 1 && barra.top > 0 && getComputedStyle(document.querySelector('.falar')).position === 'fixed' ? barra.top : innerHeight;
      const comezo = libro.getBoundingClientRect().top + scrollY;
      const altura = libro.offsetHeight;
      const xuntos = comezo + altura <= fondo + 1;
      const destino = xuntos ? 0 : comezo;
      const vese = scrollY <= comezo + 1 && comezo + altura - scrollY <= fondo + 1;
      if (xuntos ? !vese : Math.abs(scrollY - destino) > 1) scrollTo({ top: destino, behavior: quieto() ? 'instant' : 'smooth' });
    };
    const ir = destino => {
      if (destino < 0 || destino > ultima || destino === actual) return;
      rematarFolla();
      parar();
      const [vella, nova] = [paxinas[actual], paxinas[destino]];
      const cara = destino > actual;
      const foco = document.activeElement;
      const altura = vella.clientHeight;
      escenaDe(vella).sair?.();
      actual = destino;
      reiniciar(nova);
      nova.hidden = false;
      marcar();
      encadrar(nova);
      escenaDe(nova).entrar?.();

      // Se o botón que se premeu xa non está, o foco pasa ao seguinte que toca
      if (libro.contains(foco) && (foco.closest('.paxina') === vella || foco.hidden || actual === 0)) {
        gardaDoFoco = performance.now();
        ($('.facer:not([hidden]), .comezar', nova) || $('.le', nova)).focus({ preventScroll: true });
      }
      situar();

      if (quieto()) { vella.hidden = true; return; }
      const [folla, debaixo] = cara ? [vella, nova] : [nova, vella];
      folla.classList.add(cara ? 'vira-folla' : 'volve-folla');
      debaixo.classList.add('debaixo');
      vella.inert = true;
      vella.style.cssText = `bottom: auto; height: ${altura}px`;
      const tope = setTimeout(() => rematarFolla(), 950);
      const acabar = evento => { if (evento.target === folla) rematarFolla(); };
      folla.addEventListener('animationend', acabar);
      rematarFolla = () => {
        clearTimeout(tope);
        folla.removeEventListener('animationend', acabar);
        folla.classList.remove('vira-folla', 'volve-folla');
        debaixo.classList.remove('debaixo');
        vella.inert = false;
        vella.style.cssText = '';
        vella.hidden = true;
        rematarFolla = () => {};
      };
    };

    /* ---------- Botóns, lámina e teclado ---------- */
    // Co teclado, non deixar que a tecla que rematou un xesto pase tamén a páxina
    const deSocato = evento => evento.detail === 0 && performance.now() - gardaDoFoco < 600;
    $('.comezar').addEventListener('click', evento => { if (!deSocato(evento)) ir(1); });
    $('.outra-vez').addEventListener('click', evento => { if (!deSocato(evento)) ir(0); });
    adiante.addEventListener('click', evento => { if (!deSocato(evento)) ir(actual + 1); });
    atras.addEventListener('click', () => ir(actual - 1));

    paxinas.forEach(paxina => {
      const escena = escenaDe(paxina);
      const boton = $('.facer', paxina);
      if (boton) boton.addEventListener('click', () => escena.boton ? escena.boton() : dar(paxina));
      $('.lamina', paxina).addEventListener('click', evento => {
        if (paxina.dataset.pasos && paxina.feitos < Number(paxina.dataset.pasos)) {
          if (!escena.propio) dar(paxina, false, evento);
        } else escena.extra?.();
      });
    });

    libro.addEventListener('keydown', evento => {
      if (evento.repeat && (evento.key === 'Enter' || evento.key === ' ') && evento.target.closest('button')) evento.preventDefault();
    });
    let aVista = true;
    document.addEventListener('keydown', evento => {
      if (evento.defaultPrevented || evento.altKey || evento.ctrlKey || evento.metaKey || evento.shiftKey || !aVista) return;
      if (evento.target.closest?.('input, textarea, select, [contenteditable], [role="slider"], .menu')) return;
      const pasar = { ArrowRight: 1, ArrowLeft: -1 }[evento.key];
      const luz = { ArrowUp: -6, ArrowDown: 6 }[evento.key];
      const escena = escenaDe(paxinas[actual]);
      if (pasar && actual + pasar >= 0 && actual + pasar <= ultima) {
        evento.preventDefault();
        ir(actual + pasar);
      } else if (luz && escena.frecha && (evento.target === document.body || libro.contains(evento.target))) {
        evento.preventDefault();
        escena.frecha(luz);
      }
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([entrada]) => {
        aVista = entrada.isIntersecting;
        libro.classList.toggle('lonxe-da-vista', !aVista);
      }).observe(libro);
    }

    // Que unha liña non remate nunha raia de diálogo nin nunha palabra dunha letra
    $$('.le, .logo, .atopados li').forEach(texto => {
      const nodo = texto.firstChild;
      const unir = frase => frase.replace(/(^|\s)([¿¡]?[aeoyáó]) (?=\S)/gi, '$1$2\u00a0');
      nodo.data = unir(unir(nodo.data)).replace(/—(?=\S)/g, '—\u2060').replace(/([.!?:] \S{1,2}) (?=\S)/g, '$1\u00a0');
    });
    // As onomatopeas do texto, coa letra dos ruídos
    $$('[data-ruido]').forEach(texto => {
      const nodo = texto.firstChild;
      const onde = nodo.data.indexOf(texto.dataset.ruido);
      const resto = nodo.splitText(onde);
      resto.splitText(texto.dataset.ruido.length);
      const ruido = document.createElement('em');
      ruido.className = 'ruido';
      resto.replaceWith(ruido);
      ruido.append(resto);
    });

    $$('.comezar, .outra-vez').forEach(boton => { boton.hidden = false; });
    paxinas.forEach((paxina, i) => { reiniciar(paxina); paxina.hidden = i > 0; });
    lista.classList.add('listas');
    marcar();

    // A altura da franxa sae do texto máis longo de cada páxina, para que nada bote ao pasar do botón á frase
    const medir = () => {
      const alto = elemento => elemento ? elemento.getBoundingClientRect().height : 0;
      const franxas = $$('.franxa');
      libro.style.removeProperty('--franxa');
      franxas.forEach(franxa => ['--franxa', '--oco', '--achado'].forEach(nome => franxa.style.removeProperty(nome)));
      lista.classList.add('medindo');
      const medidas = franxas.map(franxa => {
        const [le, boton, frase, xesto, dereita] = ['.le', '.facer', '.logo', '.xesto', '.dereita-f'].map(selector => $(selector, franxa));
        const estilo = getComputedStyle(franxa);
        const enColumnas = estilo.display === 'grid';
        const oco = boton ? Math.max(alto(boton), alto(frase)) : alto(xesto);
        const achado = dereita ? Math.max(alto($('.conta', franxa)), ...$$('.atopados li', franxa).map(alto)) : 0;
        const outra = achado ? achado + parseFloat(getComputedStyle(dereita).rowGap) + oco : oco;
        const contido = enColumnas ? Math.max(alto(le), outra) : alto(le) + parseFloat(estilo.rowGap) + outra;
        return { franxa, oco, achado, enColumnas, total: Math.ceil(contido + parseFloat(estilo.paddingTop) + parseFloat(estilo.paddingBottom)) };
      });
      lista.classList.remove('medindo');
      const comun = Math.max(...medidas.map(medida => medida.total));
      if (medidas[0].enColumnas) libro.style.setProperty('--franxa', `${comun}px`);
      medidas.forEach(({ franxa, oco, achado, total, enColumnas }) => {
        // O botón afúndese 4 px: conta como parte do oco
        franxa.style.setProperty('--oco', `${Math.ceil(oco)}px`);
        if (achado) franxa.style.setProperty('--achado', `${Math.ceil(achado)}px`);
        if (!enColumnas) franxa.style.setProperty('--franxa', `${total}px`);
      });
      encadrar(paxinas[actual]);
    };
    medir();
    document.fonts?.ready.then(medir);
    addEventListener('resize', medir);
    escenas.cuberta.entrar();
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
