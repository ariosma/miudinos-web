/* As escenas de «O robot que aprendeu a dicir non». O motor está en libro.js. */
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
      move(dx, dy, punto(paxina, evento), agarre);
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

  // O que pesa recibir unha cousa máis: afúndese e volve
  const afundir = (g, el, forza = 1) => g.mover(el, [{ transform: 'none' }, { transform: `scale(${1 + .03 * forza}, ${1 - .06 * forza})`, offset: .3 }, { transform: `scale(${1 - .012 * forza}, ${1 + .02 * forza})`, offset: .65 }, { transform: 'none' }], 480);
  // Unha cousa que voa dun sitio a outro, por riba
  const voar = (g, el, de, a, ms, alto = 90, delay = 0) => {
    el.style.transform = t(...a);
    g.mover(el, [{ transform: t(...de) }, { transform: t(mestura(de[0], a[0], .55), Math.min(de[1], a[1]) - alto, mestura(de[2], a[2], .5) - 14, mestura(de[3], a[3], .5)), offset: .55 }, { transform: t(...a) }], { duration: ms, delay, easing: 'cubic-bezier(.4, .1, .6, 1)', fill: 'backwards' });
  };

  escenas.cuberta = (paxina => ({ extra: () => { reactivar(paxina, 'tenrura'); reactivar(paxina, 'preme'); } }))($('.c-cuberta'));

  // Só ten un botón
  escenas.boton = (paxina => {
    const g = guion();
    const [cara, brazos] = [caras(paxina, 'robot'), caras(paxina, 'brazos')];
    const corpo = $('.corpo-r', paxina);
    const saltar = () => g.mover(corpo, [{ transform: 'none' }, { transform: 'scale(1.05, .9)', offset: .2 }, { transform: 'translateY(-26px) scale(.97, 1.05)', offset: .5 }, { transform: 'scale(1.03, .95)', offset: .8 }, { transform: 'none' }], 620);
    return {
      reiniciar: () => { g.esquecer(); cara(0); brazos(0); },
      paso: () => {
        reactivar(paxina, 'preme');
        g.en(260, () => { paxina.classList.add('xa'); cara(1); brazos(1); saltar(); });
        return 1200;
      },
      extra: () => { reactivar(paxina, 'preme'); reactivar(paxina, 'outra'); saltar(); }
    };
  })($('.c-boton'));

  /* As cousas da gaivota vanse poñendo unha enriba doutra na orde en que chegan. Van dentro do robot, así que
     os puntos da lámina hai que pasalos ás súas medidas. */
  escenas.galletas = (paxina => {
    const g = guion();
    const [bx, by, e] = $('.debuxo', paxina).dataset.robot.split(' ').map(Number);
    const local = q => [(q.x - bx) / e, (q.y - by) / e];
    const cousas = ['caixa', 'frasco', 'prato'].map(nome => actor(paxina, `cousa-${nome}`));
    const ALTOS = [50, 62, 35];
    const [cara, corpo] = [caras(paxina, 'robot'), $('.corpo-r', paxina)];
    let [postas, man, onde] = [[], null, null];
    const sitio = () => [-182, -231 - postas.reduce((suma, k) => suma + ALTOS[k], 0), 0, 1];
    const soltar = arrastrar(paxina, {
      colle: q => {
        const [x, y] = local(q);
        man = cousas.map(({ poses }, k) => ({ k, d: Math.hypot(x - poses[0][0], y + 26 - poses[0][1]) })).filter(({ k, d }) => !postas.includes(k) && d < 95).sort((a, b) => a.d - b.d)[0]?.k ?? null;
        onde = null;
        if (man !== null) cousas[man].el.parentNode.append(cousas[man].el);
        return true;
      },
      move: (dx, dy) => {
        if (man === null) return;
        const [x, y] = cousas[man].poses[0];
        onde = [x + dx / e, y + dy / e, 4, 1.06];
        cousas[man].el.style.transform = t(...onde);
      },
      solta: ben => {
        if (man === null || !onde) return;
        const [x, y] = sitio();
        // Abonda con achegalas ao robot: a man vai buscalas
        if (ben && (Math.hypot(onde[0] - x, onde[1] - y) < 150 || onde[0] > -230 && onde[1] < 0)) return dar(paxina, true);
        const { el, poses, pose } = cousas[man];
        g.mover(el, [{ transform: t(...onde) }, { transform: t(...poses[0]) }], 380);
        pose(0);
        [man, onde] = [null, null];
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); [postas, man, onde] = [[], null, null]; cousas.forEach(({ pose }) => pose(0)); cara(0); },
      paso: (n, coaMan) => {
        g.rematar();
        const k = coaMan ? man : [0, 1, 2].find(i => !postas.includes(i));
        const a = sitio();
        const de = coaMan ? onde : cousas[k].poses[0];
        const ms = coaMan ? 260 : 680;
        [man, onde] = [null, null];
        postas.push(k);
        voar(g, cousas[k].el, de, a, ms, coaMan ? 16 : 70);
        g.en(ms, () => { afundir(g, corpo); soar(paxina, 'si'); cara(n === 3 ? 2 : 1); });
        return n === 3 ? ms + 900 : 0;
      },
      extra: () => { afundir(g, corpo); soar(paxina, 'si'); },
      propio: true
    };
  })($('.c-galletas'));

  // A manivela estira o brazo. Dá igual para onde se xire: cada volta leva a man ao seguinte sitio
  escenas.costas = (paxina => {
    const g = guion();
    const datos = $('.debuxo', paxina).dataset;
    const [bx, by, e] = datos.robot.split(' ').map(Number);
    const [mx, my] = datos.eixe.split(' ').map(Number);
    const puntos = datos.trazado.split(';').map(q => q.split(' ').map(Number));
    const [manivela, man, tubos] = [$('.manivela', paxina), $('.man-3', paxina), $$('.tubo', paxina)];
    const [cara, cangrexo] = [caras(paxina, 'robot'), caras(paxina, 'cangrexo')];
    const VOLTA = 270; // graos que hai que xirar en cada paso
    let [avance, xiro, antes, vez] = [0, 24, null, 0];
    const poñer = v => {
      avance = limitar(v, 0, 3);
      const i = Math.min(2, Math.floor(avance));
      const k = suave(avance - i);
      const [x, y] = [0, 1].map(j => mestura(puntos[i][j], puntos[i + 1][j], k));
      const d = `M86 -174Q${((86 + x) / 2 + 10).toFixed(1)} ${(Math.min(y, -174) - 96).toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}`;
      tubos.forEach(tubo => tubo.setAttribute('d', d));
      man.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`;
    };
    const xirar = graos => { xiro = graos; manivela.style.transform = `translate(${mx}px, ${my}px) rotate(${xiro.toFixed(1)}deg)`; };
    const angulo = q => {
      const [dx, dy] = [q.x - bx - mx * e, q.y - by - my * e];
      return Math.hypot(dx, dy) < 12 ? null : Math.atan2(dy, dx) * 180 / Math.PI;
    };
    const soltar = arrastrar(paxina, {
      colle: q => { antes = angulo(q); return true; },
      move: (dx, dy, q, agarre) => {
        const agora = angulo(q);
        if (agora === null || antes === null || agarre.andado < 9) { antes = agora ?? antes; return; }
        const paso = ((agora - antes + 540) % 360) - 180;
        antes = agora;
        vez++;
        cara(1);
        xirar(xiro + paso);
        const chega = avance + Math.abs(paso) / VOLTA;
        poñer(Math.min(chega, paxina.feitos + 1));
        if (chega >= paxina.feitos + 1) dar(paxina, true);
      },
      solta: () => { if (!feita(paxina)) cara(0); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); xirar(24); cara(0); cangrexo(0); },
      paso: (n, coaMan) => {
        g.rematar();
        const [de, xiroDe, esta] = [avance, xiro, ++vez];
        const ms = coaMan ? 0 : 950;
        cara(1);
        if (!coaMan) animar(ms, k => { if (esta === vez) { poñer(mestura(de, n, k)); xirar(xiroDe + 360 * suave(k)); } });
        if (n < 3) {
          g.en(ms, () => soar(paxina, n));
          if (!coaMan) g.en(ms + 60, () => { if (!feita(paxina)) cara(0); });
          return 0;
        }
        g.en(ms + 120, () => { paxina.classList.add('xa'); cara(2); cangrexo(1); });
        return ms + 1200;
      },
      extra: () => { const [de, esta] = [xiro, ++vez]; animar(700, k => { if (esta === vez) xirar(de + 360 * suave(k)); }); },
      propio: true
    };
  })($('.c-costas'));

  // De dúas en dúas, ata oito
  escenas.polbo = (paxina => {
    const g = guion();
    const cousas = ['libro', 'espertador', 'tetera', 'balon', 'maceta', 'taza', 'bufanda', 'paraugas'].map(nome => actor(paxina, `cousa-${nome}`));
    const [cara, corpo] = [caras(paxina, 'robot'), $('.corpo-r', paxina)];
    return {
      reiniciar: () => { g.esquecer(); cousas.forEach(({ pose }) => pose(0)); cara(0); },
      paso: n => {
        g.rematar();
        reactivar(paxina, 'preme');
        [0, 1].forEach(i => { const { el, poses } = cousas[(n - 1) * 2 + i]; voar(g, el, poses[0], poses[1], 640, 60, i * 170); });
        soar(paxina, n, 120);
        cara(1);
        g.en(640, () => afundir(g, corpo, .8));
        g.en(860, () => { if (n === 4) cara(2); });
        return n === 4 ? 1500 : 0;
      },
      extra: () => { reactivar(paxina, 'tenrura'); soar(paxina, 4); }
    };
  })($('.c-polbo'));

  // Cada «si» sae máis pequeno e o robot queda máis torto
  escenas.percha = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'robot');
    const DESDE = { 1: 'translate(-90px, 20px) rotate(-30deg)', 2: 'translate(170px, 180px)', 3: 'translate(150px, -30px) rotate(24deg)' };
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        reactivar(paxina, 'preme');
        g.mover($(`.peza-${n}`, paxina), [{ transform: DESDE[n], opacity: .4 }, { transform: 'translate(0, -40px)', opacity: 1, offset: .6 }, { transform: 'none' }], { duration: 620, easing: 'cubic-bezier(.4, .1, .5, 1)' });
        soar(paxina, n, 160);
        cara(n);
        return n === 3 ? 1700 : 0;
      },
      extra: () => { reactivar(paxina, 'preme'); soar(paxina, 3); }
    };
  })($('.c-percha'));

  /* O botón non sobe. Tirando del, estírase o resorte e vai o robot detrás; se se solta antes de tempo, volve.
     As mesmas contas ca `resorte` en conto15.py. */
  escenas.atasco = (paxina => {
    const g = guion();
    const datos = $('.debuxo', paxina).dataset;
    const escala = Number(datos.robot.split(' ')[2]);
    const [bx, by] = datos.boton.split(' ').map(Number);
    const [tapa, resorte, corpo] = [$('.tapa-6', paxina), $('.resorte', paxina), $('.corpo-r', paxina)];
    const cara = caras(paxina, 'robot');
    const [SOLTA, FIN] = [96, [66, 12, 24]];
    let [aqui, vez] = [[0, 0, 0], 0];
    const poñer = (x, y, r = 0) => {
      aqui = [x, y, r];
      const d = Math.hypot(x, y);
      const afundido = d < 6 ? ' scale(.95)' : '';
      tapa.style.transform = `translate(${(bx + x).toFixed(1)}px, ${(by + y).toFixed(1)}px) rotate(${r.toFixed(1)}deg)${afundido}`;
      const [ux, uy] = d ? [x / d, y / d] : [0, 0];
      resorte.setAttribute('d', d < 6 ? '' : `M${bx} ${by}` + Array.from({ length: 8 }, (_, i) => {
        const [k, s] = [(i + 1) / 9, i % 2 ? 10 : -10];
        return `L${(bx + x * k + uy * s).toFixed(1)} ${(by + y * k - ux * s).toFixed(1)}`;
      }).join(''));
      // O corpo resístese, pero vai un pouco detrás
      corpo.style.transform = feita(paxina) ? '' : `translate(${(x * .1).toFixed(1)}px, ${(y * .06).toFixed(1)}px) rotate(${(x * .035).toFixed(2)}deg)`;
    };
    const levar = (a, ms, curva, fin) => {
      const [de, esta] = [aqui, ++vez];
      animar(ms, k => { if (esta === vez) poñer(...de.map((v, i) => mestura(v, a[i], curva(k)))); }, () => { if (esta === vez) fin?.(); });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; return true; },
      move: (dx, dy, q, agarre) => {
        if (agarre.andado < 9) return;
        const largo = Math.hypot(dx, dy) / escala;
        const estira = Math.min(largo * .72, SOLTA + 4);
        const k = largo ? estira / largo / escala : 0;
        cara(1);
        poñer(dx * k, dy * k, dx * k * .1);
        if (estira >= SOLTA) dar(paxina, true);
      },
      solta: () => { cara(0); soar(paxina, 'ñic'); levar([0, 0, 0], 620, mola); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0, 0); cara(0); },
      entrar: () => g.en(900, () => soar(paxina, 'clonc')),
      paso: (n, coaMan) => {
        const ms = coaMan ? 0 : 900;
        const saltar = () => {
          cara(2);
          levar(FIN, 760, mola);
          g.en(420, () => {
            paxina.classList.add('xa');
            cara(3);
            g.mover(corpo, [{ transform: 'none' }, { transform: 'scale(.98, 1.03)', offset: .3 }, { transform: 'scale(1.01, .98)', offset: .6 }, { transform: 'none' }], 520);
          });
        };
        if (coaMan) saltar();
        else {
          cara(1);
          levar([70, 62, 8], ms, k => k * k * (1 + .12 * Math.sin(k * 22)));
          g.en(ms, saltar);
        }
        return ms + 1700;
      },
      extra: () => { reactivar(paxina, 'outra'); g.mover(corpo, [0, -9, 9, -6, 4, 0].map(x => ({ transform: `translateX(${x}px)` })), 560); },
      propio: true
    };
  })($('.c-atasco'));

  // Van abrindo os ollos dun en dun. Mentres, a pluma baixa
  escenas.ollos = (paxina => {
    const g = guion();
    const cara = Object.fromEntries(['gaivota', 'polbo', 'cangrexo', 'nena', 'robot'].map(quen => [quen, caras(paxina, quen)]));
    const pluma = actor(paxina, 'pluma');
    const caer = n => {
      const [de, a] = [pluma.poses[n - 1], pluma.poses[n]];
      pluma.pose(n);
      g.mover(pluma.el, [{ transform: t(...de) }, { transform: t(mestura(de[0], a[0], .7) + 60, mestura(de[1], a[1], .35), de[2] + 20), offset: .4 }, { transform: t(mestura(de[0], a[0], .8) - 40, mestura(de[1], a[1], .75), a[2] - 16), offset: .75 }, { transform: t(...a) }], 1500);
    };
    return {
      reiniciar: () => { g.esquecer(); Object.values(cara).forEach(poñer => poñer(0)); pluma.pose(0); },
      paso: n => {
        g.rematar();
        caer(n);
        if (n === 1) cara.gaivota(1);
        if (n === 2) { cara.polbo(1); g.en(260, () => cara.cangrexo(1)); }
        if (n < 3) return 0;
        cara.robot(1);
        g.en(500, () => cara.nena(1));
        g.en(1450, () => { soar(paxina, 'plof'); cara.robot(2); });
        return 2300;
      },
      extra: () => soar(paxina, 'plof')
    };
  })($('.c-ollos'));

  // Que non. Mira a galleta. Que si
  escenas.galleta = (paxina => {
    const g = guion();
    const galleta = actor(paxina, 'galleta');
    const [cara, brazo, trabada] = ['robot', 'brazo', 'galleta'].map(quen => caras(paxina, quen));
    const boca = $('.debuxo', paxina).dataset.boca.split(' ').map(Number);
    let onde = null;
    const soltar = arrastrar(paxina, {
      colle: () => true,
      move: (dx, dy) => {
        const [x, y] = galleta.poses[0];
        onde = [x + dx, y + dy, dx * .06, 1.1];
        galleta.el.style.transform = t(...onde);
        if (Math.hypot(onde[0] - boca[0], onde[1] - boca[1]) < 128) dar(paxina, true);
      },
      solta: () => {
        if (!onde) return;
        g.mover(galleta.el, [{ transform: t(...onde) }, { transform: t(...galleta.poses[0]) }], 420);
        galleta.pose(0);
        onde = null;
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); onde = null; galleta.pose(0); cara(0); brazo(0); trabada(0); },
      paso: (n, coaMan) => {
        const [mesa, lonxe, papo] = galleta.poses;
        const preto = coaMan && onde ? onde : [boca[0] + 96, boca[1] + 10, -8, 1.1];
        const ms = coaMan ? 0 : 700;
        onde = null;
        if (!coaMan) voar(g, galleta.el, mesa, preto, ms, 40);
        g.en(ms, () => {
          cara(1);
          brazo(1);
          soar(paxina, 'non');
          galleta.pose(1);
          g.mover(galleta.el, [{ transform: t(...preto) }, { transform: t(lonxe[0] + 26, lonxe[1] - 10, 40, 1), offset: .5 }, { transform: t(...lonxe) }], { duration: 460, easing: 'ease-out' });
        });
        g.en(ms + 1250, () => { cara(2); brazo(0); });
        g.en(ms + 2350, () => {
          paxina.classList.add('xa');
          brazo(2);
          cara(3);
          trabada(1);
          galleta.pose(2);
          g.mover(galleta.el, [{ transform: t(...lonxe) }, { transform: t(...papo) }], { duration: 170, easing: 'ease-in' });
        });
        return ms + 3500;
      },
      extra: () => reactivar(paxina, 'tenrura'),
      propio: true
    };
  })($('.c-galleta'));

  // Quen toca o botón chega tarde: a man do robot xa está alí
  escenas.dous = (paxina => {
    const g = guion();
    const [cara, brazo] = [caras(paxina, 'robot'), caras(paxina, 'brazo')];
    const [baixa, coxin] = [$('.baixa', paxina), $('.coxin-9', paxina)];
    const tapar = () => { brazo(1); cara(1); soar(paxina, 'non'); };
    const [DE_PE, SENTADO] = ['translateY(0px)', 'translateY(16px)'];
    return {
      reiniciar: () => { g.esquecer(); cara(0); brazo(0); baixa.style.transform = DE_PE; },
      paso: () => {
        tapar();
        g.mover(coxin, [{ transform: 'translateX(-900px) rotate(-20deg)' }, { transform: 'translateX(14px)', offset: .8 }, { transform: 'none' }], { duration: 620, delay: 1150, easing: 'ease-out', fill: 'backwards' });
        g.mover(baixa, [{ transform: DE_PE }, { transform: 'translateY(-46px)', offset: .5 }, { transform: 'translateY(26px) scale(1.03, .95)', offset: .82 }, { transform: SENTADO }], { duration: 760, delay: 1350, easing: 'ease-in-out', fill: 'backwards' });
        g.en(1720, () => { paxina.classList.add('xa'); });
        g.en(2060, () => { cara(2); brazo(2); });
        baixa.style.transform = SENTADO;
        return 2700;
      },
      extra: () => { g.rematar(); tapar(); g.en(1100, () => { cara(2); brazo(2); }); }
    };
  })($('.c-dous'));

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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.12, .12, .26, .56] : [.5, .42, .24, .16]; },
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
