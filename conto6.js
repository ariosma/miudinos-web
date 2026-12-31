/* As escenas de «O dinosauro que non cabía no conto». O motor está en libro.js. */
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
      if (agarre.andado < 9) return;
      move(dx, dy, agarre);
      if (feita(paxina)) soltar();
    });
    const soltar = () => { agarre = null; paxina.classList.remove('collendo'); };
    ['pointerup', 'pointercancel'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { andado } = agarre;
      soltar();
      if (andado < 9 && tipo === 'pointerup') dar(paxina, false);
      else if (andado >= 9) solta();
    }));
    return soltar;
  };
  const tremer = (g, el, forza, ms) => g.mover(el, Array.from({ length: 13 }, (_, i) => ({ transform: `translateX(${((i % 2 ? 1 : -1) * forza * (1 - i / 12)).toFixed(1)}px) rotate(${((i % 2 ? 1 : -1) * forza * .12 * (1 - i / 12)).toFixed(2)}deg)` })), { duration: ms, easing: 'linear' });
  const choutar = (g, el, alto, ms = 620) => g.mover(el, [{ transform: 'none' }, { transform: 'scale(1.08, .86)', offset: .14 }, { transform: `translateY(${-alto}px) rotate(-4deg) scale(.96, 1.06)`, offset: .45 }, { transform: 'scale(1.09, .86)', offset: .76 }, { transform: 'none' }], ms);
  // Un valor que vai doutro a outro; se empeza outra viaxe, a de antes queda onde estaba
  const viaxes = () => {
    let vez = 0;
    return {
      parar: () => { vez++; },
      ir: (ms, paso, fin, curva = suave) => {
        const esta = ++vez;
        animar(ms, k => { if (esta === vez) paso(curva(k)); }, () => { if (esta === vez) fin?.(); });
      }
    };
  };

  /* O rabo e o pescozo: as mesmas contas ca `no_tubo` e `formas_tubo` en conto6.py. Dadas dúas posturas, `poñer(k)` deixa
     o tubo entre unha e outra e `sobre(t)` di onde está a pel a esa altura. */
  const tubo = (paxina, nome) => {
    const el = $(`[data-tubo="${nome}"]`, paxina);
    const [de, a] = el.dataset.estados.split('|').map(estado => estado.split(';').map(p => p.split(' ').map(Number)));
    const [forma, sombra] = $$('path', el);
    let pts = a;
    const sobre = (t_, lado = 1) => {
      const m = pts.length - 1;
      const i = Math.min(m - 1, Math.floor(t_ * m));
      const u = t_ * m - i;
      const [p, q, r, s] = [pts[Math.max(0, i - 1)], pts[i], pts[i + 1], pts[Math.min(m, i + 2)]];
      const v = j => .5 * (2 * q[j] + (r[j] - p[j]) * u + (2 * p[j] - 5 * q[j] + 4 * r[j] - s[j]) * u * u + (3 * q[j] - p[j] - 3 * r[j] + s[j]) * u ** 3);
      const w = j => r[j] - p[j] + 2 * (2 * p[j] - 5 * q[j] + 4 * r[j] - s[j]) * u + 3 * (3 * q[j] - p[j] - 3 * r[j] + s[j]) * u * u;
      const l = Math.hypot(w(0), w(1)) || 1;
      return [v(0) + w(1) / l * v(2) * lado, v(1) - w(0) / l * v(2) * lado];
    };
    const n = v => v.map(x => x.toFixed(1)).join(' ');
    const fio = p => n(p[0]) + p.slice(1, -1).map((q, i) => `Q${n(q)} ${n([(q[0] + p[i + 2][0]) / 2, (q[1] + p[i + 2][1]) / 2])}`).join('') + `L${n(p.at(-1))}`;
    const beira = lado => Array.from({ length: 23 }, (_, i) => sobre(i / 22, lado ?? -1 + .65 * Math.min(1, i / 22 / .35)));
    return {
      sobre,
      puntas: () => pts.at(-1),
      poñer: k => {
        pts = de.map((p, i) => p.map((v, j) => mestura(v, a[i][j], k)));
        const abaixo = fio(beira(-1).reverse());
        const r = Math.max(1, pts.at(-1)[2]).toFixed(1);
        forma.setAttribute('d', `M${fio(beira(1))}A${r} ${r} 0 0 1 ${abaixo}Z`);
        sombra.setAttribute('d', `M${fio(beira(null))}L${abaixo}Z`);
      }
    };
  };
  const levar = (el, [x, y]) => { el.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`; };

  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'saudo') }))($('.c-cuberta'));

  // Abanéase a árbore ata que se cansa e cambia de sitio, co cangrexo agarrado
  escenas.arbore = (paxina => {
    const g = guion();
    const arbore = actor(paxina, 'arbore');
    const cara = caras(paxina, 'cangrexo');
    const [tronco, nena] = [$('.treme', paxina), $('.empurra', paxina)];
    return {
      reiniciar: () => { g.esquecer(); arbore.pose(0); cara(0); },
      paso: n => {
        g.rematar();
        g.mover(nena, [{ transform: 'none' }, { transform: 'translateX(16px) rotate(5deg)', offset: .3 }, { transform: 'translateX(-4px)', offset: .65 }, { transform: 'none' }], 560);
        tremer(g, tronco, 5 + 3 * n, 620);
        if (n < 3) return 0;
        cara(1);
        const [de, a] = arbore.poses;
        g.mover(arbore.el, [{ transform: t(...de) }, { transform: t(de[0] + 6, de[1] - 92, 2), offset: .36 }, { transform: t(a[0], a[1] - 92, -2), offset: .68, easing: 'ease-in' }, { transform: t(...a), offset: .9 }, { transform: t(...a) }], { duration: 1500, delay: 320, easing: 'ease-in-out', fill: 'backwards' });
        arbore.pose(1);
        g.en(420, () => paxina.classList.add('xa'));
        g.en(1660, () => { soar(paxina, 'pum'); reactivar(paxina, 'terremoto'); choutar(g, nena, 46); });
        return 2500;
      },
      extra: () => { tremer(g, tronco, 8, 560); }
    };
  })($('.c-arbore'));

  // Báixase co dedo polo rabo; ao chegar á punta, a punta sobe
  escenas.tobogan = (paxina => {
    const g = guion();
    const v = viaxes();
    const rabo = tubo(paxina, 'rabo');
    const [CIMA, ABAIXO] = $('.debuxo', paxina).dataset.t.split(' ').map(Number);
    const xente = [['nena', 0, .9], ['cangrexo', -.1, .9]].map(([quen, atras, lado]) => ({ el: $(`[data-monta="${quen}"]`, paxina), atras, lado }));
    const cara = caras(paxina, 'cangrexo');
    let onde = CIMA;
    const sentar = q => {
      onde = q;
      xente.forEach(({ el, atras, lado }) => levar(el, rabo.sobre(q + atras, lado)));
    };
    const subir = () => {
      cara(1);
      paxina.classList.add('xa');
      soar(paxina, 'uuup');
      v.ir(900, k => { rabo.poñer(k); sentar(ABAIXO); }, null, k => 1 - Math.exp(-6 * k) * Math.cos(k * 9.4) * (1 - k));
    };
    const soltar = arrastrar(paxina, {
      colle: () => { v.parar(); return true; },
      move: (dx, dy, agarre) => {
        agarre.de ??= onde;
        // A mesma distancia có dedo, vaia para a dereita ou para abaixo
        sentar(limitar(agarre.de + Math.max(dx, dy) / 760, CIMA, ABAIXO));
        if (onde >= ABAIXO - .01) { soltar(); dar(paxina, true); }
      },
      // Nun tobogán ninguén queda a medias
      solta: () => { if (onde > CIMA + .04) dar(paxina, true); else sentar(CIMA); }
    });
    return {
      reiniciar: () => { g.esquecer(); v.parar(); soltar(); rabo.poñer(0); sentar(CIMA); cara(0); },
      paso: () => {
        const de = onde;
        const ms = 200 + 1150 * (ABAIXO - de) / (ABAIXO - CIMA);
        v.ir(ms, k => sentar(mestura(de, ABAIXO, k)), subir, k => k * k * (1.6 - .6 * k));
        return ms + 1100;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => v.ir(1100, k => { rabo.poñer(1 - .5 * Math.sin(k * Math.PI * 2) * (1 - k)); sentar(ABAIXO); }, null, k => k),
      propio: true
    };
  })($('.c-tobogan'));

  // Tres bocados; a cada un, o monte protesta máis
  escenas.monte = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'cangrexo');
    const [panza, ...todos] = ['.panza', '.b1', '.b2', '.b3'].map(selector => $(selector, paxina));
    const ruxir = n => {
      g.mover(panza, Array.from({ length: 11 }, (_, i) => ({ transform: `scale(${(1 + (i % 2 ? .006 : -.004) * n * (1 - i / 10)).toFixed(4)}, ${(1 + (i % 2 ? .02 : -.012) * n * (1 - i / 10)).toFixed(4)})` })), { duration: 340 + 160 * n, easing: 'ease-in-out' });
      todos.forEach((el, i) => choutar(g, el, n === 3 ? 74 - 12 * i : 7 * n, 380 + 100 * n));
    };
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        choutar(g, todos[n === 2 ? 1 : 0], 10, 320);
        g.en(380, () => { if (n < 3) soar(paxina, n); else { cara(1); paxina.classList.add('xa'); } ruxir(n); });
        return n === 3 ? 1500 : 0;
      },
      extra: () => { reactivar(paxina, 'outra'); ruxir(3); }
    };
  })($('.c-monte'));

  // Cada paso faille cóxegas á ponte
  escenas.ponte = (paxina => {
    const g = guion();
    const v = viaxes();
    const ponte = tubo(paxina, 'ponte');
    const PASOS = $('.debuxo', paxina).dataset.t.split(' ').map(Number);
    const xente = [['nena', 0], ['cangrexo', -.085]].map(([quen, atras]) => ({ el: $(`[data-monta="${quen}"]`, paxina), atras }));
    const cara = caras(paxina, 'cangrexo');
    const pintas = $('.pintas-p', paxina);
    let onde = PASOS[0];
    const estar = (q, k, brinco = 0) => {
      onde = q;
      ponte.poñer(1 - k);
      pintas.style.transform = `translateY(${(-26 * k).toFixed(1)}px)`;
      xente.forEach(({ el, atras }, i) => { const [x, y] = ponte.sobre(q + atras, .92); levar(el, [x, y - Math.abs(Math.sin((brinco + i * .12) * Math.PI * 3)) * 17 * (brinco && brinco < 1 ? 1 : 0)]); });
    };
    const rir = (ms, forza) => v.ir(ms, k => estar(onde, forza * Math.sin(k * Math.PI * 9) * (1 - k)), () => estar(onde, 0), k => k);
    return {
      reiniciar: () => { g.esquecer(); v.parar(); estar(PASOS[0], 0); cara(0); },
      paso: n => {
        g.rematar();
        const [de, a] = [onde, PASOS[n]];
        v.ir(720, k => estar(mestura(de, a, k), .12 * Math.sin(k * Math.PI * 4), k), () => {
          soar(paxina, n);
          if (n === 3) { cara(1); paxina.classList.add('xa'); }
          rir(n === 3 ? 1700 : 640, .24 * n);
        }, k => k);
        return n === 3 ? 2000 : 0;
      },
      extra: () => { reactivar(paxina, 'outra'); rir(1200, .7); }
    };
  })($('.c-ponte'));

  // Primeiro un ollo e despois o outro
  escenas.ollos = (paxina => {
    const g = guion();
    const [cara, cangrexo] = [caras(paxina, 'dino'), caras(paxina, 'cangrexo')];
    const [testa, chouta] = [$('.testa-5', paxina), $('.chouta-c', paxina)];
    return {
      reiniciar: () => { g.esquecer(); cara(0); cangrexo(0); },
      paso: n => {
        g.rematar();
        cara(n);
        g.mover(testa, [{ transform: 'none' }, { transform: `translateY(${-6 * n}px) rotate(${n}deg)`, offset: .4 }, { transform: 'translateY(2px)', offset: .8 }, { transform: 'none' }], 560);
        choutar(g, chouta, 18 * n);
        if (n === 2) cangrexo(1);
        return n === 2 ? 1000 : 0;
      },
      extra: () => { cara(0); g.en(180, () => cara(2)); }
    };
  })($('.c-ollos'));

  // Tírase do bordo; canto máis se estira, máis custa. Se se solta antes de tempo, volve
  escenas.estira = (paxina => {
    const g = guion();
    const v = viaxes();
    const [x, estreita, ancha, y] = $('.debuxo', paxina).dataset.folla.split(' ').map(Number);
    const [follas, dentro, bordos] = [$$('.folla-w', paxina), $('.folla-d', paxina), $$('.folla-b', paxina)];
    const [cara, cangrexo] = [caras(paxina, 'dino'), caras(paxina, 'cangrexo')];
    let largo = estreita;
    const poñer = w => {
      largo = w;
      follas.forEach(folla => folla.setAttribute('width', w.toFixed(1)));
      dentro.setAttribute('width', (w - 28).toFixed(1));
      bordos.forEach(bordo => levar(bordo, [x + w, y]));
    };
    const soltar = arrastrar(paxina, {
      colle: () => { v.parar(); return true; },
      move: (dx, dy, agarre) => {
        agarre.de ??= largo;
        cara(1);
        poñer(limitar(agarre.de + dx * .8, estreita - 14, ancha));
        if (largo >= ancha - 2) { soltar(); dar(paxina, true); }
      },
      solta: () => {
        const de = largo;
        cara(0);
        v.ir(520, k => poñer(mestura(de, estreita, k)), null, k => 1 - Math.exp(-6 * k) * Math.cos(k * 14) * (1 - k));
      }
    });
    return {
      reiniciar: () => { g.esquecer(); v.parar(); soltar(); poñer(estreita); cara(0); cangrexo(0); },
      paso: () => {
        const de = largo;
        const ms = 1250 * (ancha - de) / (ancha - estreita);
        cara(1);
        v.ir(ms, k => poñer(mestura(de, ancha, k) + (k < 1 ? Math.sin(k * 40) * 3 : 0)), () => { poñer(ancha); paxina.classList.add('xa'); cara(2); cangrexo(1); });
        return ms + 900;
      },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-estira'));

  /* Dóbrase tirando cara a abaixo: primeiro o rabo, logo o pescozo e, ao final, átase. Unha cousa por tirón.
     Aguanta un anaco. Pero hai que respirar. */
  escenas.dobra = (paxina => {
    const g = guion();
    const v = viaxes();
    const partes = [tubo(paxina, 'rabo'), tubo(paxina, 'pescozo')];
    const [testa, corda] = [$('.testa-7', paxina), $('.corda', paxina)];
    const [cara, cangrexo] = [caras(paxina, 'dino'), caras(paxina, 'cangrexo')];
    let dobrado = [0, 0];
    const poñer = (i, k) => {
      dobrado[i] = k;
      partes[i].poñer(k);
      if (i === 1) { const [x, y] = partes[1].puntas(); levar(testa, [x, y]); }
    };
    const soltar = arrastrar(paxina, {
      colle: () => { g.rematar(); return true; },
      move: (dx, dy, agarre) => {
        const i = paxina.feitos;
        // Hai que soltar e volver tirar para a dobra seguinte
        if ((agarre.i ??= i) !== i) return;
        const k = limitar(Math.max(dy, Math.abs(dx)) / 170, 0, 1);
        if (i < 2) { v.parar(); poñer(i, suave(k)); }
        if (k === 1) dar(paxina, true);
      },
      solta: () => {
        const i = paxina.feitos;
        if (i > 1 || !dobrado[i]) return;
        const de = dobrado[i];
        v.ir(380, k => poñer(i, de * (1 - k)));
      }
    });
    return {
      reiniciar: () => { g.esquecer(); v.parar(); soltar(); poñer(0, 0); poñer(1, 0); cara(0); cangrexo(0); },
      paso: n => {
        g.rematar();
        for (let i = 0; i < Math.min(n - 1, 2); i++) poñer(i, 1);
        if (n < 3) {
          const de = dobrado[n - 1];
          v.ir(760 * (1 - de), k => poñer(n - 1, mestura(de, 1, k)), () => { if (n === 2) cara(1); });
          return 0;
        }
        v.parar();
        cara(2);
        g.mover(corda, [{ opacity: 0, transform: 'scale(1.3)' }, { opacity: 1, transform: 'scale(.97)', offset: .6 }, { opacity: 1, transform: 'none' }], 420);
        g.en(700, () => tremer(g, $('.testa-7 > g', paxina), 5, 700));
        g.en(1450, () => {
          paxina.classList.add('xa');
          cangrexo(1);
          $$('.salta-7', paxina).forEach(el => choutar(g, el, 60));
        });
        return 2600;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-dobra'));

  // Tres saltos cara a atrás; co dedo, canto máis se tira, máis lonxe
  escenas.lonxe = (paxina => {
    const v = viaxes();
    const g = guion();
    const mundo = $('.mundo', paxina);
    const [ox, oy, cx, cy] = $('.debuxo', paxina).dataset.lonxe.split(' ').map(Number);
    const PRETO = Math.log(10);
    // 0 é diante dos ollos e 1, onde se ve todo
    const PARADAS = [0, .4, .72, 1];
    let onde = 1;
    const poñer = q => {
      onde = q;
      const e = Math.exp(PRETO * (1 - q));
      const k = suave(q);
      mundo.style.transform = q === 1 ? '' : `translate(${(mestura(cx, ox, k) - ox * e).toFixed(2)}px, ${(mestura(cy, oy, k) - oy * e).toFixed(2)}px) scale(${e.toFixed(4)})`;
    };
    const andar = () => $$('.anda-8', paxina).forEach((el, i) => g.mover(el, [0, -11, 0, -11, 0].map((y, k) => ({ transform: `translateY(${y}px) rotate(${[0, -3, 0, 3, 0][k]}deg)` })), { duration: 760, delay: i * 70 }));
    const soltar = arrastrar(paxina, {
      colle: () => { v.parar(); return true; },
      move: (dx, dy, agarre) => {
        agarre.de ??= onde;
        poñer(limitar(agarre.de + Math.max(dy, Math.abs(dx)) / 420, 0, 1));
        while (!feita(paxina) && onde >= PARADAS[paxina.feitos + 1] - .001) dar(paxina, true);
      },
      solta: () => {}
    });
    return {
      reiniciar: () => { g.esquecer(); v.parar(); soltar(); poñer(0); },
      paso: (n, coaMan) => {
        g.rematar();
        andar();
        if (coaMan) return 500;
        const [de, a] = [onde, Math.max(onde, PARADAS[n])];
        v.ir(1150, k => poñer(mestura(de, a, k)));
        return 1500;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: andar,
      propio: true
    };
  })($('.c-lonxe'));

  // A segunda árbore tamén se abanea; pero esta ten a quen chamar
  escenas.nai = (paxina => {
    const g = guion();
    const nai = actor(paxina, 'nai');
    const [cara, cangrexo] = [caras(paxina, 'dino'), caras(paxina, 'cangrexo')];
    const [pata, cria] = [$('.treme', paxina), $('.cria', paxina)];
    return {
      reiniciar: () => { g.esquecer(); nai.pose(0); cara(0); cangrexo(0); },
      paso: n => {
        g.rematar();
        tremer(g, pata, 3 + 2 * n, 560);
        if (n < 3) return 0;
        const [de, a] = nai.poses;
        g.mover(nai.el, [{ transform: t(...de) }, { transform: t(a[0], a[1] + 26, 1.5), offset: .7, easing: 'ease-in-out' }, { transform: t(...a) }], { duration: 1700, delay: 350, easing: 'cubic-bezier(.3, .1, .4, 1)', fill: 'backwards' });
        nai.pose(1);
        g.en(1500, () => { cara(1); cangrexo(1); choutar(g, cria, 22); });
        return 2300;
      },
      extra: () => choutar(g, cria, 26)
    };
  })($('.c-nai'));

  // A última: todos mirando para onde anda o dedo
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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.1, .1, .34, .42] : [.4, .4, .1, .06]; },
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
