/* As escenas de «A peza que non tiña oco». O motor está en libro.js. */
'use strict';
escenasDoConto(({ $, $$, libro, quieto, limitar, agardar, pausa, animar, suave, reactivar, choutar, punto, dar }) => {
  const escenas = {};
  const feita = paxina => paxina.classList.contains('feito');

  /* As frases deste conto son curtas: cada unha vai enteira e só cambia de liña por dentro se non cabe nunha.
     Faise cando libro.js xa arranxou o texto e antes de que mida a franxa coas letras cargadas. */
  const xuntar = texto => texto.replace(/(^|\s)((?:(?:cada|toda|caixa|caja|do|del|un|unha|una) )+)/gi, (_, antes, palabras) => antes + palabras.replace(/ /g, '\u00a0'));
  queueMicrotask(() => $$('.le, .logo, .atopados li').forEach(texto => {
    const anacos = [...texto.childNodes].flatMap(nodo => nodo.nodeType === Node.TEXT_NODE ? xuntar(nodo.data).match(/[^.!?]*[.!?]+\s*|[^.!?]+$/g) || [] : nodo);
    let frase = null;
    texto.textContent = '';
    anacos.forEach(anaco => {
      if (!frase) {
        if (texto.hasChildNodes()) texto.append(' ');
        frase = texto.appendChild(document.createElement('span'));
        frase.className = 'frase';
      }
      const remata = /[.!?]\s+$/.test(anaco);
      frase.append(remata ? anaco.trimEnd() : anaco);
      if (remata) frase = null;
    });
  }));

  /* O guion dun paso: o que se move e o que cambia ao cabo dun anaco. Se chega o paso seguinte antes de tempo,
     o que faltaba remátase de golpe e nada queda a medias. */
  const guion = () => {
    let [pendentes, movementos, apuro] = [[], [], false];
    const baleirar = facer => {
      const [p, m] = [pendentes, movementos];
      [pendentes, movementos] = [[], []];
      m.forEach(movemento => movemento.cancel());
      // O que se encargue mentres se remata, tamén se fai no momento
      apuro = true;
      p.forEach(x => { if (!x.feito) { x.feito = true; if (facer) x.fn(); } });
      apuro = false;
    };
    return {
      rematar: () => baleirar(true),
      esquecer: () => baleirar(false),
      en: (ms, fn) => {
        if (apuro) return fn();
        const x = { fn, feito: false };
        pendentes.push(x);
        agardar(pausa(ms), () => { if (!x.feito) { x.feito = true; fn(); } });
      },
      mover: (elemento, cadros, opcions) => {
        if (quieto() || apuro) return;
        movementos.push(elemento.animate(cadros, typeof opcions === 'number' ? { duration: opcions, easing: 'ease-in-out' } : opcions));
      }
    };
  };
  const soar = (son, atraso = 0) => {
    if (!quieto()) son.animate([
      { opacity: 0, transform: 'scale(.3) rotate(-14deg)' }, { opacity: 1, transform: 'scale(1.16) rotate(4deg)', offset: .16 }, { opacity: 1, transform: 'none', offset: .28 },
      { opacity: 1, transform: 'none', offset: .72 }, { opacity: 0, transform: 'translateY(-14px) scale(.96)' }
    ], { duration: 1150, delay: atraso, easing: 'ease-out' });
  };

  // Un golpe na madeira: rebota, pero non se esmaga
  const bater = (grupo, alto = 7) => {
    if (!quieto()) grupo.animate([{ transform: 'none' }, { transform: `translateY(${-alto}px) rotate(-1.2deg)`, offset: .3 }, { transform: 'scale(1.015, .975)', offset: .62 }, { transform: `translateY(${-alto * .3}px) rotate(.5deg)`, offset: .8 }, { transform: 'none' }], { duration: 420, easing: 'ease-out' });
  };
  // Quen se move por unha lámina: as poses e as caras veñen xa no debuxo
  const t = (x, y, r = 0, sx = 1, sy = sx) => `translate(${x}px, ${y}px) rotate(${r}deg) scale(${sx}, ${sy})`;
  // O mesmo, pero xirando arredor da barriga: c é a que altura a ten
  const volta = c => (x, y, r = 0, sx = 1, sy = sx) => `translate(${x}px, ${y - c}px) rotate(${r}deg) translate(0px, ${c}px) scale(${sx}, ${sy})`;
  const actor = (paxina, nome) => {
    const el = $(`[data-actor="${nome}"]`, paxina);
    const poses = el.dataset.poses.split(';').map(pose => pose.split(' ').map(Number));
    return { el, poses, pose: i => { const [x, y, r] = poses[i]; el.style.transform = `translate(${x}px, ${y}px) rotate(${r}deg)`; } };
  };
  const caras = (base, quen) => {
    const lista = [...$(`[data-caras="${quen}"]`, base).children];
    return i => lista.forEach((cara, k) => { cara.style.display = k === i ? '' : 'none'; });
  };

  // Os ollos seguen o dedo, ou o rato, e ao cabo dun pouco volven ao seu
  const ollar = (paxina, cando = () => true) => {
    const [lamina, pares] = [$('.lamina', paxina), $$('[data-ollos]', paxina).map(el => ({ el, datos: el.dataset.ollos.split(' ').map(Number) }))];
    let volver = 0;
    const soltar = () => pares.forEach(({ el }) => { el.style.transform = ''; });
    ['pointermove', 'pointerdown'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (quieto() || !cando()) return;
      pares.forEach(({ el, datos: [x, y, dx, dy, r] }) => {
        const matriz = el.parentNode.getScreenCTM();
        if (!matriz) return;
        const q = new DOMPoint(evento.clientX, evento.clientY).matrixTransform(matriz.inverse());
        const d = Math.hypot(q.x - x, q.y - y) || 1;
        const canto = Math.min(1, d / (r * 5)) * r * .44;
        el.style.transform = `translate(${((q.x - x) / d * canto - dx).toFixed(1)}px, ${((q.y - y) / d * canto - dy).toFixed(1)}px)`;
      });
      clearTimeout(volver);
      volver = setTimeout(soltar, 1600);
    }));
    return soltar;
  };

  /* Meter as pezas no seu sitio, co dedo ou tocándoas. É o xesto da páxina dos ocos e, ao revés, o de Nube.
     Para mans de dous anos: cóllese de lonxe e, se se solta máis ou menos cara alá, entra soa. */
  const encaixe = (paxina, { destino, entra, volta = () => {} }) => {
    const lamina = $('.lamina', paxina);
    const pezas = $$('.solta', paxina).map(el => ({ el, nome: el.dataset.peza, x: Number(el.dataset.x), y: Number(el.dataset.y), dentro: false }));
    const COLLE = 96;
    let agarre = null;
    const por = (p, x, y, xiro = 0) => {
      [p.px, p.py] = [x, y];
      p.el.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)${xiro ? ` rotate(${xiro.toFixed(1)}deg)` : ''}`;
    };
    const cerca = q => pezas.filter(p => !p.dentro).map(p => ({ p, d: Math.hypot(p.px - q.x, p.py - q.y) })).sort((a, b) => a.d - b.d)[0];
    const libre = () => pezas.find(p => !p.dentro);
    // De onde está ao seu oco, facendo un arco; coa man, vai directa
    const levar = (p, coaMan) => {
      p.dentro = true;
      const [a, b, d] = [p.px, p.py, destino(p)];
      const alto = coaMan ? 0 : 70;
      const ms = coaMan ? 170 : 520;
      animar(ms, t => { const k = suave(t); por(p, a + (d.x - a) * k, b + (d.y - b) * k - alto * Math.sin(Math.PI * t), 0); }, () => { por(p, d.x, d.y); entra(p); });
      return ms;
    };
    let quen = null;
    const meter = (p, coaMan) => { quen = [p, coaMan]; dar(paxina, coaMan); };
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button || agarre) return;
      const q = punto(paxina, evento);
      const c = cerca(q);
      if (!c || c.d > COLLE) return;
      agarre = { id: evento.pointerId, p: c.p, dx: c.p.px - q.x, dy: c.p.py - q.y, x: q.x, y: q.y, andado: 0 };
      lamina.setPointerCapture(evento.pointerId);
      c.p.el.classList.add('collida');
      c.p.el.parentNode.append(c.p.el);
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const [q, { p }] = [punto(paxina, evento), agarre];
      agarre.andado = Math.max(agarre.andado, Math.hypot(q.x - agarre.x, q.y - agarre.y));
      por(p, q.x + agarre.dx, q.y + agarre.dy, limitar((q.x + agarre.dx - p.px) * .9, -14, 14));
      const d = destino(p);
      if (agarre.andado > 12 && Math.hypot(d.x - p.px, d.y - p.py) < 62) soltar(evento, true);
    });
    function soltar(evento, iman = false) {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { p, andado, x } = agarre;
      agarre = null;
      p.el.classList.remove('collida');
      const d = destino(p);
      const toque = andado < 10;
      // Abonda con achegala: máis da metade do camiño, ou soltala preto
      const achegouse = Math.hypot(d.x - p.px, d.y - p.py) < Math.max(150, .55 * Math.hypot(d.x - p.x, d.y - p.y));
      if (evento.type === 'pointerup' || iman) {
        if (toque) return meter(p, false);
        if (iman || achegouse) return meter(p, true);
      }
      const [a, b] = [p.px, p.py];
      animar(380, t => por(p, a + (p.x - a) * suave(t), b + (p.y - b) * suave(t)), () => volta(p));
    }
    lamina.addEventListener('pointerup', evento => {
      if (agarre) return soltar(evento);
      // Tocar a caixa, ou calquera outro sitio, mete a seguinte
      if (!feita(paxina) && !evento.button && evento.isPrimary && inicio && Math.hypot(evento.clientX - inicio.x, evento.clientY - inicio.y) < 10) meter(libre(), false);
      inicio = null;
    });
    let inicio = null;
    lamina.addEventListener('pointerdown', evento => { inicio = agarre ? null : { x: evento.clientX, y: evento.clientY }; });
    lamina.addEventListener('pointercancel', evento => { inicio = null; soltar(evento); });
    // Só onde hai unha peza o dedo arrastra; no resto da lámina a páxina segue baixando
    lamina.addEventListener('touchstart', evento => {
      if (feita(paxina)) return;
      const c = cerca(punto(paxina, evento.touches[0]));
      if (c && c.d < COLLE) evento.preventDefault();
    }, { passive: false });
    return {
      pezas,
      reiniciar: () => {
        [agarre, quen, inicio] = [null, null, null];
        pezas.forEach(p => { p.dentro = false; p.el.classList.remove('collida'); por(p, p.x, p.y); });
      },
      // O paso vén do dedo ou do botón: sen dedo, vai a seguinte
      paso: () => {
        const [p, coaMan] = quen || [libre(), false];
        quen = null;
        return levar(p, coaMan);
      }
    };
  };

  // Portada: os tres espreitan polos ocos; se se tocan, agóchanse e volven asomar dun en un
  escenas.cuberta = (paxina => {
    const [nube, curiosos] = [$('.protagonista', paxina), $$('.espreita', paxina)];
    const agochar = (el, atraso = 0, tarda = .62) => {
      if (!quieto()) el.animate([{ transform: 'none' }, { transform: 'translateY(96px)', offset: .16 }, { transform: 'translateY(96px)', offset: tarda }, { transform: 'translateY(-8px)', offset: .88 }, { transform: 'none' }], { duration: 1500, delay: atraso, easing: 'ease-in-out' });
    };
    ollar(paxina);
    const rolda = (ms, quen = 0) => agardar(ms, () => {
      if (!document.hidden && !libro.classList.contains('lonxe-da-vista')) {
        if (quen === 3) choutar(nube, 10, 1.5); else agochar(curiosos[quen]);
      }
      rolda(3200, (quen + 1) % 4);
    });
    return {
      entrar: () => rolda(2200),
      extra: () => { choutar(nube, 22, -2); curiosos.forEach((el, i) => agochar(el, i * 40, .5 + i * .12)); }
    };
  })($('.c-cuberta'));

  escenas.ocos = (paxina => {
    const metidas = nome => $(`.metida[data-peza="${nome}"]`, paxina);
    const sons = nome => $(`.son[data-peza="${nome}"]`, paxina);
    const caixa = $('.caixa-p', paxina);
    const xogo = encaixe(paxina, {
      destino: p => ({ x: Number(p.el.dataset.ox), y: Number(p.el.dataset.oy) }),
      entra: p => {
        const dentro = metidas(p.nome);
        p.el.classList.add('si');
        dentro.classList.add('si');
        soar(sons(p.nome));
        bater(caixa);
        // Cae ao fondo e volve asomar
        if (!quieto()) dentro.animate([{ transform: 'translateY(-20px)' }, { transform: 'translateY(120px)', offset: .3, easing: 'ease-in' }, { transform: 'translateY(120px)', offset: .62 }, { transform: 'translateY(-7px)', offset: .86, easing: 'ease-out' }, { transform: 'none' }], { duration: 1000 });
      }
    });
    return {
      reiniciar: () => { xogo.reiniciar(); $$('.solta, .metida', paxina).forEach(el => el.classList.remove('si')); },
      paso: n => { const ms = xogo.paso(); return n === 3 ? ms + 1000 : 0; },
      extra: () => $$('.metida', paxina).forEach((el, i) => { if (!quieto()) el.animate([{ transform: 'none' }, { transform: 'translateY(90px)', offset: .3 }, { transform: 'translateY(90px)', offset: .5 }, { transform: 'translateY(-9px)', offset: .8 }, { transform: 'none' }], { duration: 900, delay: i * 130, easing: 'ease-in-out' }); }),
      propio: true
    };
  })($('.c-ocos'));

  // Tres intentos, tres maneiras de non caber
  escenas.proba = (paxina => {
    const g = guion();
    const [nube, caixa, sombra] = ['nube', 'caixa', 'sombra'].map(nome => actor(paxina, nome));
    const cara = caras(paxina, 'nube');
    const mirar = i => ['bola', 'dado', 'pico'].forEach(nome => caras(caixa.el, nome)(i));
    const son = n => soar($(`.son[data-peza="${n}"]`, paxina));
    const caidas = $$('.caida', paxina);
    const [NX, NY] = nube.poses[0];
    const [CX, CY] = caixa.poses[0];
    const por = i => [nube, caixa, sombra].forEach(quen => quen.pose(i));
    return {
      reiniciar: () => { g.esquecer(); por(0); cara(0); mirar(0); },
      paso: n => {
        g.rematar();
        por(n);
        if (n === 1) {
          // Polo redondo só lle entra un vulto, e sae despedida
          const [x, y] = [CX - 117, CY + 40];
          const [, , r] = nube.poses[1];
          cara(4);
          const v = volta(116);
          g.mover(nube.el, [
            { transform: v(NX, NY) }, { transform: v(NX, NY + 4, -4, 1.05, .93), offset: .08 }, { transform: v((NX + x) / 2, y - 70, 4), offset: .2 }, { transform: v(x, y, 3), offset: .3 },
            { transform: v(x + 5, y - 3, 5, .97, 1.03), offset: .38 }, { transform: v(x - 2, y, 2), offset: .44 }, { transform: v(x + 6, y - 4, 6, .95, 1.05), offset: .53, easing: 'cubic-bezier(.2, .6, .5, 1)' },
            { transform: v(x - 90, y - 150, -170), offset: .69, easing: 'cubic-bezier(.5, 0, .8, .5)' }, { transform: v(NX - 6, NY, -368, 1.08, .86), offset: .86 }, { transform: v(NX - 6, NY - 10, -363, .98, 1.03), offset: .93 }, { transform: v(NX - 6, NY, -360 + r) }
          ], 1750);
          g.en(920, () => { son(1); cara(1); mirar(1); bater($('.caixa-p', caixa.el), 9); });
          return 0;
        }
        if (n === 2) {
          // Polo cadrado engánchase un cóbado, e leva a caixa posta
          const [x, y] = [CX + 58 - 125, CY + 16];
          const [a, b] = [nube.poses[2], caixa.poses[2]];
          cara(5);
          mirar(0);
          g.mover(nube.el, [{ transform: t(NX - 6, NY, -5) }, { transform: t((NX + x) / 2, y - 60, -2), offset: .16 }, { transform: t(x, y, 0), offset: .28 }, { transform: t(x + 3, y, 2), offset: .36 }, { transform: t(x, y, 0), offset: .46 }, { transform: t(x - 60, y - 6, -10), offset: .6 }, { transform: t(x - 96, y, -2), offset: .72 }, { transform: t(a[0] + 40, a[1], -12), offset: .86 }, { transform: t(...a) }], 1900);
          g.mover(caixa.el, [{ transform: t(CX, CY) }, { transform: t(CX, CY), offset: .46 }, { transform: t(CX - 70, CY - 16, -20), offset: .6 }, { transform: t(CX - 100, CY - 4, -10), offset: .72 }, { transform: t(b[0] + 40, b[1] - 6, -24), offset: .86 }, { transform: t(...b) }], 1900);
          g.en(560, () => { son(2); cara(2); mirar(2); });
          return 0;
        }
        // Polo de tres puntas, a caixa envorca e caen os tres
        const [a, b] = [nube.poses[3], caixa.poses[3]];
        paxina.classList.add('tombando');
        cara(4);
        g.mover(nube.el, [{ transform: t(...nube.poses[2]) }, { transform: t(530, NY - 30, 0), offset: .14 }, { transform: t(560, NY + 14, 6), offset: .3 }, { transform: t(572, NY + 10, 9), offset: .42 }, { transform: t(560, NY + 14, 4), offset: .5 }, { transform: t(500, NY - 24, -4), offset: .66 }, { transform: t(...a) }], 1900);
        g.mover(caixa.el, [{ transform: t(...caixa.poses[2]) }, { transform: t(CX - 40, CY - 26, -6), offset: .14 }, { transform: t(CX - 40, CY, 0), offset: .24 }, { transform: t(CX - 38, CY - 4, 5), offset: .4, easing: 'ease-in' }, { transform: t(b[0] + 14, b[1] - 16, 78), offset: .58, easing: 'ease-in' }, { transform: t(b[0], b[1], 90), offset: .64 }, { transform: t(b[0], b[1] - 9, 88), offset: .7 }, { transform: t(...b), offset: .77 }, { transform: t(...b) }], 1900);
        g.en(1160, () => {
          paxina.classList.remove('tombando');
          son(3);
          cara(3);
          caidas.forEach((el, i) => {
            const [x, y] = el.dataset.poses.split(' ').map(Number);
            g.mover(el, [{ transform: t(740, y - 150, -200 + i * 40, .9), opacity: 0 }, { transform: t(x + (740 - x) * .5, y - 210, -90), opacity: 1, offset: .3, easing: 'ease-in' }, { transform: t(x, y, 0, 1.08, .88), offset: .62 }, { transform: t(x, y - 26, 8), offset: .78 }, { transform: t(x, y, 0) }], { duration: 780 + i * 110, delay: i * 60, fill: 'backwards', easing: 'ease-out' });
          });
        });
        return 2300;
      },
      extra: () => { if (!quieto()) caidas.forEach((el, i) => { const [x, y] = el.dataset.poses.split(' ').map(Number); el.animate([{ transform: t(x, y) }, { transform: t(x, y - 34, 14), offset: .4 }, { transform: t(x, y, 0, 1.08, .9), offset: .75 }, { transform: t(x, y) }], { duration: 620, delay: i * 90, easing: 'ease-in-out' }); }); }
    };
  })($('.c-proba'));

  // Por toda a casa: tres sitios, na súa orde. A caixa vai detrás, a choutos
  escenas.busca = (paxina => {
    const g = guion();
    const [nube, fondo, diante] = ['nube', 'fondo-3', 'diante-3'].map(nome => actor(paxina, nome));
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    const cara = caras(paxina, 'nube');
    const mirar = i => ['bola', 'dado', 'pico'].forEach(nome => caras($('.brinca-c', paxina), nome)(i));
    const [cangrexo, caixa] = [$('.sae-cangrexo', paxina), $('.brinca-c', paxina)];
    const dicir = n => {
      frases.forEach((frase, i) => { frase.hidden = i !== n - 1; });
      estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < n));
    };
    const por = i => [nube, fondo, diante].forEach(quen => quen.pose(i));
    return {
      reiniciar: () => { g.esquecer(); por(0); cara(0); mirar(0); dicir(0); },
      paso: n => {
        g.rematar();
        por(n);
        paxina.classList.add('buscando');
        const [casa, fin] = [nube.poses[0], nube.poses[n]];
        const [x, y] = n === 3 ? [648, 566] : fin;
        const ir = n > 1 ? 1250 : 0; // o que tarda en chegar ao sitio
        if (n > 1) {
          const de = nube.poses[n - 1];
          const cadros = [fondo, diante].map(mundo => [mundo.el, [{ transform: t(...fondo.poses[n - 1]) }, { transform: t(...fondo.poses[n]) }]]);
          cadros.forEach(([el, c]) => g.mover(el, c, { duration: 900, delay: 350, fill: 'backwards', easing: 'cubic-bezier(.45, .05, .3, 1)' }));
          g.mover(nube.el, [{ transform: t(...de) }, { transform: t((de[0] + casa[0]) / 2, Math.min(de[1], casa[1]) - 150, -8), offset: .3 }, { transform: t(casa[0], casa[1], 0, 1.06, .9), offset: .48 }, { transform: t(casa[0], casa[1] - 40, 4), offset: .62 }, { transform: t(casa[0], casa[1], 0, 1.04, .94), offset: .76 }, { transform: t(casa[0], casa[1] - 26, -3), offset: .88 }, { transform: t(...casa) }], ir);
          g.mover(caixa, [{ transform: t(0, 0) }, { transform: t(0, 0), offset: .46 }, { transform: t(0, -44, 4), offset: .6 }, { transform: t(0, 0, 0, 1.05, .94), offset: .74 }, { transform: t(0, -34, -3), offset: .86 }, { transform: t(0, 0) }], ir);
          cara(0);
          mirar(0);
        }
        // Métese no sitio e sae como sae
        g.en(ir, () => {
          const cae = 50;
          cara(n === 3 ? 0 : 4);
          g.mover(nube.el, n === 3 ? [
            { transform: t(...casa) }, { transform: t(x - 90, y - 90, 6), offset: .24 }, { transform: t(x, y, 4), offset: .42 }, { transform: t(x + 4, y, 5), offset: .52, easing: 'ease-out' }, { transform: t(x - 120, y - 120, -14), offset: .72 }, { transform: t(casa[0], casa[1], 0, 1.07, .9), offset: .88 }, { transform: t(...casa) }
          ] : [
            { transform: t(...casa) }, { transform: t((casa[0] + x) / 2, y - 250, 6), offset: .22 }, { transform: t(x, y - 150, 12), offset: .36, easing: 'ease-in' }, { transform: t(x, y + cae, 3, 1.04, .7), offset: .46 }, { transform: t(x - 7, y + cae, -3, 1, .74), offset: .54 }, { transform: t(x + 7, y + cae, 3, 1, .72), offset: .62 }, { transform: t(x, y + cae, 0, 1.05, .66), offset: .7 }, { transform: t(x, y - 26, -4, .97, 1.05), offset: .86 }, { transform: t(...fin) }
          ], 1250);
          if (n === 3) g.mover(cangrexo, [{ transform: 'translateY(150px)' }, { transform: 'translateY(-12px)', offset: .5 }, { transform: 'none' }], { duration: 480, delay: 560, fill: 'backwards', easing: 'ease-out' });
          g.en(n === 3 ? 560 : 900, () => { paxina.classList.remove('buscando'); cara(n); mirar(n); dicir(n); paxina.classList.add(`v${n}`); if (n === 2) reactivar(paxina, 'salpica'); });
        });
        return ir + 1250;
      },
      extra: () => { if (!quieto()) cangrexo.animate([{ transform: 'none' }, { transform: 'translateY(120px)', offset: .3 }, { transform: 'translateY(120px)', offset: .6 }, { transform: 'translateY(-8px)', offset: .85 }, { transform: 'none' }], { duration: 1200, easing: 'ease-in-out' }); }
    };
  })($('.c-busca'));

  // Escoitar: a parede da caixa vólvese transparente
  escenas.durmir = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: () => { reactivar(paxina, 'oe'); g.en(1100, () => cara(1)); return 1500; },
      extra: () => reactivar(paxina, 'oe')
    };
  })($('.c-durmir'));

  // A tapa érguese tirando dela cara a arriba; a mirada vai detrás
  escenas.tapa = (paxina => {
    const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
    const g = guion();
    const mirar = i => ['bola', 'dado', 'pico'].forEach(nome => caras(paxina, nome)(i));
    const [PERCORRE, ABONDA] = [904, 120]; // canto anda a tapa e desde onde segue soa
    let [abre, agarre] = [0, null];
    const abrir = valor => { abre = valor; debuxo.style.setProperty('--abre', valor.toFixed(4)); };
    const asomar = valor => debuxo.style.setProperty('--asoma', valor.toFixed(4));
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button || agarre) return;
      agarre = { id: evento.pointerId, y: evento.clientY, andado: 0 };
      lamina.setPointerCapture(evento.pointerId);
      paxina.classList.add('tirando');
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const sobe = (agarre.y - evento.clientY) / debuxo.getScreenCTM().a;
      agarre.andado = Math.max(agarre.andado, Math.abs(sobe));
      abrir(limitar(sobe, 0, PERCORRE) / PERCORRE);
      if (sobe > ABONDA) { agarre = null; dar(paxina, true); }
    });
    const soltar = evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const toque = agarre.andado < 8 && evento.type === 'pointerup';
      agarre = null;
      paxina.classList.remove('tirando');
      if (toque) return dar(paxina);
      const de = abre;
      animar(260, t => abrir(de * (1 - suave(t))));
    };
    lamina.addEventListener('pointerup', soltar);
    lamina.addEventListener('pointercancel', soltar);
    return {
      reiniciar: () => { g.esquecer(); agarre = null; abrir(0); asomar(0); mirar(0); },
      paso: (n, coaMan) => {
        const de = abre;
        const dura = coaMan ? 1100 : 1500;
        animar(dura, t => abrir(de + (1 - de) * suave(t)));
        g.en(dura * .42, () => mirar(1));
        g.en(dura * .72, () => animar(900, t => asomar(t === 1 ? 1 : 1 - Math.exp(-6 * t) * Math.cos(t * 9))));
        return dura + 700;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => { reactivar(paxina, 'fugaz'); choutar($('.asoma-5 > g', paxina), 16, 2); },
      propio: true
    };
  })($('.c-tapa'));

  // O mesmo xesto da páxina dos ocos, pero agora o sitio é Nube
  escenas.cobados = (paxina => {
    const g = guion();
    const [corpo, mirar] = [$('.abre-6', paxina), caras(paxina, 'nube')];
    const xogo = encaixe(paxina, {
      destino: p => ({ x: Number(p.el.dataset.ox), y: Number(p.el.dataset.oy) }),
      entra: p => {
        p.el.classList.add('si');
        caras(p.el, p.nome)(1);
        mirar(1);
        soar($(`.son[data-peza="${p.nome}"]`, paxina));
        // Pico fai cóxegas
        if (!quieto()) corpo.animate(p.nome === 'pico' ? [0, -2, 2, -1.8, 1.8, -1, 0].map(xiro => ({ transform: `rotate(${xiro}deg)` })) : [{ transform: 'none' }, { transform: 'scale(1.03, .965)', offset: .3 }, { transform: 'scale(.99, 1.015)', offset: .65 }, { transform: 'none' }], { duration: p.nome === 'pico' ? 760 : 420, easing: 'ease-out' });
      }
    });
    return {
      reiniciar: () => {
        g.esquecer();
        xogo.reiniciar();
        mirar(0);
        xogo.pezas.forEach(p => { p.el.classList.remove('si'); caras(p.el, p.nome)(0); });
      },
      // Nube abre os cóbados
      entrar: () => { if (!quieto()) corpo.animate([{ transform: 'scale(.94, 1.03)' }, { transform: 'scale(.94, 1.03)', offset: .4 }, { transform: 'scale(1.045, .975)', offset: .7 }, { transform: 'none' }], { duration: 1500, easing: 'ease-in-out' }); },
      paso: n => {
        const ms = xogo.paso();
        if (n < 3) { g.en(ms + 1000, () => mirar(0)); return 0; }
        // Xa están todos: baixa a luz fría, sobe a morna e dormen
        g.rematar();
        g.en(ms + 1500, () => { mirar(2); xogo.pezas.forEach(p => caras(p.el, p.nome)(2)); });
        return ms + 1900;
      },
      extra: () => reactivar(paxina, 'respira'),
      propio: true
    };
  })($('.c-cobados'));

  // Van entrando pola tapa: cada visita dá un chouto e cae dentro
  escenas.entra = (paxina => {
    const g = guion();
    const nomes = ['cangrexo', 'zapatilla', 'gaivota'];
    const visitas = nomes.map(nome => actor(paxina, nome));
    const dentro = ['.crab-d', '.zapa-d', '.media'].map(selector => $(selector, paxina));
    const mirar = caras(paxina, 'nube');
    const [BX, RIM] = [590, 388];
    const ver = (el, valor) => { el.style.display = valor; };
    return {
      reiniciar: () => { g.esquecer(); [...visitas.map(({ el }) => el), ...dentro].forEach(el => ver(el, '')); visitas.forEach(visita => visita.pose(0)); mirar(0); },
      paso: n => {
        g.rematar();
        const [quen, onde] = [visitas[n - 1], dentro[n - 1]];
        const [x, y] = quen.poses[n - 1];
        const xiro = [16, -60, 168][n - 1];
        const chega = BX + [-102, -80, 92][n - 1];
        // Mentres choca, aínda está fóra
        ver(quen.el, 'inline');
        ver(onde, 'none');
        mirar(0);
        g.mover(quen.el, [{ transform: t(x, y) }, { transform: t(x, y + 3, 0, 1.12, .82), offset: .16 }, { transform: t((x + chega) / 2, RIM - 190, xiro * .5), offset: .62 }, { transform: t(chega, RIM - (n === 3 ? 230 : 120), xiro) }], { duration: 620, easing: 'cubic-bezier(.3, .6, .5, 1)' });
        g.en(600, () => {
          ver(quen.el, '');
          ver(onde, '');
          g.mover(onde, [{ transform: 'translateY(-150px)' }, { transform: 'translateY(22px) scale(1.05, .92)', offset: .38, easing: 'ease-out' }, { transform: 'translateY(-16px)', offset: .66 }, { transform: 'none' }], { duration: 620, easing: 'ease-in' });
          bater($('.caixa-p', paxina), 5);
          g.mover($('.bota-n', paxina), [{ transform: 'none' }, { transform: 'translateY(9px) scale(1.03, .96)', offset: .3 }, { transform: 'translateY(-12px)', offset: .6 }, { transform: 'none' }], 560);
          mirar(1);
          // E a cola avanza
          visitas.slice(n).forEach((visita, i) => {
            const [[a, b], [c]] = [visita.poses[n - 1], visita.poses[n]];
            visita.pose(n);
            const pasos = 4;
            g.mover(visita.el, Array.from({ length: pasos * 2 + 1 }, (_, k) => ({ transform: t(a + (c - a) * k / pasos / 2, b - (k % 2 ? 26 : 0), k % 4 === 1 ? -4 : k % 4 === 3 ? 4 : 0) })), { duration: 900, delay: 120 + i * 90, fill: 'backwards', easing: 'linear' });
          });
          if (n < 3) g.en(1100, () => mirar(0));
        });
        return n === 3 ? 1500 : 0;
      },
      extra: () => reactivar(paxina, 'patalea')
    };
  })($('.c-entra'));

  /* A man. Mantense enriba algo máis de medio segundo: a veta ondea, o oco énchese de cor e a cor vai polas fibras.
     Cada lectura deixa a súa; se se volve tocar, cambia. */
  escenas.man = (paxina => {
    const [lamina, tinta, onda] = [$('.lamina', paxina), $('.tinta-8', paxina), $('.onda-8', paxina)];
    const mirar = caras(paxina, 'nube');
    const [X, Y, AGARDA, R_MAN, R_TODO] = [600, 502, 680, 80, 1500];
    const CORES = ['#e77556', '#8fa56b', '#5f9fb0', '#e9ae3a', '#c96f86', '#3f7f83'];
    const fibras = $$('.fibra', paxina).map(el => ({ el, pts: el.getAttribute('d').slice(1).split('L').map(p => p.split(' ').map(Number)) }));
    const dedos = new Set();
    ollar(paxina, () => !feita(paxina));
    let [cheo, forza, viva, antes, soa, cor] = [0, 0, false, 0, false, 0];
    const pintar = k => libro.style.setProperty('--pintura', CORES[k % CORES.length]);
    const ondear = agora => fibras.forEach(({ el, pts }) => {
      el.setAttribute('d', `M${pts.map(([x, y]) => {
        const d = Math.hypot(x - X, (y - Y) * 1.15);
        return `${x} ${(y + forza * 11 * Math.sin(d / 34 - agora / 95) * Math.exp(-d / 330)).toFixed(1)}`;
      }).join('L')}`);
    });
    const encher = valor => {
      cheo = valor;
      tinta.setAttribute('r', (R_MAN * suave(valor)).toFixed(1));
    };
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes);
      antes = agora;
      if (quieto()) return;
      const apertan = dedos.size > 0 || soa;
      if (!feita(paxina)) {
        encher(limitar(cheo + (apertan ? dt / AGARDA : -dt / 420), 0, 1));
        if (cheo === 1) { soa = false; dar(paxina, true); }
      }
      const quere = apertan && !feita(paxina) ? 1 : 0;
      if (forza > .004 || quere) { forza += (quere - forza) * (1 - Math.exp(-dt / (quere ? 160 : 620))); ondear(agora); }
    };
    // Nos móbiles, manter o dedo non debe abrir ningún menú
    lamina.addEventListener('contextmenu', evento => evento.preventDefault());
    lamina.addEventListener('pointerdown', evento => {
      if (evento.button || feita(paxina)) return;
      dedos.add(evento.pointerId);
      paxina.classList.add('apertando');
      if (quieto()) dar(paxina, true);
    });
    const levantar = evento => { dedos.delete(evento.pointerId); if (!dedos.size) paxina.classList.remove('apertando'); };
    ['pointerup', 'pointercancel'].forEach(tipo => addEventListener(tipo, levantar));
    return {
      reiniciar: () => {
        dedos.clear();
        [soa, forza] = [false, 0];
        encher(0);
        ondear(0);
        onda.setAttribute('r', 0);
        mirar(0);
        pintar(cor);
      },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      boton: () => { if (quieto()) return dar(paxina); soa = true; paxina.classList.add('apertando'); },
      paso: () => {
        encher(1);
        mirar(1);
        paxina.classList.remove('apertando');
        forza = Math.max(forza, .9);
        animar(2600, t => onda.setAttribute('r', (R_TODO * t * t).toFixed(0)));
        cor += 1;
        return 1300;
      },
      extra: () => {
        // Outra man, outra cor
        pintar(cor);
        cor += 1;
        forza = quieto() ? 0 : 1;
        animar(420, t => encher(.35 + .65 * t));
        animar(1800, t => onda.setAttribute('r', (R_TODO * t * t).toFixed(0)));
      },
      propio: true
    };
  })($('.c-man'));

  escenas.fin = (paxina => {
    ollar(paxina);
    return { beiras: [.3, .24, .22, .1], extra: () => $$('.asomado > *', paxina).forEach((el, i) => { if (!quieto()) el.animate([{ translate: '0 0' }, { translate: '0 -9px', offset: .35 }, { translate: '0 2px', offset: .75 }, { translate: '0 0' }], { duration: 480, delay: i * 60, easing: 'ease-in-out' }); }) };
  })($('.c-fin'));

  // O dedo que remata un xesto aínda ten que levantarse: ese toque non conta coma outro
  Object.entries(escenas).filter(([, escena]) => escena.paso && escena.extra).forEach(([nome, escena]) => {
    const [paxina, { paso, extra }] = [$(`.c-${nome}`), escena];
    let [baixou, rematou] = [0, 0];
    $('.lamina', paxina).addEventListener('pointerdown', () => { baixou = performance.now(); }, true);
    escena.paso = (n, ...resto) => {
      if (n === Number(paxina.dataset.pasos)) rematou = performance.now();
      return paso(n, ...resto);
    };
    escena.extra = evento => { if (baixou > rematou) extra(evento); };
  });
  return escenas;
});
