/* As escenas de «A nota que escapou da canción». O motor está en libro.js. */
'use strict';
escenasDoConto(({ $, $$, quieto, limitar, agardar, pausa, animar, suave, mola, reactivar, punto, dar }) => {
  const escenas = {};
  const feita = paxina => paxina.classList.contains('feito');
  const mestura = (a, b, k) => a + (b - a) * k;

  /* O guion dun paso: o que se move e o que cambia ao cabo dun anaco. Se chega o paso seguinte antes de tempo,
     o que faltaba remátase de golpe e nada queda a medias. */
  const guion = () => {
    let [pendentes, movementos, apuro] = [[], [], false];
    const baleirar = facer => {
      const [p, m] = [pendentes, movementos];
      [pendentes, movementos] = [[], []];
      m.forEach(movemento => movemento.cancel());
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
  const soar = (paxina, nome, atraso = 0) => {
    const son = $(`.son[data-son="${nome}"]`, paxina);
    if (son && !quieto()) son.animate([
      { opacity: 0, transform: 'scale(.3) rotate(-12deg)' }, { opacity: 1, transform: 'scale(1.14) rotate(3deg)', offset: .18 }, { opacity: 1, transform: 'none', offset: .3 },
      { opacity: 1, transform: 'none', offset: .7 }, { opacity: 0, transform: 'translateY(-14px) scale(.96)' }
    ], { duration: 1150, delay: atraso, easing: 'ease-out' });
  };
  // Quen se move por unha lámina: as poses e as caras veñen xa no debuxo
  const t = (x, y, r = 0, e = 1) => `translate(${x}px, ${y}px) rotate(${r}deg) scale(${e})`;
  const actor = (paxina, nome) => {
    const el = $(`[data-actor="${nome}"]`, paxina);
    const poses = el.dataset.poses.split(';').map(pose => pose.split(' ').map(Number));
    return { el, poses, pose: i => { el.style.transform = t(...poses[i]); } };
  };
  const caras = (base, quen) => {
    const lista = [...$(`[data-caras="${quen}"]`, base).children];
    return i => lista.forEach((cara, k) => { cara.style.display = k === i ? '' : 'none'; });
  };
  // O dedo colle e solta; a escena só di que fai con canto se moveu, en unidades da lámina
  const arrastrar = (paxina, { colle = () => true, move, solta }) => {
    const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
    let agarre = null;
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button || agarre) return;
      const q = punto(paxina, evento);
      if (!colle(q)) return;
      agarre = { id: evento.pointerId, x: evento.clientX, y: evento.clientY, q, andado: 0 };
      lamina.setPointerCapture(evento.pointerId);
      paxina.classList.add('collendo');
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const e = debuxo.getScreenCTM().a;
      const [dx, dy] = [(evento.clientX - agarre.x) / e, (evento.clientY - agarre.y) / e];
      agarre.andado = Math.max(agarre.andado, Math.hypot(dx, dy));
      move(dx, dy, punto(paxina, evento), agarre, evento);
      if (feita(paxina)) soltar();
    });
    const soltar = () => { agarre = null; paxina.classList.remove('collendo'); };
    ['pointerup', 'pointercancel'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { andado, q } = agarre;
      soltar();
      if (andado < 9 && tipo === 'pointerup') dar(paxina, false, q);
      else solta(tipo === 'pointerup');
    }));
    return soltar;
  };

  // Cantar: as notas soan unha tras outra. Cada unha acende a súa sílaba (.t1, .t2…) e abre a boca
  const TS = [1, 2, 3, 4, 5].map(k => `t${k}`);
  const calar = (paxina, bocas) => { paxina.classList.remove(...TS); bocas.forEach(boca => boca(0)); };
  const cantar = (g, paxina, bocas, de, cada, ata = bocas.length) => {
    bocas.slice(0, ata).forEach((boca, i) => g.en(de + i * cada, () => { paxina.classList.add(TS[i]); boca(1); }));
    return de + ata * cada;
  };
  const voar = (g, el, de, a, alto, ms, easing = 'ease-in-out') => g.mover(el, [{ transform: t(...de) }, { transform: t((de[0] + a[0]) / 2, Math.min(de[1], a[1]) - alto, (de[2] + a[2]) / 2 - 8, (de[3] + a[3]) / 2), offset: .5 }, { transform: t(...a) }], { duration: ms, easing });

  // Levar a nota co dedo ata o seu sitio; se queda lonxe, volve
  const levar = (paxina, g, nota) => {
    const [ox, oy, raio] = $('.debuxo', paxina).dataset.onde.split(' ').map(Number);
    let onde = null;
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        const [x, y, , e] = nota.poses[0];
        onde = [limitar(x + dx, 200, 1000), limitar(y + dy, 180, 660), limitar(dx * .05, -10, 10), e * 1.05];
        nota.el.style.transform = t(...onde);
      },
      solta: ben => {
        if (!onde) return;
        if (ben && Math.hypot(onde[0] - ox, onde[1] - oy) < raio) return dar(paxina, true);
        g.mover(nota.el, [{ transform: t(...onde) }, { transform: t(...nota.poses[0]) }], 420);
        nota.pose(0);
        onde = null;
      }
    });
    return {
      reiniciar: () => { soltar(); onde = null; nota.pose(0); },
      // Devolve canto tarda en chegar
      chegar: () => {
        const [de, ms] = onde ? [onde, 220] : [nota.poses[0], 760];
        voar(g, nota.el, de, nota.poses[1], onde ? 0 : 60, ms);
        nota.pose(1);
        onde = null;
        return quieto() ? 0 : ms;
      }
    };
  };

  // Portada: dá un brinco máis
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'tenrura') }))($('.c-cuberta'));

  // Dous folgos e, ao terceiro, toca a banda enteira
  escenas.cancion = (paxina => {
    const g = guion();
    const [gaita, gaivota] = ['gaita', 'gaivota'].map(quen => caras(paxina, quen));
    const bocas = ['n1', 'n2', 'n3', 'n4', 'nota'].map(quen => caras(paxina, quen));
    const tocar = de => { calar(paxina, bocas); reactivar(paxina, 'toca'); return cantar(g, paxina, bocas, de, 330); };
    return {
      reiniciar: () => { g.esquecer(); calar(paxina, bocas); gaita(0); gaivota(0); },
      paso: n => {
        g.rematar();
        if (n < 3) { gaita(1); gaivota(n); soar(paxina, n); return 0; }
        gaita(2);
        gaivota(3);
        return tocar(120) + 500;
      },
      extra: () => { g.rematar(); tocar(0); }
    };
  })($('.c-cancion'));

  // As raias do papel estíranse coma goma ata que a nota solta
  escenas.despega = (paxina => {
    const g = guion();
    const nota = actor(paxina, 'nota');
    const cara = caras(paxina, 'nota');
    const gomas = $$('.goma', paxina);
    const [x, y] = $('.debuxo', paxina).dataset.nota.split(' ').map(Number);
    let [onde, vez] = [[0, 0], 0];
    const poñer = (dx, dy) => {
      onde = [dx, dy];
      const forza = Math.hypot(dx, dy);
      const xunta = Math.min(1, forza / 90);
      nota.el.style.transform = t(x + dx, y + dy, limitar(dx * .08, -14, 14), nota.poses[0][3]);
      gomas.forEach((goma, k) => {
        const alto = y + (k - 2) * 38;
        const [px, py] = [x + dx, mestura(alto + dy, y + dy + (k - 2) * 15, xunta)];
        goma.setAttribute('d', [x - 80, alto, x - 80 + (px - x + 80) * .4, alto, px, py, px + (x + 80 - px) * .6, alto, x + 80, alto].map(v => v.toFixed(1)).join(' ').replace(/^(\S+ \S+) (\S+ \S+ \S+ \S+) (\S+ \S+ \S+ \S+)$/, 'M$1Q$2Q$3'));
        goma.style.strokeWidth = (5 - Math.min(2.6, forza / 60)).toFixed(1);
      });
    };
    const volver = () => {
      const [[dx, dy], esta] = [onde, ++vez];
      animar(620, k => { if (esta === vez) { const q = 1 - mola(k); poñer(dx * q, dy * q); } }, () => { if (esta === vez) { poñer(0, 0); cara(0); } });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; cara(1); return true; },
      move: (dx, dy) => {
        // Canto máis se tira, máis custa
        const forza = Math.hypot(dx, dy);
        const q = forza ? Math.min(forza * .72, 170) / forza : 0;
        poñer(dx * q, dy * q);
        if (forza > 165) { soltar(); dar(paxina, true); }
      },
      solta: volver
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; cara(0); poñer(0, 0); },
      paso: (n, coaMan) => {
        const esta = ++vez;
        const ceder = coaMan || quieto() ? 0 : 900;
        cara(1);
        if (ceder) { const [dx, dy] = onde; animar(ceder, k => { if (esta === vez) poñer(mestura(dx, 128, suave(k)), mestura(dy, 22, suave(k)) + Math.sin(k * 40) * 3 * k); }); }
        g.en(ceder, () => {
          vez++;
          const de = [x + onde[0], y + onde[1], 8, nota.poses[0][3]];
          paxina.classList.add('xa');
          cara(2);
          voar(g, nota.el, de, nota.poses[1], 60, 900, 'cubic-bezier(.3, .6, .5, 1)');
          nota.pose(1);
        });
        return ceder + 1100;
      },
      extra: () => { if (!quieto()) nota.el.animate([{ translate: '0 0' }, { translate: '0 -22px', offset: .4 }, { translate: '0 0' }], { duration: 500, easing: 'ease-out' }); },
      propio: true
    };
  })($('.c-despega'));

  // Tres veces tocan e tres veces tropeza o polbo, sempre ao chegar ao oco
  escenas.oco = (paxina => {
    const g = guion();
    const [polbo, pandeireta] = ['polbo', 'pandeireta'].map(quen => actor(paxina, quen));
    const [cara, gaita, cangrexo] = ['polbo', 'gaita', 'cangrexo'].map(quen => caras(paxina, quen));
    const bocas = [1, 2, 3, 4].map(k => caras(paxina, `n${k}`));
    const tropezar = forza => [polbo, pandeireta].forEach(({ el, poses: [[x, y, , e]] }, i) => {
      const xiro = r => ({ transform: `${t(x + r * 1.1, y - Math.abs(r) * (i ? 1.3 : .2), r * (i ? 2 : 1), e)}` });
      g.mover(el, [xiro(0), { ...xiro(-forza), offset: .2 }, { ...xiro(forza * .7), offset: .45 }, { ...xiro(-forza * .35), offset: .7 }, xiro(0)], 640);
    });
    return {
      reiniciar: () => { g.esquecer(); calar(paxina, bocas); [cara, gaita, cangrexo].forEach(poñer => poñer(0)); polbo.pose(0); pandeireta.pose(0); },
      paso: n => {
        g.rematar();
        calar(paxina, bocas);
        [cara, gaita].forEach(poñer => poñer(0));
        reactivar(paxina, 'toca');
        const cae = cantar(g, paxina, bocas, 0, n < 3 ? 150 : 260);
        g.en(cae, () => {
          paxina.classList.add('t5');
          cara(1);
          gaita(1);
          if (n < 3) { tropezar(n * 13); soar(paxina, n); return; }
          paxina.classList.add('xa');
          cara(2);
          cangrexo(1);
          g.mover(polbo.el, [{ transform: t(...polbo.poses[0]) }, { transform: t(polbo.poses[0][0] + 20, 640, 16, 1.1), offset: .3 }, { transform: t(...polbo.poses[1]) }], { duration: 620, easing: 'ease-in' });
          voar(g, pandeireta.el, pandeireta.poses[0], [...pandeireta.poses[1].slice(0, 2), 368, 1], 150, 900);
          polbo.pose(1);
          pandeireta.pose(1);
        });
        return cae + 1200;
      },
      extra: () => { g.rematar(); calar(paxina, bocas); g.en(cantar(g, paxina, bocas, 60, 200), () => paxina.classList.add('t5')); }
    };
  })($('.c-oco'));

  // Pendurada do rizo, a nota é unha pinga
  escenas.billa = (paxina => {
    const g = guion();
    const nota = actor(paxina, 'nota');
    const [cara, can] = [caras(paxina, 'nota'), caras(paxina, 'can')];
    const man = levar(paxina, g, nota);
    return {
      reiniciar: () => { g.esquecer(); man.reiniciar(); cara(0); can(0); },
      paso: () => {
        const ms = man.chegar();
        g.en(ms, () => { paxina.classList.add('xa'); cara(1); });
        g.en(ms + 1450, () => can(1));
        return ms + 2000;
      },
      extra: () => { if (!quieto()) $('.can', paxina).animate([0, -5, 5, -3, 0].map(r => ({ transform: `rotate(${r}deg)` })), 420); },
      propio: true
    };
  })($('.c-billa'));

  // Dous timbrazos e, no terceiro, a curva
  escenas.timbre = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nota');
    const soaElla = () => { reactivar(paxina, 'rin'); cara(1); };
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        soaElla();
        if (n < 3) { soar(paxina, n); g.en(700, () => cara(0)); return 0; }
        g.en(420, () => paxina.classList.add('xa'));
        g.en(900, () => cara(2));
        return 1600;
      },
      extra: () => reactivar(paxina, 'rin')
    };
  })($('.c-timbre'));

  // A folla abre co dedo, na mesma perspectiva ca `folla` en libro.py
  escenas.bisagra = (paxina => {
    const g = guion();
    const ABERTA = Number($('.debuxo', paxina).dataset.aberta);
    const folla = $('.folla3d', paxina);
    const [x0, cx, cy, dist] = folla.dataset.camara.split(' ').map(Number);
    const pezas = $$('path', folla).map(el => ({ el, grosor: Number(el.dataset.g), uv: el.dataset.uv.split(' ').map(Number) }));
    const cara = caras(paxina, 'nota');
    let [angulo, de, renxe, vez] = [0, 0, false, 0];
    const poñer = graos => {
      angulo = graos;
      const [c, s] = [Math.cos(graos * Math.PI / 180), Math.sin(graos * Math.PI / 180)];
      pezas.forEach(({ el, grosor, uv }) => {
        let d = '';
        for (let i = 0; i < uv.length; i += 2) {
          const k = dist / (dist - uv[i] * s - grosor * c);
          d += `${i ? 'L' : 'M'}${(cx + (x0 + uv[i] * c - grosor * s - cx) * k).toFixed(1)} ${(cy + (uv[i + 1] - cy) * k).toFixed(1)}`;
        }
        el.setAttribute('d', `${d}Z`);
      });
    };
    const mover = (a, ms) => { const [orixe, esta] = [angulo, ++vez]; animar(ms, k => { if (esta === vez) poñer(mestura(orixe, a, suave(k))); }); };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = angulo; renxe = false; return true; },
      move: dx => {
        if (!renxe && Math.abs(dx) > 14) { renxe = true; cara(1); soar(paxina, 'range'); reactivar(paxina, 'queixa'); }
        poñer(limitar(de + Math.abs(dx) * .42, 0, ABERTA));
        if (angulo > ABERTA - 4) { soltar(); dar(paxina, true); }
      },
      solta: () => { cara(0); mover(0, 420); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; cara(0); poñer(0); },
      paso: () => {
        const ms = quieto() ? 0 : 200 + 1000 * (1 - angulo / ABERTA);
        cara(1);
        reactivar(paxina, 'queixa');
        mover(ABERTA, ms);
        g.en(ms, () => { paxina.classList.add('xa'); cara(2); });
        return ms + 1300;
      },
      extra: () => reactivar(paxina, 'queixa'),
      propio: true
    };
  })($('.c-bisagra'));

  // Cantan todos, un tras outro, e ao final mírana a ela
  escenas.paxaros = (paxina => {
    const g = guion();
    const nota = actor(paxina, 'nota');
    const cara = caras(paxina, 'nota');
    const paxaros = [1, 2, 3, 4].map(k => caras(paxina, `p${k}`));
    const man = levar(paxina, g, nota);
    const coro = de => {
      calar(paxina, paxaros);
      const fin = cantar(g, paxina, paxaros, de, 330);
      g.en(fin + 200, () => { paxaros.forEach(poñer => poñer(2)); cara(2); });
      return fin + 200;
    };
    return {
      reiniciar: () => { g.esquecer(); man.reiniciar(); calar(paxina, paxaros); cara(0); },
      paso: () => {
        const ms = man.chegar();
        g.en(ms, () => { paxina.classList.add('xa'); cara(1); });
        return coro(ms + 260) + 500;
      },
      extra: () => { g.rematar(); cara(1); coro(0); },
      propio: true
    };
  })($('.c-paxaros'));

  // O telón sobe co dedo; se se solta antes de tempo, cae
  escenas.telon = (paxina => {
    const g = guion();
    const telon = $('.telon', paxina);
    const gaita = caras(paxina, 'gaita');
    const bocas = [1, 2, 3, 4].map(k => caras(paxina, `n${k}`));
    const ARRIBA = -640;
    let [altura, de, vez] = [0, 0, 0];
    const poñer = v => { altura = v; telon.style.transform = `translateY(${v.toFixed(1)}px)`; };
    const mover = (a, ms) => { const [orixe, esta] = [altura, ++vez]; animar(ms, k => { if (esta === vez) poñer(mestura(orixe, a, suave(k))); }); };
    const tocar = ms => { calar(paxina, bocas); gaita(0); const fin = cantar(g, paxina, bocas, ms, 380); g.en(fin, () => gaita(1)); return fin; };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = altura; return true; },
      move: (dx, dy) => {
        poñer(limitar(de + dy * 1.25, ARRIBA, 0));
        if (altura < -330) { soltar(); dar(paxina, true); }
      },
      solta: () => mover(0, 420)
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); calar(paxina, bocas); gaita(0); },
      paso: () => {
        const ms = quieto() ? 0 : 300 + 900 * (1 - altura / ARRIBA);
        mover(ARRIBA, ms);
        g.en(ms, () => paxina.classList.add('xa'));
        return tocar(ms + 500) + 300;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => { g.rematar(); tocar(0); },
      propio: true
    };
  })($('.c-telon'));

  // Sae da boca de quen le: vén de abaixo, de fóra da páxina, e encaixa no oco
  escenas.canta = (paxina => {
    const g = guion();
    const nota = actor(paxina, 'nota');
    const cara = ['polbo', 'gaita', 'cangrexo'].map(quen => caras(paxina, quen));
    return {
      reiniciar: () => { g.esquecer(); nota.pose(0); cara.forEach(poñer => poñer(0)); },
      paso: () => {
        const [de, a] = nota.poses;
        g.mover(nota.el, [{ transform: t(...de) }, { transform: t(a[0] + 20, a[1] - 46, 9, a[3] * 1.08), offset: .62 }, { transform: t(a[0], a[1] + 6, -2, a[3] * .98), offset: .82 }, { transform: t(...a) }], { duration: 950, easing: 'cubic-bezier(.3, .6, .4, 1)' });
        nota.pose(1);
        g.en(480, () => cara.forEach(poñer => poñer(1)));
        return 1400;
      },
      extra: () => { if (!quieto()) nota.el.animate([{ translate: '0 0' }, { translate: '0 -30px', offset: .4 }, { translate: '0 4px', offset: .8 }, { translate: '0 0' }], { duration: 560, easing: 'ease-in-out' }); }
    };
  })($('.c-canta'));

  // A última: a banda agarda e non perde de vista a quen ten que cantar
  escenas.fin = (paxina => {
    const lamina = $('.lamina', paxina);
    const ollos = $$('.meniñas[data-ollos]', paxina).map(el => ({ el, d: el.dataset.ollos.split(' ').map(Number) }));
    ['pointermove', 'pointerdown'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (quieto()) return;
      ollos.forEach(({ el, d: [x, y, dx, dy, r] }) => {
        const matriz = el.parentNode.getScreenCTM();
        if (!matriz) return;
        const q = new DOMPoint(evento.clientX, evento.clientY).matrixTransform(matriz.inverse());
        const [a, b] = [q.x - x, q.y - y];
        const canto = r * .42 / (Math.hypot(a, b) || 1);
        el.style.transform = `translate(${(a * canto - dx).toFixed(1)}px, ${(b * canto - dy).toFixed(1)}px)`;
      });
    }));
    return {
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.1, .1, .2, .4] : [.3, .36, .07, .1]; },
      reiniciar: () => ollos.forEach(({ el }) => { el.style.transform = ''; })
    };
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
