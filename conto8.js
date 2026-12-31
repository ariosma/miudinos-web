/* As escenas de «O caracol que gañou a carreira». O motor está en libro.js. */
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
  const arrastrar = (paxina, { colle = () => {}, move, solta }) => {
    const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
    let agarre = null;
    const soltar = () => { agarre = null; paxina.classList.remove('collendo'); };
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button || agarre) return;
      agarre = { id: evento.pointerId, x: evento.clientX, y: evento.clientY, andado: 0 };
      colle(punto(paxina, evento));
      lamina.setPointerCapture(evento.pointerId);
      paxina.classList.add('collendo');
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const e = debuxo.getScreenCTM().a;
      const [dx, dy] = [(evento.clientX - agarre.x) / e, (evento.clientY - agarre.y) / e];
      agarre.andado = Math.max(agarre.andado, Math.hypot(dx, dy));
      if (agarre.andado > 6) move(dx, dy);
      if (feita(paxina)) soltar();
    });
    ['pointerup', 'pointercancel'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { andado } = agarre;
      soltar();
      if (andado < 9 && tipo === 'pointerup') dar(paxina);
      else solta();
    }));
    return soltar;
  };

  // Portada: se se lle toca, estírase todo o que pode
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'estira-k') }))($('.c-cuberta'));

  // Báixase a bandeira e non queda ninguén. Case ninguén
  escenas.saida = (paxina => {
    const g = guion();
    const bandeira = $('.bandeira', paxina);
    const [arriba, abaixo] = bandeira.dataset.xiro.split(' ').map(Number);
    const cara = caras(paxina, 'caracol');
    const corredores = ['gaivota', 'lebre', 'can', 'brais'].map(nome => actor(paxina, nome));
    let [k, vez] = [0, 0];
    const poñer = v => { k = v; bandeira.style.transform = `translate(-55px, -128px) rotate(${mestura(arriba, abaixo, v).toFixed(1)}deg)`; };
    const levar = (a, ms) => { const [de, esta] = [k, ++vez]; animar(ms, q => { if (esta === vez) poñer(mestura(de, a, suave(q))); }); };
    let de = 0;
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = k; },
      move: (dx, dy) => {
        poñer(limitar(de + Math.max(dy, -dx) / 130, 0, 1));
        if (k > .96) { soltar(); dar(paxina, true); }
      },
      solta: () => levar(0, 320)
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); cara(0); corredores.forEach(c => c.pose(0)); },
      paso: () => {
        levar(1, 240);
        g.en(200, () => paxina.classList.add('xa'));
        corredores.forEach(({ el, poses: [a, b], pose }, i) => {
          g.mover(el, [{ transform: t(...a) }, { transform: t(a[0] - 26, a[1], -4, a[3]), offset: .16, easing: 'ease-in' }, { transform: t(...b) }], { duration: 1500, delay: 180 + i * 70, easing: 'ease-out', fill: 'backwards' });
          pose(1);
        });
        g.en(1150, () => cara(1));
        return 1900;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => reactivar(paxina, 'estira-k'),
      propio: true
    };
  })($('.c-saida'));

  // Este? Ou este? Só hai un
  escenas.pensa = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'caracol');
    const globo = $('.globo-p', paxina);
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        cara(n);
        g.mover($(`.b${n}`, paxina), [{ transform: 'scale(.4) rotate(-10deg)', opacity: 0 }, { transform: 'scale(1.1) rotate(3deg)', opacity: 1, offset: .6 }, { transform: 'none', opacity: 1 }], 420);
        g.mover(globo, [{ transform: 'none' }, { transform: 'scale(1.03, .96)', offset: .35 }, { transform: 'none' }], 420);
        if (n === 3) g.en(300, () => reactivar(paxina, 'estira-k'));
        return n === 3 ? 1000 : 0;
      },
      extra: () => reactivar(paxina, 'estira-k')
    };
  })($('.c-pensa'));

  /* A toda velocidade: o dedo pode ir á présa, pero el vai ao seu paso. O sol vai baixando con el */
  escenas.arranca = (paxina => {
    const g = guion();
    const [el, baba, raias, sol, tarde] = ['.vai-3', '.baba-3', '.raias-3', '.sol-3', '.tardiña'].map(selector => $(selector, paxina));
    const [x0, x1, y] = el.dataset.vai.split(' ').map(Number);
    const [sx0, sy0, sx1, sy1] = sol.dataset.sol.split(' ').map(Number);
    const cara = caras(paxina, 'caracol');
    const AMODO = 92; // unidades por segundo, por moito que se tire
    let [x, quere, collido, viva, antes, de, vez] = [x0, x0, false, false, 0, x0, 0];
    const poñer = v => {
      x = v;
      const k = (v - x0) / (x1 - x0);
      el.style.transform = raias.style.transform = `translate(${v.toFixed(1)}px, ${y}px)`;
      baba.style.transform = `translateX(${(v - 118).toFixed(1)}px)`;
      sol.style.transform = `translate(${mestura(sx0, sx1, k).toFixed(1)}px, ${(mestura(sy0, sy1, k * k) - 60 * Math.sin(Math.PI * k)).toFixed(1)}px)`;
      tarde.style.opacity = (k * k).toFixed(3);
    };
    const chegar = () => { if (x >= x1 - 1) { soltar(); dar(paxina, true); } };
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes) / 1000;
      antes = agora;
      if (quieto() || !collido || feita(paxina)) return;
      const falta = limitar(quere - x, 0, AMODO * dt);
      paxina.classList.toggle('anda', falta > 0);
      if (falta) { poñer(x + falta); chegar(); }
    };
    const soltar = arrastrar(paxina, {
      colle: () => { de = quere = x; },
      move: dx => { collido = true; quere = limitar(de + dx, x0, x1); if (quieto()) { poñer(Math.max(x, quere)); chegar(); } },
      solta: () => { collido = false; paxina.classList.remove('anda'); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; collido = false; quere = x0; poñer(x0); cara(0); },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      paso: () => {
        collido = false;
        const [desde, esta] = [x, ++vez];
        const ms = 3600 * (x1 - desde) / (x1 - x0);
        if (ms > 60) paxina.classList.add('anda');
        animar(ms, k => { if (esta === vez) poñer(mestura(desde, x1, k)); });
        g.en(ms, () => { paxina.classList.remove('anda'); cara(1); });
        return ms + 600;
      },
      extra: () => reactivar(paxina, 'estira-k'),
      propio: true
    };
  })($('.c-arranca'));

  // Pódese saudar a quen se queira, na orde que se queira
  escenas.sauda = (paxina => {
    const g = guion();
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    const cara = caras(paxina, 'caracol');
    let [feitas, escollida] = [[], 0];
    $('.lamina', paxina).addEventListener('click', evento => {
      if (feita(paxina)) return;
      const k = Number(evento.target.closest('.maquina')?.dataset.maquina || 0);
      if (feitas.includes(k)) return;
      escollida = k;
      dar(paxina, true, evento);
    });
    return {
      reiniciar: () => { g.esquecer(); cara(0); [feitas, escollida] = [[], 0]; frases.forEach(frase => { frase.hidden = true; }); estrelas.forEach(estrela => estrela.classList.remove('si')); },
      paso: n => {
        g.rematar();
        const k = escollida || [1, 2, 3].find(i => !feitas.includes(i));
        escollida = 0;
        feitas.push(k);
        frases.forEach((frase, i) => { frase.hidden = i !== k - 1; });
        estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < feitas.length));
        paxina.classList.add(`v${k - 1}`);
        reactivar(paxina, `ola-${k}`);
        reactivar(paxina, 'estira-k');
        cara(1);
        g.en(900, () => cara(k === 3 ? 0 : 1));
        return n === 3 ? 2300 : 0;
      },
      extra: () => { reactivar(paxina, 'ola-1'); reactivar(paxina, 'estira-k'); },
      propio: true
    };
  })($('.c-sauda'));

  // Métese para dentro e acende a luz
  escenas.noite = (paxina => {
    const g = guion();
    return {
      reiniciar: () => g.esquecer(),
      paso: () => {
        g.mover($('.corpo-n', paxina), [{ transform: 'none' }, { transform: 'scale(1.05, 1.03)', offset: .22 }, { transform: 'translate(-20px, -28px) scale(.12, .3)' }], { duration: 760, easing: 'ease-in', fill: 'forwards' });
        g.mover($('.casa-n', paxina), [{ transform: 'none' }, { transform: 'none', offset: .55 }, { transform: 'translateY(22px) rotate(-3deg)', offset: .8 }, { transform: 'translateY(22px)' }], { duration: 900, fill: 'forwards' });
        g.en(1250, () => paxina.classList.add('xa'));
        return 2500;
      },
      extra: () => reactivar(paxina, 'ronca')
    };
  })($('.c-noite'));

  // O sol dá a volta por riba del. Cando se pon, xa é outra estación
  escenas.estacions = (paxina => {
    const g = guion();
    const [sol, el] = [$('.sol-6', paxina), $('.vai-6', paxina)];
    const [cx, cy, rx, ry] = sol.dataset.arco.split(' ').map(Number);
    const cara = caras(paxina, 'caracol');
    const [COMEZO, FIN] = [.16, .34];
    let [u, de, collido, vez] = [COMEZO, 0, false, 0];
    const poñer = v => { u = v; const a = Math.PI * (1 - v); sol.style.transform = `translate(${(cx + rx * Math.cos(a)).toFixed(1)}px, ${(cy - ry * Math.sin(a)).toFixed(1)}px)`; };
    const andar = n => { el.style.transform = `translateX(${(n - 3) * 26}px)`; };
    const levar = (a, ms, chega) => { const [desde, esta] = [u, ++vez]; animar(ms, q => { if (esta === vez) poñer(mestura(desde, a, suave(q))); }, () => { if (esta === vez) chega?.(); }); };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = u; collido = true; },
      move: dx => {
        if (!collido) return;
        poñer(limitar(de + dx / (2 * rx), 0, 1.06));
        // Cada volta é un arrastre: despois hai que coller outra vez o sol
        if (u > .9) { collido = false; soltar(); dar(paxina, true); }
      },
      solta: () => {}
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(COMEZO); andar(0); cara(0); },
      paso: n => {
        g.rematar();
        // O sol ponse, cambia a estación e volve saír polo outro lado
        levar(1.1, 620 * limitar(1.1 - u, .2, 1), () => { poñer(-.1); levar(n === 3 ? FIN : COMEZO, 620); });
        for (let i = 1; i < n; i++) paxina.classList.add(`e-${i}`);
        g.en(480, () => { paxina.classList.add(`e-${n}`); cara(n); andar(n); });
        return n === 3 ? 2000 : 0;
      },
      extra: () => reactivar(paxina, 'estira-k'),
      propio: true
    };
  })($('.c-estacions'));

  // Estírase o ollo ata pasar a liña, e nese intre dan a saída
  escenas.lina = (paxina => {
    const g = guion();
    const [tallo, ollo, estira] = [$('.tallo-7', paxina), $('.ollo-7', paxina), $('[data-estira]', paxina)];
    const [x0, y0, x1, y1] = tallo.dataset.ollo.split(' ').map(Number);
    const cara = caras(paxina, 'caracol');
    const lebre = caras(paxina, 'lebre');
    const corredores = ['lebre', 'can', 'brais', 'gaivota'].map(nome => actor(paxina, nome));
    let [k, de, vez] = [0, 0, 0];
    const poñer = v => {
      k = v;
      const [x, y] = [mestura(x0, x1, v), mestura(y0, y1, v)];
      ollo.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`;
      // A mesma curva ca `tallo_d` en conto8.py
      tallo.setAttribute('d', `M116-108Q${(116 + (x - 116) * .4).toFixed(1)} ${(-108 + (y + 108) * .5 - 26 - (x - 132) * .1).toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}`);
      tallo.style.strokeWidth = `${mestura(14, 10, limitar(v, 0, 1)).toFixed(1)}px`;
    };
    const levar = (a, ms, curva = suave) => { const [desde, esta] = [k, ++vez]; animar(ms, q => { if (esta === vez) poñer(mestura(desde, a, curva(q))); }); };
    const goma = q => 1 - Math.exp(-6 * q) * Math.cos(q * 15);
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; de = k; },
      move: dx => { poñer(limitar(de + dx / 278, -.06, 1)); if (k > .97) { soltar(); dar(paxina, true); } },
      solta: () => levar(0, 620, goma)
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); cara(0); lebre(0); corredores.forEach(c => c.pose(0)); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 160 : 900;
        levar(1, ms, coaMan ? suave : q => q * q * (2.6 - 1.6 * q));
        g.en(ms, () => {
          paxina.classList.add('xa');
          cara(1);
          lebre(1);
          corredores.forEach(({ el, poses: [a, b], pose }) => { g.mover(el, [{ transform: t(...a) }, { transform: t(a[0] - 10, a[1] + 3, 2, a[3]), offset: .3 }, { transform: t(...b) }], 380); pose(1); });
        });
        return ms + 1300;
      },
      extra: () => { if (!quieto()) { poñer(.9); levar(1, 700, goma); } },
      propio: true
    };
  })($('.c-lina'));

  // Vaise vendo a anacos: primeiro quen vén detrás. E que é iso tan longo?
  escenas.foto = (paxina => {
    const g = guion();
    const lebre = caras(paxina, 'lebre');
    const foto = $('.foto-8', paxina);
    return {
      reiniciar: () => { g.esquecer(); lebre(0); },
      paso: n => {
        g.rematar();
        g.mover(foto, [0, -9, 8, -6, 4, 0].map((dx, i) => ({ transform: `translateX(${dx}px) rotate(${[0, -1.6, 1.4, -1, .6, 0][i]}deg)` })), 520);
        if (n === 3) g.en(420, () => lebre(1));
        return n === 3 ? 1500 : 0;
      },
      extra: () => { if (!quieto()) foto.animate([{ transform: 'none' }, { transform: 'rotate(-2deg)', offset: .3 }, { transform: 'rotate(2deg)', offset: .7 }, { transform: 'none' }], 520); }
    };
  })($('.c-foto'));

  // Cada berro, un anaco de podio. Mentres, vai caendo a tarde
  escenas.podio = (paxina => {
    const g = guion();
    const el = actor(paxina, 'caracol');
    const [cara, lebre] = [caras(paxina, 'caracol'), caras(paxina, 'lebre')];
    return {
      reiniciar: () => { g.esquecer(); el.pose(0); cara(0); lebre(0); },
      paso: n => {
        g.rematar();
        const [a, b] = [el.poses[n - 1], el.poses[n]];
        soar(paxina, n);
        reactivar(paxina, 'troula');
        cara(n === 3 ? 2 : 1);
        const medio = n === 1 ? [{ transform: t(b[0] - 62, a[1] - 6, -14, a[3]), offset: .4 }] : n === 3 ? [{ transform: t(b[0] - 98, b[1] - 6, -46, a[3]), offset: .5 }] : [];
        g.mover(el.el, [{ transform: t(...a) }, ...medio, { transform: t(...b) }], { duration: 1500, easing: 'ease-in-out' });
        el.pose(n);
        g.en(1500, () => { cara(n === 3 ? 3 : 2); if (n === 3) lebre(1); });
        return n === 3 ? 2300 : 0;
      },
      extra: () => { soar(paxina, 3); reactivar(paxina, 'troula'); }
    };
  })($('.c-podio'));

  // A última: todos miran para quen vai saír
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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.1, .1, .27, .5] : [.42, .4, .2, .2]; },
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
