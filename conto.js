/* As escenas de «A caixa que petou na porta de Miudiños». O motor está en libro.js. */
'use strict';
escenasDoConto(({ $, $$, libro, quieto, limitar, agardar, pausa, animar, suave, mola, reactivar, choutar, punto, dar }) => {
  /* ---------- As solapas da caixa ---------- */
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
  const batelas = caixa => {
    const [esq, der] = caixa.angulos;
    animar(640, t => solapas(caixa, esq + 16 * Math.sin(Math.PI * t) ** 2, der + 12 * Math.sin(Math.PI * t) ** 2));
  };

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
    return { paso: n => { soprar(); return n === 4 ? 900 : 0; }, extra: soprar };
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
        frases.forEach(frase => { frase.hidden = true; });
        estrelas.forEach(estrela => estrela.classList.remove('si'));
        [angulo, meta, ancho, anchoMeta, modo, mirando, viva] = [COMEZO, COMEZO, 7.5, 7.5, 'libre', -1, false];
        [pendentes, finReencontro] = [0, 0];
        pintar();
      },
      entrar: () => { viva = true; antes = performance.now(); mexido = 0; requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      boton: mover,
      frecha: d => apuntar(limitar(meta + d * 6, -42, 84)),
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

  escenas.fin = { beiras: [.11, .11, .13, .27] };
  return escenas;
});
