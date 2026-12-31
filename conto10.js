/* As escenas de «A semente que medrou ao revés». O motor está en libro.js. */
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
  const soar = (paxina, nome) => {
    const son = $(`.son[data-son="${nome}"]`, paxina);
    if (son && !quieto()) son.animate([
      { opacity: 0, transform: 'scale(.3) rotate(-12deg)' }, { opacity: 1, transform: 'scale(1.14) rotate(3deg)', offset: .18 }, { opacity: 1, transform: 'none', offset: .3 },
      { opacity: 1, transform: 'none', offset: .7 }, { opacity: 0, transform: 'translateY(-14px) scale(.96)' }
    ], { duration: 1150, easing: 'ease-out' });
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
      move(dx, dy);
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

  // Portada: a cenoria rise e sacode a melena
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'tenrura') }))($('.c-cuberta'));

  // A semente vai da man ao burato; se cae fóra, volve á man
  escenas.planta = (paxina => {
    const g = guion();
    const semente = actor(paxina, 'semente');
    const cara = caras(paxina, 'semente');
    const [man, burato] = semente.poses;
    let onde = man;
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        onde = [man[0] + dx, Math.min(man[1] + dy, Math.abs(man[0] + dx - burato[0]) < 40 ? burato[1] : 404), limitar(dx / 8, -16, 16), man[3] * 1.08];
        semente.el.style.transform = t(...onde);
        cara(1);
      },
      solta: ben => {
        if (ben && Math.abs(onde[0] - burato[0]) < 92) return dar(paxina, true);
        g.mover(semente.el, [{ transform: t(...onde) }, { transform: t(...man) }], 420);
        semente.pose(0);
        cara(0);
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); onde = man; semente.pose(0); cara(0); },
      paso: (n, coaMan) => {
        g.rematar();
        const de = coaMan ? onde : man;
        const [voa, cae] = [coaMan ? 160 : 620, 420];
        cara(1);
        semente.pose(1);
        g.mover(semente.el, [
          { transform: t(...de), easing: 'ease-out' }, { transform: t(burato[0], Math.min(de[1], 300) + (coaMan ? 40 : 0), 20, de[3]), offset: voa / (voa + cae), easing: 'ease-in' },
          { transform: t(...burato.slice(0, 2), 0, 1.3) }
        ], { duration: voa + cae });
        g.en(voa + cae, () => { cara(2); paxina.classList.add('xa'); });
        return voa + cae + 700;
      },
      propio: true
    };
  })($('.c-planta'));

  // Apostan na orde que se queira. Quen toca fóra ou usa o botón, vai un por un
  escenas.apostas = (paxina => {
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    const cara = caras(paxina, 'semente');
    let [feitas, escollida] = [[], 0];
    $('.lamina', paxina).addEventListener('click', evento => {
      if (feita(paxina)) return;
      const k = Number(evento.target.closest('.maquina')?.dataset.maquina || 0);
      if (feitas.includes(k)) return;
      escollida = k;
      dar(paxina, true, evento);
    });
    return {
      reiniciar: () => {
        [feitas, escollida] = [[], 0];
        frases.forEach(frase => { frase.hidden = true; });
        estrelas.forEach(estrela => estrela.classList.remove('si'));
        cara(0);
      },
      paso: n => {
        const k = escollida || [1, 2, 3].find(i => !feitas.includes(i));
        escollida = 0;
        feitas.push(k);
        frases.forEach((frase, i) => { frase.hidden = i !== k - 1; });
        estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < feitas.length));
        paxina.classList.add(`v${k - 1}`);
        cara(n < 3 ? 1 : 2);
        if (n < 3) reactivar(paxina, 'treme');
        return n === 3 ? 1500 : 0;
      },
      extra: () => reactivar(paxina, 'treme'),
      propio: true
    };
  })($('.c-apostas'));

  // Mentres a regadeira está enriba da terra, vai botando auga; cada vez, a raíz baixa un pouco máis
  escenas.rega = (paxina => {
    const g = guion();
    const regadeira = actor(paxina, 'regadeira');
    const cara = caras(paxina, 'semente');
    const [chan, enriba] = regadeira.poses;
    let [onde, xiro, dentro, tanda] = [chan, 0, false, 0];
    const volver = () => {
      g.mover(regadeira.el, [{ transform: t(...onde) }, { transform: t(...chan) }], 480);
      regadeira.pose(0);
      [onde, dentro] = [chan, false];
    };
    // Cada vez que entra, bota auga; se queda enriba, segue botando
    const botar = () => { if (dentro && !feita(paxina)) dar(paxina, true); };
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        const [x, y] = [chan[0] + dx, Math.min(chan[1] + dy, chan[1])];
        const rega = Math.abs(x - enriba[0]) < 66 && y < 384;
        xiro = rega ? enriba[2] : mestura(xiro, 0, .4);
        onde = [x, y, xiro, chan[3]];
        regadeira.el.style.transform = t(...onde);
        const entra = rega && !dentro;
        dentro = rega;
        if (entra) botar();
      },
      solta: volver
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); tanda++; [onde, xiro, dentro] = [chan, 0, false]; regadeira.pose(0); cara(0); },
      paso: (n, coaMan) => {
        if (!coaMan) {
          g.rematar();
          g.mover(regadeira.el, [{ transform: t(...chan) }, { transform: t(...enriba), offset: .28 }, { transform: t(...enriba), offset: .74 }, { transform: t(...chan) }], 1500);
        }
        g.en(coaMan ? 0 : 400, () => reactivar(paxina, 'verte'));
        cara(n < 3 ? 1 : 2);
        const esta = ++tanda;
        if (coaMan && n < 3) agardar(1000, () => { if (esta === tanda) botar(); });
        if (n < 3) return 0;
        if (coaMan) g.en(800, volver);
        return 1700;
      },
      extra: () => { cara(2); reactivar(paxina, 'verte'); },
      propio: true
    };
  })($('.c-rega'));

  // Cada quen canta coma sabe, e a cada canción sae algo
  escenas.canta = (paxina => {
    const g = guion();
    const cantan = ['nena', 'gaivota', 'cangrexo'].map(quen => caras(paxina, quen));
    const cenoria = caras(paxina, 'cenoria');
    let volta = 0;
    const cantar = k => {
      cantan[k - 1](1);
      soar(paxina, k);
      reactivar(paxina, `toca${k}`);
      g.mover($(`.canta-${k}`, paxina), [{ transform: 'none' }, { transform: 'translateY(-12px) scale(.97, 1.05)', offset: .3 }, { transform: 'scale(1.04, .95)', offset: .6 }, { transform: 'translateY(-6px)', offset: .8 }, { transform: 'none' }], 900);
    };
    return {
      reiniciar: () => { g.esquecer(); volta = 0; cantan.forEach(poñer => poñer(0)); cenoria(0); },
      paso: n => {
        g.rematar();
        cantar(n);
        if (n < 3) { g.en(950, () => cantan[n - 1](0)); return 0; }
        cenoria(1);
        g.en(950, () => cantan.forEach(poñer => poñer(0)));
        return 1500;
      },
      extra: () => { g.rematar(); volta = volta % 3 + 1; const k = volta; cantar(k); g.en(950, () => cantan[k - 1](0)); }
    };
  })($('.c-canta'));

  // A lámina é o dobre de alta: o dedo empurra o xardín cara arriba e aparece o que hai debaixo
  escenas.baixa = (paxina => {
    const debuxo = $('.debuxo', paxina);
    const cae = Number(debuxo.dataset.cae);
    let [caixa, k, de, vez, andado] = [null, 0, 0, 0, 0];
    const poñer = valor => {
      k = valor;
      if (caixa) debuxo.setAttribute('viewBox', [caixa.x, caixa.y - cae * (1 - k), caixa.w, caixa.h].map(v => v.toFixed(1)).join(' '));
    };
    const levar = (a, ms) => {
      const [orixe, esta] = [k, ++vez];
      animar(ms, p => { if (esta === vez) poñer(mestura(orixe, a, suave(p))); });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; [de, andado] = [k, 0]; return true; },
      move: (dx, dy) => {
        andado = dy;
        poñer(limitar(de - dy / cae, 0, 1));
        if (k > .97) { soltar(); dar(paxina, true); }
      },
      // Quen tira cara abaixo para baixar tamén ten razón
      solta: ben => { if (ben && (k > .28 || andado > 90)) dar(paxina, true); else levar(0, 420); }
    });
    return {
      reiniciar: () => { soltar(); vez++; poñer(0); },
      encadrar: nova => { caixa = nova; poñer(k); },
      paso: () => { const ms = 300 + 1500 * (1 - k); levar(1, ms); return ms + 600; },
      frecha: d => { if (d > 0) dar(paxina); },
      propio: true
    };
  })($('.c-baixa'));

  // A punta vai rachando o teito canto máis se baixa o dedo
  escenas.salon = (paxina => {
    const g = guion();
    const sae = Number($('.debuxo', paxina).dataset.sae);
    const punta = $('.punta', paxina);
    let [k, de, vez, racha] = [0, 0, 0, 0];
    const poñer = valor => {
      k = valor;
      punta.style.transform = `translateY(${(-(sae + 40) * (1 - k)).toFixed(1)}px)`;
      paxina.classList.toggle('rompe', k > .04);
      const agora = Math.floor(k * 3);
      if (agora > racha) { reactivar(paxina, 'crebra'); if (agora === 1) soar(paxina, 1); }
      racha = Math.max(racha, agora);
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = k; return true; },
      move: (dx, dy) => { poñer(limitar(de + dy / (sae * 1.4), 0, 1)); if (k > .97) { soltar(); dar(paxina, true); } },
      solta: () => {}
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; racha = 0; poñer(0); },
      paso: () => {
        const [orixe, esta] = [k, ++vez];
        const ms = 200 + 1000 * (1 - k);
        animar(ms, p => { if (esta === vez) poñer(mestura(orixe, 1, suave(p))); });
        g.en(ms + 380, () => paxina.classList.add('xa'));
        return ms + 1700;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-salon'));

  // As follas estiran, pero a man esvara. Á terceira caen os tres
  escenas.tira = (paxina => {
    const g = guion();
    const mata = $('.mata-7', paxina);
    const quen = [1, 2, 3].map(k => $(`.tira-${k}`, paxina));
    const cara = caras(paxina, 'cenoria');
    let [forza, vez] = [0, 0];
    // De 0 a 1; canto máis se tira, máis custa
    const estirar = f => {
      forza = f;
      mata.style.transform = f ? `scale(${(1 - f * .16).toFixed(3)}, ${(1 + f * .44).toFixed(3)})` : '';
      [[-9, -20, -5], [7, -52, 0], [12, -9, 5]].forEach(([x, y, r], i) => { quen[i].style.transform = f ? `translate(${(x * f).toFixed(1)}px, ${(y * f).toFixed(1)}px) rotate(${(r * f * .3).toFixed(2)}deg)` : ''; });
    };
    const custa = d => 1 - Math.exp(-Math.max(0, d) / 130);
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; g.rematar(); return true; },
      move: (dx, dy) => {
        estirar(custa(-dy));
        cara(forza > .3 ? 1 : 0);
        if (dy < -210) { soltar(); dar(paxina, true); }
      },
      solta: ben => {
        if (ben && forza > .5) return dar(paxina, true);
        const [f, esta] = [forza, ++vez];
        cara(0);
        animar(260, p => { if (esta === vez) estirar(f * (1 - p)); });
      }
    });
    const esvarar = n => {
      const f = forza;
      estirar(0);
      g.mover(mata, [{ transform: `scale(${1 - f * .16}, ${1 + f * .44})` }, { transform: 'scale(1.16, .7) rotate(5deg)', offset: .2 }, { transform: 'scale(.94, 1.14) rotate(-5deg)', offset: .45 }, { transform: 'scale(1.04, .94) rotate(3deg)', offset: .7 }, { transform: 'none' }], 760);
      if (n === 3) {
        paxina.classList.add('xa');
        g.en(320, () => cara(2));
        return;
      }
      soar(paxina, n);
      quen.forEach((el, i) => g.mover(el, [{ transform: 'none' }, { transform: `translate(${[-16, 14, 12][i]}px, 5px) rotate(${[-7, 6, 5][i]}deg)`, offset: .3 }, { transform: 'none' }], 640));
      g.en(500, () => cara(0));
    };
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; estirar(0); cara(0); },
      paso: (n, coaMan) => {
        g.rematar();
        cara(1);
        if (coaMan) { esvarar(n); return n === 3 ? 1500 : 0; }
        const [f, esta] = [forza, ++vez];
        const ms = 480 + 120 * n;
        animar(ms, p => { if (esta === vez) estirar(mestura(f, 1, suave(p))); });
        g.en(ms, () => { vez++; esvarar(n); });
        return n === 3 ? ms + 1500 : 0;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => { cara(2); g.mover(mata, [{ transform: 'none' }, { transform: 'rotate(-9deg)', offset: .3 }, { transform: 'rotate(8deg)', offset: .65 }, { transform: 'none' }], 700); },
      propio: true
    };
  })($('.c-tira'));

  // Dous empuxóns que case non se notan e un terceiro que si
  escenas.empuxa = (paxina => {
    const g = guion();
    const [toupa, cenoria] = [actor(paxina, 'toupa'), actor(paxina, 'cenoria')];
    const [caraT, caraC] = [caras(paxina, 'toupa'), caras(paxina, 'cenoria')];
    const salto = ({ el, poses }, de, a, alto) => g.mover(el, [
      { transform: t(...poses[de]) }, { transform: t(poses[de][0], poses[de][1] + 9, 0, poses[de][3]), offset: .25 }, { transform: t(poses[a][0], poses[a][1] - alto, 0, poses[a][3]), offset: .6 }, { transform: t(...poses[a]) }
    ], 560);
    const voar = ({ el, poses }, alto) => {
      const [de, a] = [poses[2], poses[3]];
      g.mover(el, [
        { transform: t(...de), easing: 'cubic-bezier(.2, .6, .4, 1)' }, { transform: t(mestura(de[0], a[0], .35), a[1] - alto, a[2] * .45, mestura(de[3], a[3], .7)), offset: .45, easing: 'ease-in-out' },
        { transform: t(a[0], a[1] + 14, a[2] * 1.05, a[3] * 1.03), offset: .82 }, { transform: t(...a) }
      ], 1050);
    };
    return {
      reiniciar: () => { g.esquecer(); toupa.pose(0); cenoria.pose(0); caraT(0); caraC(0); },
      paso: n => {
        g.rematar();
        caraT(1);
        if (n < 3) {
          [toupa, cenoria].forEach(quen => { quen.pose(n); salto(quen, n - 1, n, 16); });
          caraC(1);
          soar(paxina, n);
          g.en(600, () => caraT(0));
          return 0;
        }
        g.mover(toupa.el, [{ transform: t(...toupa.poses[2]) }, { transform: t(toupa.poses[2][0], toupa.poses[2][1] + 14, 0, toupa.poses[2][3]) }], 380);
        g.en(380, () => {
          paxina.classList.add('xa');
          caraT(2);
          caraC(2);
          [toupa, cenoria].forEach(quen => quen.pose(3));
          voar(cenoria, 40);
          voar(toupa, 10);
        });
        g.en(1450, () => paxina.classList.add('pousada'));
        return 2300;
      },
      extra: () => reactivar(paxina, 'outra')
    };
  })($('.c-empuxa'));

  // Agora agardan todos mirando para abaixo. A cenoria é a única que se decata
  escenas.outra = (paxina => {
    const [amiga, semente] = [caras(paxina, 'cenoria'), caras(paxina, 'semente')];
    return {
      reiniciar: () => { amiga(0); semente(0); },
      paso: n => {
        amiga(n < 3 ? 1 : 2);
        semente(n < 3 ? 1 : 2);
        reactivar(paxina, 'meneo');
        return n === 3 ? 1900 : 0;
      },
      extra: () => reactivar(paxina, 'meneo')
    };
  })($('.c-outra'));

  // A última: todos seguen co ollo a quen toque a páxina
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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.1, .1, .27, .48] : [.42, .4, .22, .3]; },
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
