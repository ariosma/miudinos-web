/* As escenas de «A sombra que non quixo erguerse». O motor está en libro.js. */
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
  const choutar = (g, el) => g.mover(el, [{ transform: 'none' }, { transform: 'translateY(-26px) rotate(-3deg)', offset: .4 }, { transform: 'scale(1.06, .9)', offset: .76 }, { transform: 'none' }], 560);
  // O dedo colle e solta; a escena só di que fai con canto se moveu, en unidades da lámina
  const arrastrar = (paxina, { colle = () => true, move, solta }) => {
    const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
    let agarre = null;
    const soltar = () => { agarre = null; paxina.classList.remove('collendo'); };
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button || agarre) return;
      const q = punto(paxina, evento);
      if (!colle(q)) return;
      agarre = { id: evento.pointerId, x: evento.clientX, y: evento.clientY, andado: 0 };
      lamina.setPointerCapture(evento.pointerId);
      paxina.classList.add('collendo');
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const e = debuxo.getScreenCTM().a;
      const [dx, dy] = [(evento.clientX - agarre.x) / e, (evento.clientY - agarre.y) / e];
      agarre.andado = Math.max(agarre.andado, Math.hypot(dx, dy));
      if (agarre.andado < 9) return;
      move(dx, dy);
      if (feita(paxina)) soltar();
    });
    ['pointerup', 'pointercancel'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { andado } = agarre;
      soltar();
      if (andado < 9 && tipo === 'pointerup') dar(paxina);
      else solta?.(tipo === 'pointerup');
    }));
    return soltar;
  };
  // Un percorrido de 0 a 1 que leva o dedo e que, co botón, vai só ata o final. Se se solta no medio, alí queda
  const percorrido = (paxina, { canto, poñer }) => {
    let [k, de, vez] = [0, 0, 0];
    const ir = v => { k = v; poñer(v); };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = k; return true; },
      move: (dx, dy) => {
        ir(limitar(de + canto(dx, dy), 0, 1));
        if (k > .97) { soltar(); dar(paxina, true); }
      }
    });
    return {
      reiniciar: () => { vez++; soltar(); ir(0); },
      rematar: ms => {
        const [a, esta] = [k, ++vez];
        const canto_ = Math.max(120, ms * (1 - a));
        animar(canto_, v => { if (esta === vez) ir(mestura(a, 1, suave(v))); });
        return canto_;
      }
    };
  };
  // Tomba unha sombra no chan: kx, cara a un lado; ky, cara a nós. As mesmas contas ca `bota` en conto13.py
  const tombar = (el, kx, ky) => {
    const [e, [wx, wy]] = [Number(el.dataset.e), el.dataset.w.split(' ').map(Number)];
    el.style.transform = `matrix(${[wx, wy, -kx, -ky].map(v => (v * e).toFixed(3)).join(', ')}, 0, 0)`;
  };

  // Portada: se a tocan, a sombra ronca
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'outra') }))($('.c-cuberta'));

  // Tírase da perna, estira coma unha goma e volve para a cama
  escenas.cama = (paxina => {
    const g = guion();
    const [perna, pe] = [$('.perna-s', paxina), $('.pe-s', paxina)];
    const cara = caras(paxina, 'sombra');
    const [ax, ay, rx, ry] = [648, 484, 690, 462];
    let [x, y, vez] = [rx, ry, 0];
    const poñer = (a, b) => {
      [x, y] = [a, b];
      const d = Math.hypot(x - ax, y - ay);
      const [mx, my] = [mestura(ax, x, .5), Math.min(ay, y) - 6 + Math.min(26, d * .06)];
      perna.setAttribute('d', `M${ax} ${ay}Q${mx.toFixed(1)} ${my.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}`);
      perna.setAttribute('stroke-width', limitar(27 - d * .05, 11, 25).toFixed(1));
      pe.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) rotate(${limitar(Math.atan2(y - my, x - mx) * 180 / Math.PI + 12, -40, 60).toFixed(1)}deg)`;
    };
    const volver = () => {
      const [a, b, esta] = [x, y, ++vez];
      animar(720, k => { if (esta === vez) poñer(mestura(a, rx, mola(k)), mestura(b, ry, mola(k))); }, () => { if (esta === vez) poñer(rx, ry); });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; return true; },
      move: (dx, dy) => {
        cara(1);
        poñer(limitar(rx + dx, 660, 930), limitar(ry + dy, 250, 660));
        if (Math.hypot(x - rx, y - ry) > 190) { soltar(); dar(paxina, true); }
      },
      solta: ben => { if (ben && Math.hypot(x - rx, y - ry) > 80) return dar(paxina, true); volver(); cara(0); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(rx, ry); cara(0); },
      paso: (n, coaMan) => {
        g.rematar();
        cara(1);
        const ms = coaMan ? 0 : 520;
        if (!coaMan) {
          const [a, b, esta] = [x, y, ++vez];
          animar(ms, k => { if (esta === vez) poñer(mestura(a, 850, suave(k)), mestura(b, 400, suave(k))); });
        }
        soar(paxina, n);
        g.en(ms + 60, volver);
        if (n < 2) { g.en(ms + 900, () => cara(0)); return 0; }
        g.en(ms + 520, () => paxina.classList.add('xa'));
        return ms + 1200;
      },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-cama'));

  // Cada un di o que lle falta. Pódense tocar en calquera orde; co botón, van un por un
  escenas.rua = (paxina => {
    const g = guion();
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    let [feitos, escollido] = [[], 0];
    $('.lamina', paxina).addEventListener('click', evento => {
      if (feita(paxina)) return;
      const k = Number(evento.target.closest('.quen')?.dataset.quen || 0);
      if (feitos.includes(k)) return;
      escollido = k;
      dar(paxina, true, evento);
    });
    return {
      reiniciar: () => { g.esquecer(); [feitos, escollido] = [[], 0]; frases.forEach(frase => { frase.hidden = true; }); estrelas.forEach(estrela => estrela.classList.remove('si')); },
      paso: n => {
        g.rematar();
        const k = escollido || [1, 2, 3].find(i => !feitos.includes(i));
        escollido = 0;
        feitos.push(k);
        paxina.classList.add(`v${k}`);
        frases.forEach((frase, i) => { frase.hidden = i !== k - 1; });
        estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < feitos.length));
        choutar(g, $(`.bota-${k}`, paxina));
        return n === 3 ? 1500 : 0;
      },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-rua'));

  // A sombra lévase aos pés da nena; en canto a ten posta, a nena sobe
  escenas.gaivota = (paxina => {
    const g = guion();
    const [sombra, nena] = [actor(paxina, 'emprestada'), actor(paxina, 'nena')];
    const [px, py] = nena.poses[0];
    let onde = sombra.poses[0];
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        const [x, y] = sombra.poses[0];
        onde = [x + dx, y + dy];
        sombra.el.style.transform = t(...onde);
        if (Math.hypot(onde[0] - px, onde[1] - py) < 34) { soltar(); dar(paxina, true); }
      },
      solta: ben => {
        if (ben && Math.hypot(onde[0] - px, onde[1] - py) < 120) return dar(paxina, true);
        g.mover(sombra.el, [{ transform: t(...onde) }, { transform: t(...sombra.poses[0]) }], 420);
        onde = sombra.poses[0];
        sombra.pose(0);
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); onde = sombra.poses[0]; sombra.pose(0); nena.pose(0); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 160 : 800;
        g.mover(sombra.el, [{ transform: t(...onde) }, { transform: t(px, py) }], ms);
        sombra.el.style.transform = t(px, py);
        g.en(ms, () => {
          paxina.classList.add('xa');
          const voar = { duration: 1300, easing: 'cubic-bezier(.4, 0, .2, 1)' };
          g.mover(nena.el, [{ transform: t(px, py) }, { transform: `${t(px, py)} scale(1.06, .9)`, offset: .16 }, { transform: t(...nena.poses[1]) }], voar);
          g.mover(sombra.el, [{ transform: t(px, py) }, { transform: t(px, py), offset: .16 }, { transform: t(...sombra.poses[1]) }], voar);
          nena.pose(1);
          sombra.pose(1);
        });
        return ms + 1500;
      },
      extra: () => choutar(g, $('.bota-g', paxina)),
      propio: true
    };
  })($('.c-gaivota'));

  // Cada paxaro pousa na nena, e a súa sombra na copa
  escenas.arbore = (paxina => {
    const g = guion();
    const paxaros = [1, 2, 3].map(k => {
      const a = actor(paxina, `paxaro-${k}`);
      const [voa, pousa] = [$('.voa-p', a.el), $('.pousa-p', a.el)];
      return { ...a, voar: si => { voa.style.display = si ? '' : 'none'; pousa.style.display = si ? 'none' : ''; } };
    });
    return {
      reiniciar: () => { g.esquecer(); paxaros.forEach(({ pose, voar }) => { pose(0); voar(true); }); },
      paso: n => {
        g.rematar();
        const { el, poses: [de, a], pose, voar } = paxaros[n - 1];
        g.mover(el, [{ transform: t(...de) }, { transform: t((de[0] + a[0]) / 2 + 30, Math.min(de[1], a[1]) - 26, -8, de[3]), offset: .45 }, { transform: t(...a) }], 900);
        pose(1);
        g.en(880, () => voar(false));
        return n === 3 ? 1500 : 0;
      },
      extra: () => reactivar(paxina, 'outra')
    };
  })($('.c-arbore'));

  // Pasa un can. E os cans, os farois…
  escenas.farol = (paxina => {
    const g = guion();
    const can = actor(paxina, 'can');
    return {
      reiniciar: () => { g.esquecer(); can.pose(0); },
      paso: () => {
        paxina.classList.add('trotando');
        g.mover(can.el, [{ transform: t(...can.poses[0]) }, { transform: t(...can.poses[1]) }], { duration: 1900, easing: 'cubic-bezier(.3, .2, .5, 1)' });
        can.pose(1);
        g.en(1900, () => paxina.classList.remove('trotando'));
        g.en(2300, () => paxina.classList.add('xa'));
        return 3000;
      }
    };
  })($('.c-farol'));

  // Tírese para onde se tire, só vai de lado
  escenas.cangrexo = (paxina => {
    const nena = actor(paxina, 'anda');
    const [pasos, sombra] = [$('.pasiños', paxina), $('.corre-s', paxina)];
    const [[x0, y], [x1]] = nena.poses;
    const vai = percorrido(paxina, {
      canto: (dx, dy) => (Math.abs(dx) > Math.abs(dy) ? dx : -dy) / 240,
      poñer: k => {
        const x = mestura(x0, x1, k);
        const abalo = k > 0 && k < 1 ? Math.sin(x / 9) : 0;
        nena.el.style.transform = t(x, y);
        pasos.style.transform = `translateY(${(-7 * Math.abs(abalo)).toFixed(1)}px) rotate(${(3.4 * abalo).toFixed(2)}deg)`;
        sombra.style.transform = `rotate(${(-4 * abalo).toFixed(2)}deg)`;
      }
    });
    return {
      reiniciar: vai.reiniciar,
      paso: () => vai.rematar(2100) + 400,
      frecha: d => { if (d < 0) dar(paxina); },
      propio: true
    };
  })($('.c-cangrexo'));

  // O sol lévase ata arriba e as sombras encollen ata meterse debaixo dos pés
  escenas.mediodia = (paxina => {
    const g = guion();
    const [x0, y0, x1, y1] = $('.debuxo', paxina).dataset.sol.split(' ').map(Number);
    const [sol, sombras] = [$('.sol-7', paxina), $$('.som', paxina)];
    const vai = percorrido(paxina, {
      canto: (dx, dy) => (dx - dy * 1.4) / 300,
      poñer: k => {
        // Polo mesmo arco de puntos que se ve no ceo
        const [a, b] = [(1 - k) ** 2, 2 * k * (1 - k)];
        sol.style.transform = `translate(${(a * x0 + b * (x0 + 80) + k * k * x1).toFixed(1)}px, ${(a * y0 + (b + k * k) * y1).toFixed(1)}px)`;
        sombras.forEach(sombra => tombar(sombra, 1.15 * (1 - k), mestura(.42, .06, k)));
      }
    });
    return {
      reiniciar: () => { g.esquecer(); vai.reiniciar(); },
      paso: () => {
        const ms = vai.rematar(2200);
        g.en(ms, () => paxina.classList.add('xa'));
        return ms + 700;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-mediodia'));

  // A testa aínda está na casa cando os pés chegan. Canto máis preto, máis baixo está o sol
  escenas.solpor = (paxina => {
    const g = guion();
    const [de, ata, y, testa, alto, ky, sx, s0, s1] = $('.debuxo', paxina).dataset.chega.split(' ').map(Number);
    const [chega, dela, sol, negro, outras] = [$('.chega-s', paxina), $('.dela', paxina), $('.sol-8', paxina), $('.negro', paxina), $$('.outra-s', paxina)];
    let noite = 0;
    const escurecer = v => { noite = v; negro.setAttribute('opacity', v.toFixed(3)); };
    const vai = percorrido(paxina, {
      canto: dx => dx / (ata - de),
      poñer: k => {
        const x = mestura(de, ata, k);
        chega.style.transform = `translate(${x.toFixed(1)}px, ${y}px)`;
        tombar(dela, (testa - x) / alto, ky);
        sol.style.transform = `translate(${sx}px, ${mestura(s0, s1, k).toFixed(1)}px)`;
        outras.forEach(sombra => tombar(sombra, mestura(-1.1, -2.3, k), mestura(.3, .2, k)));
        escurecer(k ** 3 * .3);
      }
    });
    return {
      reiniciar: () => { g.esquecer(); vai.reiniciar(); },
      paso: () => {
        const ms = vai.rematar(2000);
        g.en(ms + 500, () => {
          const a = noite;
          animar(420, k => escurecer(mestura(a, .88, k)), () => paxina.classList.add('xa'));
        });
        return ms + 1700;
      },
      propio: true
    };
  })($('.c-solpor'));

  // Coa luz acesa, a sombra xoga na parede. Se a tocan, faise pasar por outros
  escenas.noite = (paxina => {
    const cara = caras(paxina, 'xogo');
    let volta = 3;
    return {
      reiniciar: () => { volta = 3; cara(3); },
      paso: () => 900,
      extra: () => { volta = (volta + 1) % 4; cara(volta); }
    };
  })($('.c-noite'));

  // A última: todos miran para onde vai o dedo
  escenas.fin = (paxina => {
    const lamina = $('.lamina', paxina);
    return { get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.12, .12, .2, .42] : [.4, .4, .1, .06]; } };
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
