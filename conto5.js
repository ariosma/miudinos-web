/* As escenas de «A escavadora que falaba baixiño». O motor está en libro.js. */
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

  // Portada: fálalle ao ovo, e o ovo séntea
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'tenrura') }))($('.c-cuberta'));

  // Tose, tose e arrinca: as nubes marchan correndo
  escenas.arranca = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'escavadora');
    const nubes = [0, 1, 2].map(k => actor(paxina, `nube-${k}`));
    const [corpo, cangrexo] = [$('.escava', paxina), $('.bota-c', paxina)];
    const choutar = () => g.mover(cangrexo, [{ transform: 'none' }, { transform: 'translateY(-44px) rotate(-10deg)', offset: .4 }, { transform: 'translateY(0) scale(1.08, .88)', offset: .75 }, { transform: 'none' }], 620);
    return {
      reiniciar: () => { g.esquecer(); cara(0); nubes.forEach(nube => nube.pose(0)); },
      paso: n => {
        g.rematar();
        cara(1);
        if (n < 3) {
          soar(paxina, n);
          reactivar(paxina, `tose${n}`);
          tremer(g, corpo, 3 * n, 560);
          g.en(640, () => cara(0));
          return 0;
        }
        tremer(g, corpo, 9, 900);
        g.en(260, () => cara(2));
        g.en(340, choutar);
        nubes.forEach((nube, i) => {
          const [de, a] = nube.poses;
          g.mover(nube.el, [
            { transform: t(...de) }, { transform: t(de[0], de[1] - 44, -7, de[3] * 1.14), offset: .2 }, { transform: t(de[0], de[1] - 6, 5, de[3] * .96), offset: .34 }, { transform: t(...a) }
          ], { duration: 1500, delay: 240 + i * 120, easing: 'cubic-bezier(.45, .05, .6, 1)', fill: 'backwards' });
          nube.pose(1);
        });
        return 1500;
      },
      extra: () => { reactivar(paxina, 'outra'); tremer(g, corpo, 8, 620); choutar(); }
    };
  })($('.c-arranca'));

  /* Cavar. O brazo son tres pezas; sabendo onde ten que chegar a pa, sácanse os ángulos (as mesmas contas ca `alcanza` en
     conto5.py). Co dedo lévase a pa a onde se queira: ao tocar a area énchese e enriba do camión báleirase. */
  escenas.cava = (paxina => {
    const [x0, y0, escala, ex, ey, L1, L2, montex, chan] = $('.debuxo', paxina).dataset.cava.split(' ').map(Number);
    const g = guion();
    const [pluma, brazo, pa, camion] = ['.pluma', '.brazo-l', '.pa-e', '.camion-2'].map(selector => $(selector, paxina));
    const [c1, c2] = ['.cil-1', '.cil-2'].map(selector => $$(`${selector} path`, paxina));
    const [cara, caraCamion] = [caras(paxina, 'escavadora'), caras(paxina, 'camion')];
    // Os sitios polos que pasa o eixe da pa, vistos desde a escavadora: x, y e xiro
    const local = (x, y) => [(x - x0) / escala, (y - y0) / escala];
    const [mx] = local(montex, chan);
    const [REPOUSO, MONTE, FONDO, COLLE, ENRIBA, VERTE, SOSTEN] = [[286, -196, -26], [mx + 22, -112, -84], [mx + 6, -74, -66], [mx - 26, -96, 0], [484, -306, 4], [494, -300, -128], [286, -196, 0]];
    let [aqui, chea, vez] = [REPOUSO, false, 0];
    const poñer = ([x, y, xiro]) => {
      const d = limitar(Math.hypot(x - ex, y - ey), L1 - L2 + 20, L1 + L2 - 1);
      const a1 = Math.atan2(y - ey, x - ex) - Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d));
      const en = ([px, py], a, u, v = 0) => [px + u * Math.cos(a) - v * Math.sin(a), py + u * Math.sin(a) + v * Math.cos(a)];
      const cobado = en([ex, ey], a1, L1);
      const a2 = Math.atan2(y - cobado[1], x - cobado[0]);
      const levar = (el, [px, py], r) => { el.style.transform = `translate(${px.toFixed(1)}px, ${py.toFixed(1)}px) rotate(${r.toFixed(2)}deg)`; };
      const cilindro = ([vara, tubo], a, b) => {
        const liña = q => `M${a.map(v => v.toFixed(1)).join(' ')}L${q.map(v => v.toFixed(1)).join(' ')}`;
        vara.setAttribute('d', liña(b));
        tubo.setAttribute('d', liña([0, 1].map(i => mestura(a[i], b[i], .6))));
      };
      levar(pluma, [ex, ey], a1 * 180 / Math.PI);
      levar(brazo, cobado, a2 * 180 / Math.PI);
      levar(pa, en(cobado, a2, L2), xiro);
      cilindro(c1, [ex + 26, ey + 54], en([ex, ey], a1, 118, -30));
      cilindro(c2, en([ex, ey], a1, 112, -92), en(cobado, a2, -46, -10));
      aqui = [x, y, xiro];
    };
    const encher = si => { chea = si; pa.classList.toggle('baleira', !si); };
    // Unha viaxe: varios treitos seguidos. Se empeza outra, a de antes queda sen facer
    const viaxe = treitos => {
      const esta = ++vez;
      const seguir = i => {
        if (esta !== vez || i === treitos.length) return;
        const [a, ms, chega] = treitos[i];
        const de = aqui;
        animar(ms, k => { if (esta === vez) poñer(de.map((v, j) => mestura(v, a[j], suave(k)))); }, () => { if (esta !== vez) return; chega?.(); seguir(i + 1); });
      };
      seguir(0);
    };
    const botar = n => {
      encher(false);
      paxina.classList.add(`v${n}`);
      reactivar(paxina, 'verte');
      soar(paxina, n);
      caraCamion(1);
      cara(0);
      g.mover(camion, [{ transform: 'none' }, { transform: 'translateY(9px) scale(1.02, .95)', offset: .25 }, { transform: 'translateY(-5px) scale(.995, 1.02)', offset: .6 }, { transform: 'none' }], 620);
      g.en(700, () => caraCamion(0));
    };
    const cavar = () => chea ? [] : [[MONTE, 520, () => cara(1)], [FONDO, 200], [COLLE, 420, () => encher(true)]];
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; return true; },
      move: (dx, dy, q, agarre) => {
        if (agarre.andado < 9) return;
        const [u, v] = local(q.x, q.y);
        const [x, y] = [limitar(u + 44, 190, 520), limitar(v - 40, -400, chea ? -100 : -72)];
        // Baleira, a pa vai baixando os dentes canto máis preto está do chan
        poñer([x, y, chea ? 0 : mestura(-26, -82, limitar((y + 220) / 130, 0, 1))]);
        if (!chea && Math.abs(x - mx) < 96 && y > -104) { encher(true); cara(1); }
        const remata = paxina.feitos === 2;
        if (chea && (remata ? y < -178 : x > 440 && y < -214)) { soltar(); dar(paxina, true); }
      },
      solta: () => { if (!chea) viaxe([[REPOUSO, 520]]); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; encher(false); poñer(REPOUSO); cara(0); caraCamion(0); },
      paso: (n, coaMan) => {
        g.rematar();
        for (let k = 1; k < n; k++) paxina.classList.add(`v${k}`);
        const antes = coaMan ? [] : cavar();
        if (n < 3) {
          viaxe([...antes, ...(coaMan ? [] : [[ENRIBA, 720]]), [VERTE, 320, () => botar(n)], [VERTE, 240], [REPOUSO, 620]]);
          return 0;
        }
        // Na terceira, algo pesa moi pouco
        viaxe([...antes, [SOSTEN, 820, () => { cara(2); caraCamion(2); reactivar(paxina, 'nerviosa'); }]]);
        return coaMan ? 1100 : 2300;
      },
      extra: () => reactivar(paxina, 'nerviosa'),
      propio: true
    };
  })($('.c-cava'));

  // A máis pequena é a que ten a voz máis grande
  escenas.alto = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'escavadora');
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: () => {
        g.en(180, () => cara(1));
        g.mover($('.freada', paxina), [{ transform: 'none' }, { transform: 'translateX(16px) rotate(3.4deg)', offset: .18 }, { transform: 'translateX(-16px) rotate(-3deg)', offset: .46 }, { transform: 'translateX(-5px) rotate(1deg)', offset: .74 }, { transform: 'none' }], 1000);
        return 1300;
      },
      extra: () => reactivar(paxina, 'outra')
    };
  })($('.c-alto'));

  /* Páxinas nas que hai que ir tocando as máquinas, na orde que se queira. Quen toca fóra ou usa o botón, vai unha por unha.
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

  // Vanse apagando unha a unha, ata que se oe o mar
  escenas.silencio = (paxina => {
    const g = guion();
    const lista = maquinas(paxina);
    const cara = ['camion', 'grua', 'formigoneira'].map(quen => caras(paxina, quen));
    const hipar = () => { reactivar(paxina, 'hipa'); soar(paxina, 'hip'); };
    return {
      reiniciar: () => { g.esquecer(); lista.reiniciar(); cara.forEach(poñer => poñer(0)); },
      paso: n => {
        g.rematar();
        const k = lista.seguinte();
        cara[k - 1](1);
        paxina.classList.add(`v${k - 1}`);
        if (k === 3) g.en(760, hipar);
        return n === 3 ? 2300 : 0;
      },
      extra: hipar,
      propio: true
    };
  })($('.c-silencio'));

  // Cada zapatilla vai á roda que se queira; coas tres postas, o camión ponse nas puntas
  escenas.zapatillas = (paxina => {
    const g = guion();
    const soltas = [0, 1, 2].map(k => actor(paxina, `zapatilla-${k}`));
    const cara = caras(paxina, 'camion');
    let [usadas, rodas, man, onde, destino] = [[], [], null, null, null];
    const libre = lista => [0, 1, 2].find(k => !lista.includes(k));
    const cerca = (q, puntos, vetadas, max) => puntos.map(([x, y], k) => ({ k, d: Math.hypot(q[0] - x, q[1] - y) })).filter(({ k, d }) => !vetadas.includes(k) && d < max).sort((a, b) => a.d - b.d)[0]?.k ?? null;
    const soltar = arrastrar(paxina, {
      colle: q => { man = cerca([q.x, q.y + 22], soltas.map(({ poses }) => poses[0]), usadas, 120); return true; },
      move: (dx, dy) => {
        if (man === null) return;
        const [x, y, r, e] = soltas[man].poses[0];
        onde = [x + dx, y + dy, r * .4, e * 1.06];
        soltas[man].el.style.transform = t(...onde);
      },
      solta: ben => {
        if (man === null || !onde) return;
        destino = ben ? cerca(onde, soltas.map(({ poses }) => poses[1]), rodas, 130) : null;
        if (destino !== null) return dar(paxina, true);
        const { el, poses } = soltas[man];
        g.mover(el, [{ transform: t(...onde) }, { transform: t(...poses[0]) }], 380);
        soltas[man].pose(0);
        [man, onde] = [null, null];
      }
    });
    return {
      reiniciar: () => {
        g.esquecer();
        soltar();
        [usadas, rodas, man, onde, destino] = [[], [], null, null, null];
        soltas.forEach(({ el, pose }) => { el.classList.remove('usada'); pose(0); });
        cara(0);
      },
      paso: (n, coaMan) => {
        g.rematar();
        const i = coaMan ? man : libre(usadas);
        const j = coaMan ? destino : libre(rodas);
        const { el, poses } = soltas[i];
        const [de, a] = [coaMan ? onde : poses[0], soltas[j].poses[1]];
        [man, onde, destino] = [null, null, null];
        usadas.push(i);
        rodas.push(j);
        const ms = coaMan ? 200 : 620;
        el.style.transform = t(...a);
        g.mover(el, [{ transform: t(...de) }, ...(coaMan ? [] : [{ transform: t((de[0] + a[0]) / 2, a[1] - 96, -16, de[3]), offset: .5 }]), { transform: t(...a) }], { duration: ms, easing: 'cubic-bezier(.4, .1, .6, 1)' });
        g.en(ms, () => { el.classList.add('usada'); paxina.classList.add(`v${j}`); });
        if (n < 3) return 0;
        g.en(ms + 420, () => { paxina.classList.add('xa'); cara(1); });
        return ms + 1500;
      },
      extra: () => { if (!quieto()) $('.puntas', paxina).animate([{ translate: '0 0' }, { translate: '0 -22px', offset: .4 }, { translate: '0 4px', offset: .8 }, { translate: '0 0' }], { duration: 620, easing: 'ease-in-out' }); },
      propio: true
    };
  })($('.c-zapatillas'));

  // O tellado só baixa amodo, por moito que apure o dedo; se se tira de máis, abanéase
  escenas.tellado = (paxina => {
    const g = guion();
    const [arriba, abaixo] = $('.debuxo', paxina).dataset.baixa.split(' ').map(Number);
    const [carro, cable, colga] = ['.carro', '.cable', '.colga'].map(selector => $(selector, paxina));
    const cara = caras(paxina, 'grua');
    const AMODO = 74; // unidades por segundo
    let [altura, quere, collido, viva, antes, abalo, vez] = [arriba, arriba, false, false, 0, 0, 0];
    const poñer = v => {
      altura = v;
      colga.style.transform = `translateY(${v.toFixed(1)}px)`;
      cable.setAttribute('d', `M0 4V${v.toFixed(1)}`);
    };
    const abanear = agora => { carro.style.transform = abalo > .02 ? `rotate(${(Math.sin(agora / 260) * abalo).toFixed(2)}deg)` : ''; };
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes) / 1000;
      antes = agora;
      if (quieto()) return;
      const falta = quere - altura;
      if (collido && !feita(paxina)) {
        poñer(altura + limitar(falta, -AMODO * 2 * dt, AMODO * dt));
        abalo = Math.min(3.2, abalo + Math.max(0, falta - 70) * dt * .05);
        if (altura >= abaixo - 1.5) { soltar(); dar(paxina, true); }
      }
      abalo *= Math.exp(-dt * 1.1);
      abanear(agora);
    };
    const soltar = arrastrar(paxina, {
      colle: () => { quere = altura; return true; },
      move: (dx, dy, q, agarre) => {
        agarre.de ??= altura;
        collido = true;
        quere = limitar(agarre.de + dy, arriba - 20, abaixo);
        if (quieto()) { poñer(quere); if (altura >= abaixo - 1.5) { soltar(); dar(paxina, true); } }
      },
      solta: () => { collido = false; }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; [collido, abalo, quere] = [false, 0, arriba]; poñer(arriba); abanear(0); cara(0); },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      paso: () => {
        collido = false;
        const [de, esta] = [altura, ++vez];
        const ms = 300 + 2700 * (abaixo - de) / (abaixo - arriba);
        animar(ms, k => { if (esta === vez) poñer(mestura(de, abaixo, suave(k))); });
        g.en(ms, () => cara(1));
        return ms + 700;
      },
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => { abalo = 1.6; },
      propio: true
    };
  })($('.c-tellado'));

  // Cada brrrum sae máis baixiño ca o de antes e chega ata o ovo, que o sente
  escenas.nana = (paxina => {
    const g = guion();
    const [bx, by] = $('.debuxo', paxina).dataset.boca.split(' ').map(Number);
    const cara = caras(paxina, 'escavadora');
    const dicir = n => {
      const el = $(`.n${n}`, paxina);
      const caixa = el.getBBox();
      const [dx, dy] = [bx - caixa.x - caixa.width / 2, by - caixa.y - caixa.height / 2];
      cara(1);
      g.mover(el, [{ opacity: 0, transform: `translate(${dx}px, ${dy}px) scale(.2)`, transformOrigin: `${caixa.x + caixa.width / 2}px ${caixa.y + caixa.height / 2}px` }, { opacity: 1, offset: .4 }, { opacity: 1, transform: 'none', transformOrigin: `${caixa.x + caixa.width / 2}px ${caixa.y + caixa.height / 2}px` }], { duration: 1200, easing: 'cubic-bezier(.3, .5, .4, 1)' });
      g.en(1000, () => { cara(0); reactivar(paxina, 'sente'); });
    };
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => { g.rematar(); dicir(n); return n === 3 ? 2300 : 0; },
      extra: () => { g.rematar(); dicir(3); }
    };
  })($('.c-nana'));

  // Quen fixo crac? As máquinas din que non. Quen lle toque ao ovo xa o sabía
  escenas.crac = (paxina => {
    const g = guion();
    const lista = maquinas(paxina);
    const cara = ['camion', 'grua', 'formigoneira'].map(quen => caras(paxina, quen));
    const escavadora = caras(paxina, 'escavadora');
    const corpos = [1, 2, 3].map(k => $(`.q${k}`, paxina));
    $('.ovo-8', paxina).addEventListener('click', evento => {
      if (feita(paxina)) return;
      evento.stopPropagation();
      while (!feita(paxina)) dar(paxina, true, evento);
    });
    return {
      reiniciar: () => { g.esquecer(); lista.reiniciar(); escavadora(0); cara.forEach(poñer => poñer(0)); },
      entrar: () => g.en(900, () => { soar(paxina, 'crac'); reactivar(paxina, 'nerviosa'); }),
      paso: n => {
        g.rematar();
        const k = lista.seguinte();
        cara[k - 1](1);
        soar(paxina, `non-${k}`);
        g.mover(corpos[k - 1], [0, -7, 7, -5, 4, 0].map(dx => ({ transform: `translateX(${dx}px)` })), 620);
        g.en(900, () => cara[k - 1](0));
        if (n < 3) return 0;
        g.en(1300, () => reactivar(paxina, 'nerviosa'));
        g.en(1700, () => { paxina.classList.add('xa'); escavadora(1); cara.forEach(poñer => poñer(2)); });
        return 2500;
      },
      extra: () => reactivar(paxina, 'nerviosa'),
      propio: true
    };
  })($('.c-crac'));

  // Colle aire. Cala todo. E entón…
  escenas.nace = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'pequena');
    const outros = ['escavadora', 'grua', 'formigoneira'].map(quen => caras(paxina, quen));
    const pequena = $('.pequena', paxina);
    return {
      reiniciar: () => { g.esquecer(); cara(0); outros.forEach(poñer => poñer(0)); },
      paso: () => {
        cara(1);
        g.mover(pequena, [{ transform: 'none' }, { transform: 'scale(1.06, 1.09)', offset: .7 }, { transform: 'scale(1.07, 1.1)' }], { duration: 1500, easing: 'ease-out' });
        g.en(1550, () => { paxina.classList.add('xa'); cara(2); outros.forEach(poñer => poñer(1)); });
        g.en(1560, () => g.mover(pequena, [{ transform: 'scale(1.14, .84)' }, { transform: 'scale(.93, 1.13)', offset: .3 }, { transform: 'scale(1.04, .97)', offset: .65 }, { transform: 'none' }], 620));
        return 2500;
      },
      extra: () => reactivar(paxina, 'outra')
    };
  })($('.c-nace'));

  // Cada ruído pon unha peza da casa: a porta, a fiestra, a cheminea e, ao final, a festa
  escenas.todos = (paxina => {
    const g = guion();
    const cara = ['camion', 'grua', 'formigoneira', 'escavadora'].map(quen => caras(paxina, quen));
    let volta = 0;
    return {
      reiniciar: () => { g.esquecer(); volta = 0; cara.forEach(poñer => poñer(0)); },
      paso: n => {
        g.rematar();
        cara[n - 1](1);
        reactivar(paxina, `troula-${n}`);
        $$(`.peza-${n}:not(.berro)`, paxina).forEach((el, i) => g.mover(el, [{ transform: 'translateY(-120px)', opacity: 0 }, { transform: 'translateY(6px)', opacity: 1, offset: .6 }, { transform: 'translateY(-4px)', offset: .8 }, { transform: 'none', opacity: 1 }], { duration: 560, delay: i * 90, easing: 'ease-in', fill: 'backwards' }));
        $$(`.peza-${n}.berro`, paxina).forEach(el => {
          const { x, y, width, height } = el.getBBox();
          const transformOrigin = `${x + width / 2}px ${y + height / 2}px`;
          g.mover(el, [{ transform: 'scale(.2) rotate(-12deg)', opacity: 0, transformOrigin }, { transform: 'scale(1.18) rotate(4deg)', opacity: 1, offset: .5, transformOrigin }, { transform: 'none', opacity: 1, transformOrigin }], { duration: 520, easing: 'ease-out' });
        });
        return n === 4 ? 1700 : 0;
      },
      // Se se segue tocando, segue a troula
      extra: () => { volta = volta % 4 + 1; reactivar(paxina, `troula-${volta}`); }
    };
  })($('.c-todos'));

  // A última: todos calados e sen perder de vista a quen ten que falar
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
