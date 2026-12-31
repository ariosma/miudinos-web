/* As escenas de «O calcetín que marchou de vacacións». O motor está en libro.js. */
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

  // Un berro que move a máquina enteira
  const tremer = (g, el, forza, ms) => g.mover(el, Array.from({ length: 15 }, (_, i) => ({ transform: `translate(${((i % 2 ? 1 : -1) * forza * (1 - i / 14)).toFixed(1)}px, ${((i % 3 - 1) * forza * .7 * (1 - i / 14)).toFixed(1)}px)` })), { duration: ms, easing: 'linear' });

  const cerca = (q, puntos, vetadas, max) => puntos.map(([x, y], k) => ({ k, d: Math.hypot(q[0] - x, q[1] - y) })).filter(({ k, d }) => !vetadas.includes(k) && d < max).sort((a, b) => a.d - b.d)[0]?.k ?? null;

  // Portada: baila antes de marchar
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'tenrura') }))($('.c-cuberta'));

  // Tirar do caixón. Se queda a medias, péchase só
  escenas.par = (paxina => {
    const g = guion();
    const [fronte, corte, contido] = ['.fronte', '.corte', '.contido'].map(selector => $(selector, paxina));
    const cara = [1, 2].map(k => caras(paxina, `par${k}`));
    let [aberto, vez] = [0, 0];
    const poñer = p => {
      aberto = p;
      fronte.style.transform = `translate(0px, ${(26 + 152 * p).toFixed(1)}px)`;
      corte.setAttribute('height', (740 + 152 * p).toFixed(1));
      contido.style.transform = `translateY(${((1 - p) * 180).toFixed(1)}px)`;
    };
    const levar = (ata, ms, curva) => {
      const [de, esta] = [aberto, ++vez];
      animar(ms, k => { if (esta === vez) poñer(mestura(de, ata, curva(k))); });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; return true; },
      move: (dx, dy, q, agarre) => {
        agarre.de ??= aberto;
        poñer(limitar(agarre.de + dy / 170, 0, 1));
        if (aberto > .96) { soltar(); dar(paxina, true); }
      },
      solta: ben => { if (ben && aberto > .5) dar(paxina, true); else levar(0, 320, suave); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); cara.forEach(p => p(0)); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 380 : 900;
        levar(1, ms, coaMan ? suave : mola);
        g.en(ms * .7, () => cara[0](1));
        g.en(ms * .7 + 600, () => cara[1](1));
        return ms + 900;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-par'));

  // O tambor vai detrás do dedo, para o lado que se queira. Á segunda volta, un dos dous xa non está
  escenas.tambor = (paxina => {
    const g = guion();
    const xira = $('.xira', paxina);
    const viaxeiro = actor(paxina, 'viaxeiro');
    const [CX, CY] = [600, 468];
    let [angulo, dado, vez, antes] = [0, 0, 0, 0];
    const poñer = a => { angulo = a; xira.style.transform = `rotate(${a.toFixed(1)}deg)`; };
    const lado = q => Math.atan2(q.y - CY, q.x - CX) * 180 / Math.PI;
    const levar = (ata, ms, fin) => {
      const [de, esta] = [angulo, ++vez];
      animar(ms, k => { if (esta === vez) poñer(mestura(de, ata, suave(k))); }, () => { if (esta === vez) fin?.(); });
    };
    const soltar = arrastrar(paxina, {
      colle: q => { vez++; antes = lado(q); return true; },
      move: (dx, dy, q, agarre) => {
        const a = lado(q);
        const d = ((a - antes + 540) % 360) - 180;
        antes = a;
        if (agarre.andado < 9) return;
        poñer(angulo + d);
        dado += Math.abs(d);
        if (dado >= 330) { dado = 0; dar(paxina, true); }
      },
      solta: () => {}
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; dado = 0; poñer(0); viaxeiro.pose(0); },
      paso: (n, coaMan) => {
        g.rematar();
        soar(paxina, 'glub');
        const sentido = angulo < 0 ? -1 : 1;
        const ata = (Math.round(angulo / 360) + (coaMan ? 0 : sentido)) * 360;
        if (n < 2) { if (!coaMan) levar(ata, 1050); return 0; }
        const ms = coaMan ? 500 : 1150;
        levar(ata, ms);
        g.en(ms * .5, () => reactivar(paxina, 'traga'));
        g.mover(viaxeiro.el, [{ transform: t(...viaxeiro.poses[0]) }, { transform: t(-34, -46, 620, .05) }], { duration: 620, delay: ms * .5, easing: 'ease-in', fill: 'forwards' });
        g.en(ms * .5 + 620, () => { paxina.classList.add('xa'); soar(paxina, 'plop'); });
        return ms + 1100;
      },
      extra: () => soar(paxina, 'glub'),
      propio: true
    };
  })($('.c-tambor'));

  /* Páxinas de levar cousas ao seu sitio (a roupa á corda, os calcetíns aos pés). Cada cousa ten o seu; se se solta lonxe, volve.
     chega(k, pose): se vale onde se soltou. posta(k, ms, n): que pasa cando xa está. */
  const levar = (paxina, g, pezas, { chega, posta, alto = 90 }) => {
    let [usadas, man, onde] = [[], null, null];
    const soltar = arrastrar(paxina, {
      colle: q => { man = cerca([q.x, q.y], pezas.map(({ poses: [[x, y]] }) => [x, y + pezas.fondo]), usadas, 190); return true; },
      move: (dx, dy) => {
        if (man === null) return;
        const [x, y, r, e] = pezas[man].poses[0];
        onde = [x + dx, y + dy, r * .4, e * 1.05];
        pezas[man].el.style.transform = t(...onde);
      },
      solta: ben => {
        if (man === null || !onde) return;
        if (ben && chega(man, onde)) return dar(paxina, true);
        g.mover(pezas[man].el, [{ transform: t(...onde) }, { transform: t(...pezas[man].poses[0]) }], 380);
        pezas[man].pose(0);
        [man, onde] = [null, null];
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); [usadas, man, onde] = [[], null, null]; pezas.forEach(({ el, pose }) => { el.classList.remove('usada', 'pendurada'); pose(0); }); },
      paso: (n, coaMan) => {
        g.rematar();
        const conMan = coaMan && man !== null && onde;
        const k = conMan ? man : pezas.findIndex((_, i) => !usadas.includes(i));
        const { el, poses, pose } = pezas[k];
        const de = conMan ? onde : poses[0];
        const a = poses[1];
        const ms = conMan ? 240 : 720;
        [man, onde] = [null, null];
        usadas.push(k);
        pose(1);
        g.mover(el, [{ transform: t(...de) }, ...(conMan ? [] : [{ transform: t((de[0] + a[0]) / 2, Math.min(de[1], a[1]) - alto, -10, (de[3] + a[3]) / 2), offset: .55 }]), { transform: t(...a) }], { duration: ms, easing: 'cubic-bezier(.4, .1, .5, 1)' });
        g.en(ms, () => posta(k));
        return ms;
      }
    };
  };

  // Catro pinzas e tres cousas que tender
  escenas.tendal = (paxina => {
    const g = guion();
    const roupa = Object.assign([0, 1, 2].map(k => actor(paxina, `roupa-${k}`)), { fondo: 34 });
    const pinzas = [0, 1, 2].map(k => caras(paxina, `pinza-${k}`));
    const soa = caras(paxina, 'pinza-s');
    const lista = levar(paxina, g, roupa, { alto: 40, chega: (k, [, y]) => y < 420, posta: k => { pinzas[k](1); roupa[k].el.classList.add('pendurada'); } });
    return {
      reiniciar: () => { lista.reiniciar(); pinzas.forEach(p => p(0)); soa(0); },
      paso: (n, coaMan) => {
        const ms = lista.paso(n, coaMan);
        if (n < 3) return 0;
        g.en(ms + 700, () => soa(1));
        return ms + 1500;
      },
      propio: true
    };
  })($('.c-tendal'));

  // O outro lado da lavadora
  escenas.praia = (paxina => {
    const g = guion();
    const viaxeiro = actor(paxina, 'viaxeiro');
    const cara = caras(paxina, 'viaxeiro');
    const porta = $('.porta-4', paxina);
    return {
      reiniciar: () => { g.esquecer(); viaxeiro.pose(0); cara(0); },
      paso: () => {
        g.mover(porta, [{ transform: 'none' }, { transform: 'translateX(8px) scale(.96, 1)', offset: .3 }, { transform: 'scaleX(.12)' }], { duration: 520, easing: 'ease-in' });
        g.en(510, () => {
          paxina.classList.add('xa');
          soar(paxina, 'plop');
          const [de, a] = viaxeiro.poses;
          viaxeiro.pose(1);
          g.mover(viaxeiro.el, [{ transform: t(...de) }, { transform: t(600, 250, 200, .9), offset: .45 }, { transform: t(a[0], a[1], 360, a[3]), offset: .84 }, { transform: `${t(a[0], a[1] + 14, 360, a[3])} scale(1.1, .82)`, offset: .92 }, { transform: t(a[0], a[1], 360, a[3]) }], { duration: 1150, easing: 'cubic-bezier(.3, .4, .6, 1)' });
        });
        g.en(1660, () => cara(1));
        return 2300;
      },
      extra: () => reactivar(paxina, 'outra')
    };
  })($('.c-praia'));

  /* Páxinas nas que hai que ir saudando un por un, na orde que se queira. Quen toca fóra ou usa o botón, vai unha por unha.
     Devolve cal toca agora. */
  const maquinas = paxina => {
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    let [feitas, escollida] = [[], 0];
    $('.lamina', paxina).addEventListener('click', evento => {
      if (feita(paxina)) return;
      const k = Number(evento.target.closest('.maquina')?.dataset.maquina || 0);
      if (feitas.includes(k)) return;
      escollida = k;
      dar(paxina, true, evento);
    });
    return {
      reiniciar: () => { [feitas, escollida] = [[], 0]; frases.forEach(frase => { frase.hidden = true; }); estrelas.forEach(estrela => estrela.classList.remove('si')); },
      seguinte: () => {
        const k = escollida || [1, 2, 3].find(i => !feitas.includes(i));
        escollida = 0;
        feitas.push(k);
        frases.forEach((frase, i) => { frase.hidden = i !== k - 1; });
        estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < feitas.length));
        return k;
      }
    };
  };

  // Cada un pasa as vacacións ao seu xeito
  escenas.saudo = (paxina => {
    const g = guion();
    const lista = maquinas(paxina);
    const cara = ['futbol', 'bebe', 'burato'].map(quen => caras(paxina, quen));
    let volta = 0;
    return {
      reiniciar: () => { g.esquecer(); lista.reiniciar(); cara.forEach(poñer => poñer(0)); },
      paso: n => {
        g.rematar();
        const k = lista.seguinte();
        cara[k - 1](1);
        paxina.classList.add(`v${k - 1}`);
        return n === 3 ? 2300 : 0;
      },
      extra: () => { volta = volta % 2 + 1; reactivar(paxina, `ola-${volta + 1}`); },
      propio: true
    };
  })($('.c-saudo'));

  // A postal dáselle a volta arrastrándoa. Despois pódese volver mirar por diante
  escenas.postal = (paxina => {
    const g = guion();
    const carta = $('.xira-p', paxina);
    const cara = caras(paxina, 'casa');
    let [angulo, vez] = [0, 0];
    const poñer = a => {
      angulo = a;
      const c = Math.cos(a * Math.PI / 180);
      carta.style.transform = `skewY(${(Math.sin(a * Math.PI / 180) * -7).toFixed(1)}deg) scaleX(${Math.max(.02, Math.abs(c)).toFixed(3)})`;
      paxina.classList.toggle('de-cara', c > 0);
    };
    const virar = (ata, ms) => {
      const [de, esta] = [angulo, ++vez];
      animar(ms, k => { if (esta === vez) poñer(mestura(de, ata, suave(k))); });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; return true; },
      move: dx => {
        poñer(limitar(Math.abs(dx) / 240 * 180, 0, 180));
        if (angulo > 150) { soltar(); dar(paxina, true); }
      },
      solta: ben => { if (ben && angulo > 80) dar(paxina, true); else virar(0, 300); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); cara(0); },
      paso: () => {
        const ms = 200 + 5 * (180 - angulo);
        virar(180, ms);
        g.en(ms + 500, () => cara(1));
        return ms + 900;
      },
      extra: () => virar(angulo > 90 ? 0 : 180, 800),
      propio: true
    };
  })($('.c-postal'));

  // Tres pasos e ningunha conversa
  escenas.paseo = (paxina => {
    const g = guion();
    const pernas = ['a', 'b'].map(k => $(`[data-perna="${k}"]`, paxina));
    const alzas = pernas.map(perna => $('.alza', perna));
    const rua = $('.rua-7', paxina);
    const cara = [caras(paxina, 'raias'), caras(paxina, 'lunares')];
    const xiro = (i, n) => `translate(600px, -80px) rotate(${(n + i) % 2 ? -12 : 12}deg)`;
    const anda = n => `translateX(${-220 * n}px)`;
    const poñer = n => {
      pernas.forEach((perna, i) => { perna.style.transform = xiro(i, n); });
      rua.style.transform = anda(n);
      cara.forEach(p => p(n === 3 ? 2 : n ? 1 : 0));
    };
    return {
      reiniciar: () => { g.esquecer(); poñer(0); },
      paso: n => {
        g.rematar();
        pernas.forEach((perna, i) => g.mover(perna, [{ transform: xiro(i, n - 1) }, { transform: xiro(i, n) }], 780));
        g.mover(alzas[(n + 1) % 2], [{ transform: 'none' }, { transform: 'translateY(-64px)', offset: .5 }, { transform: 'none' }], 780);
        g.mover(rua, [{ transform: anda(n - 1) }, { transform: anda(n) }], 780);
        poñer(n);
        if (n < 3) soar(paxina, n, 640);
        return n === 3 ? 2300 : 0;
      }
    };
  })($('.c-paseo'));

  // Un en cada pé. Dá igual onde se solte: cada un sabe cal é o seu
  escenas.volta = (paxina => {
    const g = guion();
    const calcetins = Object.assign([0, 1].map(k => actor(paxina, `calc-${k}`)), { fondo: 0 });
    const cara = ['posto-m', 'posto-r'].map(quen => caras(paxina, quen));
    const pes = calcetins.map(({ poses }) => poses[1]);
    const lista = levar(paxina, g, calcetins, { chega: (k, onde) => cerca(onde, pes, [], 130) !== null, posta: k => { calcetins[k].el.classList.add('usada'); paxina.classList.add(`v${k}`); } });
    const erguer = () => { if (!quieto()) $('.perna-d', paxina).animate([{ rotate: '0deg' }, { rotate: '-20deg', offset: .3 }, { rotate: '8deg', offset: .65 }, { rotate: '0deg' }], { duration: 700, easing: 'ease-in-out' }); };
    return {
      reiniciar: () => { lista.reiniciar(); cara.forEach(p => p(0)); },
      paso: (n, coaMan) => {
        const ms = lista.paso(n, coaMan);
        if (n < 2) return 0;
        g.en(ms + 480, () => { paxina.classList.add('xa'); cara.forEach(p => p(1)); });
        return ms + 1400;
      },
      extra: erguer,
      propio: true
    };
  })($('.c-volta'));

  // Tirar do pano, cara a onde sexa
  escenas.pataca = (paxina => {
    const g = guion();
    const pano = actor(paxina, 'manta');
    const cara = caras(paxina, 'moreno');
    let onde = null;
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        onde = [dx, dy, limitar(dx / 14, -14, 14), 1];
        pano.el.style.transform = t(...onde);
        if (Math.hypot(dx, dy) > 170) { soltar(); dar(paxina, true); }
      },
      solta: ben => {
        if (!onde) return;
        if (ben && Math.hypot(onde[0], onde[1]) > 90) return dar(paxina, true);
        g.mover(pano.el, [{ transform: t(...onde) }, { transform: t(0, 0) }], 320);
        pano.pose(0);
        onde = null;
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); onde = null; pano.pose(0); cara(0); },
      paso: () => {
        const de = onde || [0, 0, 0, 1];
        const cara_a = onde && onde[0] < 0 ? -1 : 1;
        onde = null;
        g.mover(pano.el, [{ transform: t(...de), opacity: 1 }, { transform: t(de[0] + 60 * cara_a, de[1] - 150, 10 * cara_a), opacity: 1, offset: .45 }, { transform: t(560 * cara_a, -120, 46 * cara_a, .8), opacity: 0 }], { duration: 820, easing: 'ease-in-out', fill: 'forwards' });
        g.en(800, () => paxina.classList.add('xa'));
        g.en(1500, () => cara(1));
        return 2000;
      },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-pataca'));

  // A última: todos mirando a ver quen o atopa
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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.1, .1, .27, .5] : [.42, .4, .2, .3]; },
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
