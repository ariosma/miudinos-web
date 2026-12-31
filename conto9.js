/* As escenas de «A nube que tragou un trono». O motor está en libro.js. */
'use strict';
escenasDoConto(({ $, $$, quieto, limitar, agardar, pausa, animar, suave, reactivar, punto, dar }) => {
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
    const soltar = () => { agarre = null; paxina.classList.remove('collendo'); };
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
      move(dx, dy, punto(paxina, evento), agarre);
      if (feita(paxina)) soltar();
    });
    ['pointerup', 'pointercancel'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { andado, q } = agarre;
      soltar();
      if (andado < 9 && tipo === 'pointerup') dar(paxina, false, q);
      else solta(tipo === 'pointerup');
    }));
    return soltar;
  };
  // Levar unha cousa ata o seu sitio: o trono á boca e a tirita onde toque. Se se solta lonxe, volve
  const levar = (paxina, g, nome, { preto = 90, achegar = () => {} }) => {
    const { el, poses, pose } = actor(paxina, nome);
    const [orixe, sitio] = poses;
    let [onde, collido] = [null, false];
    const falta = () => Math.hypot(onde[0] - sitio[0], onde[1] - sitio[1]);
    const soltar = arrastrar(paxina, {
      colle: q => { onde = null; collido = Math.hypot(q.x - orixe[0], q.y - orixe[1]) < 120; return true; },
      move: (dx, dy) => {
        if (!collido) return;
        onde = [orixe[0] + dx, orixe[1] + dy, orixe[2] * .4, orixe[3] * 1.05];
        el.style.transform = t(...onde);
        achegar(falta());
        if (falta() < preto * .45) dar(paxina, true);
      },
      solta: ben => {
        if (!onde) return;
        if (ben && falta() < preto) return dar(paxina, true);
        g.mover(el, [{ transform: t(...onde) }, { transform: t(...orixe) }], 380);
        pose(0);
        onde = null;
        achegar(Infinity);
      }
    });
    return {
      volver: () => { soltar(); onde = null; pose(0); },
      // Devolve canto tarda en chegar
      chegar: (coaMan, alto = 110) => {
        const de = coaMan && onde ? onde : orixe;
        const ms = coaMan ? 200 : 720;
        pose(1);
        g.mover(el, [{ transform: t(...de) }, ...(coaMan ? [] : [{ transform: t((de[0] + sitio[0]) / 2, Math.min(de[1], sitio[1]) - alto, -10, de[3]), offset: .5 }]), { transform: t(...sitio) }], { duration: ms, easing: 'cubic-bezier(.4, .1, .6, 1)' });
        onde = null;
        return ms;
      }
    };
  };
  const espremer = (g, el, ms = 620, k = 1) => g.mover(el, [
    { transform: 'none' }, { transform: `scale(${1 + .09 * k}, ${1 - .12 * k})`, offset: .22 }, { transform: `scale(${1 - .06 * k}, ${1 + .09 * k})`, offset: .5 }, { transform: `scale(${1 + .03 * k}, ${1 - .03 * k})`, offset: .76 }, { transform: 'none' }
  ], ms);
  const tremer = (g, el, forza, ms) => g.mover(el, Array.from({ length: 15 }, (_, i) => ({ transform: `translate(${((i % 2 ? 1 : -1) * forza * (1 - i / 14)).toFixed(1)}px, ${((i % 3 - 1) * forza * .7 * (1 - i / 14)).toFixed(1)}px)` })), { duration: ms, easing: 'linear' });

  // Portada: se se lle toca a barriga, rosma
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'rosma') }))($('.c-cuberta'));

  // O trono quere saír e hai que volver metelo na boca
  escenas.traga = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    const corpo = $('.flota', paxina);
    const trono = levar(paxina, g, 'trono', { preto: 120, achegar: d => cara(d < 190 ? 1 : 0) });
    return {
      reiniciar: () => { g.esquecer(); trono.volver(); cara(0); },
      paso: (n, coaMan) => {
        cara(1);
        const ms = trono.chegar(coaMan, 40);
        g.en(ms, () => { paxina.classList.add('xa'); cara(2); soar(paxina, 'gulp'); espremer(g, corpo, 760, 1.2); });
        return ms + 900;
      },
      extra: () => { g.rematar(); espremer(g, corpo); },
      propio: true
    };
  })($('.c-traga'));

  // Cada «nada» sae máis alto e con máis faíscas. Ao terceiro, a gaivota esperta
  escenas.nada = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    const [corpo, gaivota] = [$('.flota', paxina), $('.gaivota-2', paxina)];
    const dicir = n => { soar(paxina, n); reactivar(paxina, `z${n}`); };
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        cara(1);
        dicir(n);
        tremer(g, corpo, 3 * n, 520);
        if (n < 3) { g.en(760, () => cara(0)); return 0; }
        g.en(260, () => cara(2));
        g.en(420, () => {
          paxina.classList.add('xa');
          g.mover(gaivota, [{ transform: 'none' }, { transform: 'translateY(-46px) rotate(-8deg)', offset: .35 }, { transform: 'translateY(0) scale(1.1, .84)', offset: .72 }, { transform: 'none' }], 640);
        });
        return 1500;
      },
      extra: () => { g.rematar(); dicir(3); tremer(g, corpo, 8, 520); }
    };
  })($('.c-nada'));

  // Dáselle a volta á nube collendo por onde se queira, para un lado ou para o outro
  escenas.reves = (paxina => {
    const g = guion();
    const [cx, cy] = $('.debuxo', paxina).dataset.centro.split(' ').map(Number);
    const [roda, corpo] = [$('.xira', paxina), $('.hipo', paxina)];
    const cara = caras(paxina, 'nube');
    let [xiro, antes, vez] = [0, 0, 0];
    const poñer = v => { xiro = v; roda.style.transform = `translate(${cx}px, ${cy}px) rotate(${v.toFixed(1)}deg)`; };
    const ata = (v, ms, fin = () => {}) => {
      const [de, esta] = [xiro, ++vez];
      animar(ms, k => { if (esta === vez) poñer(mestura(de, v, suave(k))); }, () => { if (esta === vez) fin(); });
    };
    const angulo = q => Math.atan2(q.y - cy, q.x - cx) * 180 / Math.PI;
    const soltar = arrastrar(paxina, {
      colle: q => { vez++; antes = angulo(q); return true; },
      move: (dx, dy, q, agarre) => {
        const a = angulo(q);
        const paso = ((a - antes + 540) % 360) - 180;
        antes = a;
        if (agarre.andado < 9) return;
        cara(1);
        poñer(limitar(xiro + limitar(paso, -40, 40), -180, 180));
        if (Math.abs(xiro) > 138) dar(paxina, true);
      },
      solta: () => ata(0, 520, () => cara(0))
    });
    const hipar = () => { soar(paxina, 'hip'); reactivar(paxina, 'hipa'); };
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); cara(0); },
      paso: () => {
        const falta = 180 - Math.abs(xiro);
        const ms = 260 + falta * 5;
        cara(1);
        ata(xiro < 0 ? -180 : 180, ms);
        g.en(ms + 60, () => { reactivar(paxina, 'bebe'); paxina.classList.add('palla'); });
        g.en(ms + 1000, () => { paxina.classList.add('xa'); cara(2); reactivar(paxina, 'hipa'); });
        return ms + 1700;
      },
      extra: hipar,
      propio: true
    };
  })($('.c-reves'));

  // Unha, dúas e tres: a terceira pasa demasiado preto das faíscas
  escenas.ovellas = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    const ovellas = [0, 1, 2].map(k => actor(paxina, `ovella-${k}`));
    const durmida = [0, 1].map(k => caras(paxina, `ovella-${k}`));
    return {
      reiniciar: () => { g.esquecer(); cara(0); ovellas.forEach(ovella => ovella.pose(0)); durmida.forEach(poñer => poñer(0)); },
      paso: n => {
        g.rematar();
        const { el, poses: [de, a], pose } = ovellas[n - 1];
        const ms = 1150;
        pose(1);
        g.mover(el, [
          { transform: t(...de), easing: 'ease-in' }, { transform: `${t(...de)} scale(1.1, .8)`, offset: .14, easing: 'cubic-bezier(.2, .6, .5, 1)' },
          { transform: t(600, 292, 8, de[3]), offset: .52, easing: 'cubic-bezier(.5, 0, .8, .4)' }, { transform: `${t(...a)} scale(1.1, .82)`, offset: .9 }, { transform: t(...a) }
        ], ms);
        soar(paxina, n, 260);
        g.en(ms * .45, () => cara(1));
        if (n < 3) {
          g.en(ms * .8, () => cara(2));
          g.en(ms + 60, () => { durmida[n - 1](1); cara(0); });
          return 0;
        }
        g.en(ms * .5, () => { paxina.classList.add('xa'); reactivar(paxina, 'z3'); soar(paxina, 'bzz'); });
        g.en(ms * .85, () => cara(3));
        return ms + 700;
      },
      extra: () => reactivar(paxina, 'z3')
    };
  })($('.c-ovellas'));

  // A tirita vai á barriga, que é onde lle din
  escenas.tirita = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    const tirita = levar(paxina, g, 'tirita', { preto: 130 });
    return {
      reiniciar: () => { g.esquecer(); tirita.volver(); cara(0); },
      paso: (n, coaMan) => {
        const ms = tirita.chegar(coaMan);
        g.en(ms, () => { paxina.classList.add('xa'); cara(1); $$('.flota', paxina).forEach(el => espremer(g, el, 560, .5)); });
        return ms + 1000;
      },
      extra: () => reactivar(paxina, 'doe-moito'),
      propio: true
    };
  })($('.c-tirita'));

  // Incha mentres se mantén o dedo, e máis axiña se se estira cara a fóra
  escenas.sombra = (paxina => {
    const g = guion();
    const nube = actor(paxina, 'nube');
    const sombra = $('.sombra-v', paxina);
    const cara = caras(paxina, 'nube');
    let [chea, collido, viva, antes, vez] = [0, false, false, 0, 0];
    const poñer = v => {
      chea = limitar(v, 0, 1);
      nube.el.style.transform = t(...nube.poses[0].map((q, i) => mestura(q, nube.poses[1][i], chea)));
      sombra.style.opacity = (.52 * chea ** 1.4).toFixed(3);
      cara(chea < .06 ? 0 : chea < .99 ? 1 : 2);
      paxina.classList.toggle('escurece', chea > .5);
    };
    const chegou = () => { if (chea > .97 && !feita(paxina)) { soltar(); collido = false; dar(paxina, true); } };
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes) / 1000;
      antes = agora;
      if (!collido || quieto() || feita(paxina)) return;
      poñer(chea + dt * .34);
      chegou();
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; collido = true; return true; },
      move: (dx, dy, q, agarre) => {
        const d = Math.hypot(q.x - nube.poses[0][0], q.y - nube.poses[0][1]);
        agarre.d ??= d;
        if (d > agarre.d) poñer(chea + (d - agarre.d) / 520);
        agarre.d = d;
        chegou();
      },
      solta: () => { collido = false; }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; collido = false; poñer(0); },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      paso: () => {
        collido = false;
        const [de, esta] = [chea, ++vez];
        const ms = 200 + 1500 * (1 - de);
        // A empurróns, coma quen sopra nun globo
        animar(ms, k => { if (esta === vez) poñer(mestura(de, 1, limitar(k + Math.sin(k * Math.PI * 6) * .035 * (1 - k), 0, 1))); });
        g.en(ms, () => { poñer(1); espremer(g, $('.flota', paxina), 620, .5); });
        return ms + 700;
      },
      extra: () => { g.rematar(); espremer(g, $('.flota', paxina), 620, .5); },
      propio: true
    };
  })($('.c-sombra'));

  // Aquí o xesto é non facer nada: a nena senta, pasa un caracol e a nube empeza a tremer
  escenas.pregunta = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    const caracol = actor(paxina, 'caracol');
    return {
      reiniciar: () => { g.esquecer(); cara(0); caracol.pose(0); },
      paso: () => {
        const [de, a] = caracol.poses;
        g.mover($('.senta-n', paxina), [{ transform: 'translateY(-44px)' }, { transform: 'translateY(0) scale(1.06, .92)', offset: .7 }, { transform: 'none' }], 420);
        caracol.pose(1);
        g.mover(caracol.el, [{ transform: t(...de) }, { transform: t(...a) }], { duration: 3600, easing: 'linear' });
        g.en(900, () => cara(1));
        g.en(2300, () => { cara(2); paxina.classList.add('xa'); });
        return 3300;
      },
      extra: () => { g.rematar(); tremer(g, $('.treme-n', paxina), 6, 520); }
    };
  })($('.c-pregunta'));

  // Dous apertóns, e ao terceiro sae
  escenas.trono = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'nube');
    const [corpo, debuxo] = [$('.preme', paxina), $('.debuxo', paxina)];
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        cara(n === 1 ? 1 : 2);
        espremer(g, corpo, 700, n);
        if (n < 3) { soar(paxina, n); return 0; }
        g.en(620, () => { paxina.classList.add('xa'); cara(3); tremer(g, debuxo, 15, 1000); });
        g.en(640, () => g.mover(corpo, [{ transform: 'scale(1.2, .74)' }, { transform: 'scale(.9, 1.16)', offset: .25 }, { transform: 'scale(1.06, .95)', offset: .6 }, { transform: 'none' }], 800));
        return 2500;
      },
      extra: () => { g.rematar(); reactivar(paxina, 'outra'); espremer(g, corpo, 620, 1.2); tremer(g, debuxo, 8, 560); }
    };
  })($('.c-trono'));

  // A mesma tirita, agora no pé que era
  escenas.pe = (paxina => {
    const g = guion();
    const [cara, caraAvion] = [caras(paxina, 'nube'), caras(paxina, 'avion')];
    const tirita = levar(paxina, g, 'tirita', { preto: 62 });
    return {
      reiniciar: () => { g.esquecer(); tirita.volver(); cara(0); caraAvion(0); },
      paso: (n, coaMan) => {
        const ms = tirita.chegar(coaMan, 40);
        g.en(ms, () => { paxina.classList.add('xa'); cara(1); caraAvion(1); });
        return ms + 1300;
      },
      extra: () => { g.rematar(); espremer(g, $('.ri-n', paxina), 560, .7); },
      propio: true
    };
  })($('.c-pe'));

  // A última: todos calados e sen perder de vista a quen ten que tronar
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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.08, .08, .27, .52] : [.44, .36, .2, .3]; },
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
