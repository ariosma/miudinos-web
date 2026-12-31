/* As escenas de «O tapón que sostiña o mar». O motor está en libro.js. */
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
    return { el, poses, pose: i => { el.style.transform = t(...poses[i]); }, poñer: q => { el.style.transform = t(...q); } };
  };
  const caras = (base, quen) => {
    const lista = [...$(`[data-caras="${quen}"]`, base).children];
    return i => lista.forEach((cara, k) => { cara.style.display = k === i ? '' : 'none'; });
  };
  // O dedo colle e solta; a escena só di que fai con canto se moveu, en unidades da lámina
  const arrastrar = (paxina, { colle = () => true, move, solta = () => {} }) => {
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
      move(dx, dy, punto(paxina, evento), agarre, evento);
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
  // A cadea vai sempre do seu enganche á man, coma `cadea_d` en conto7.py
  const cadea = (paxina, selector) => {
    const trazos = $$(`${selector} path`, paxina);
    return (x0, y0, x1, y1, cae) => {
      const d = `M${x0.toFixed(1)} ${y0.toFixed(1)}Q${((x0 + x1) / 2).toFixed(1)} ${((y0 + y1) / 2 + cae).toFixed(1)} ${x1.toFixed(1)} ${y1.toFixed(1)}`;
      trazos.forEach(trazo => trazo.setAttribute('d', d));
    };
  };
  const xirado = (x, y, graos) => { const a = graos * Math.PI / 180; return [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]; };
  const choutar = (g, el, alto = 34, ms = 620) => g.mover(el, [{ transform: 'none' }, { transform: 'scale(1.07, .88)', offset: .16 }, { transform: `translateY(${-alto}px) scale(.96, 1.06)`, offset: .46 }, { transform: 'scale(1.06, .9)', offset: .76 }, { transform: 'none' }], ms);

  /* O mar. A auga sobe e baixa enteira; quen aboia vai con ela ata que toca o fondo e, daquela, déitase (as contas de `boia`
     en conto7.py). en_seco avisa cando alguén pousa ou volve aboiar. */
  const mar = (paxina, enSeco = () => {}) => {
    const [desde, ata] = $('.debuxo', paxina).dataset.marea.split(' ').map(Number);
    const auga = $$('.auga', paxina);
    const boias = $$('.boia', paxina).map(el => ({ el, nome: el.dataset.nome, seca: null, d: el.dataset.boia.split(' ').map(Number) }));
    let nivel = desde;
    const poñer = v => {
      nivel = v;
      auga.forEach(el => { el.style.transform = `translateY(${v.toFixed(1)}px)`; });
      boias.forEach(boia => {
        const [x, fondo, xiro, cala, e] = boia.d;
        boia.el.style.transform = t(x, Math.min(v + cala, fondo).toFixed(1), (xiro * limitar((v + cala - fondo + 40) / 40, 0, 1)).toFixed(2), e);
        const seca = v + cala >= fondo;
        if (seca !== boia.seca) { boia.seca = seca; enSeco(boia.nome, seca); }
      });
    };
    return { desde, ata, poñer, get nivel() { return nivel; } };
  };
  // Levar o mar dun lado ao outro co dedo. sentido: 1 baixa, -1 sobe
  const marea = (paxina, { m, sentido, ver = () => {}, ms = 2600, remate, g, xiro = () => {} }) => {
    let [de, vez] = [m.desde, 0];
    const parte = () => (m.nivel - m.desde) / (m.ata - m.desde);
    const poñer = v => { m.poñer(v); ver(parte()); };
    const soltar = arrastrar(paxina, {
      colle: () => { de = m.nivel; return true; },
      move: (dx, dy) => {
        poñer(limitar(de + dy, Math.min(m.desde, m.ata), Math.max(m.desde, m.ata)));
        xiro(dy);
        if (parte() > .82) { soltar(); dar(paxina, true); }
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(m.desde); },
      paso: () => {
        const [comezo, esta] = [m.nivel, ++vez];
        const canto = 260 + ms * (1 - parte());
        animar(canto, k => { if (esta === vez) poñer(mestura(comezo, m.ata, suave(k))); }, () => { if (esta === vez) remate(); });
        return canto + 1300;
      },
      frecha: d => { if (d === sentido) dar(paxina); },
      propio: true
    };
  };

  // Portada: o tapón abanea. Mellor non insistir
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'abanea') }))($('.c-cuberta'));

  // Tira, tira e tira. Co dedo, a nena bótase cara a atrás e a cadea ténsase
  escenas.cadea = (paxina => {
    const g = guion();
    const [mx, my, nx, ny, aro] = $('.debuxo', paxina).dataset.mans.split(' ').map(Number);
    const tapon = actor(paxina, 'tapon');
    const nena = $('.tirar', paxina);
    const liña = cadea(paxina, '.cadea-1');
    const TOPE = 105;
    let [aqui, inclina, vez] = [tapon.poses[0], 0, 0];
    const poñer = (pose, ang, cae) => {
      [aqui, inclina] = [pose, ang];
      tapon.poñer(pose);
      nena.style.transform = `translate(${nx}px, ${ny}px) rotate(${ang}deg) translate(${-nx}px, ${-ny}px)`;
      const [a, b] = xirado(mx - nx, my - ny, ang);
      const [c, d] = xirado(0, aro * pose[3], pose[2]);
      liña(nx + a, ny + b, pose[0] + c, pose[1] + d, cae);
    };
    const ata = (pose, ang, cae, ms, curva = suave) => {
      const [de, a0, esta] = [aqui, inclina, ++vez];
      animar(ms, k => { if (esta === vez) poñer(de.map((v, i) => mestura(v, pose[i], curva(k))), mestura(a0, ang, curva(k)), mestura(12, cae, k)); });
    };
    const soltar = arrastrar(paxina, {
      colle: () => { vez++; return true; },
      move: (dx, dy, q, agarre, evento) => {
        const n = paxina.feitos;
        const k = limitar(Math.hypot(dx, dy) / TOPE, 0, 1);
        const [a, b] = [tapon.poses[n], tapon.poses[Math.min(n + 1, 2)]];
        poñer(a.map((v, i) => mestura(v, b[i], k * .5)), -13 * k, mestura(34, 2, k));
        if (k === 1) { [agarre.x, agarre.y] = [evento.clientX, evento.clientY]; dar(paxina, true); }
      },
      solta: () => ata(tapon.poses[paxina.feitos], 0, 34, 260)
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(tapon.poses[0], 0, 34); },
      paso: (n, coaMan) => {
        g.rematar();
        soar(paxina, n);
        if (n < 3) {
          if (!coaMan) { poñer(aqui, -12, 2); ata(tapon.poses[n], 0, 34, 520); } else poñer(tapon.poses[n], -9, 4);
          reactivar(paxina, `treme${n}`);
          return 0;
        }
        // Sae disparado, dá unha volta e queda no aire, coma quen non fixo nada
        const [de, a, esta] = [aqui, tapon.poses[3], ++vez];
        animar(1100, k => {
          if (esta !== vez) return;
          const s = 1 - (1 - k) ** 3;
          poñer([mestura(de[0], a[0], s), mestura(de[1], a[1], s) - 130 * Math.sin(Math.PI * Math.min(1, k * 1.15)) * (1 - k * .5), mestura(0, a[2] - 360, s), a[3]], 0, mestura(0, 60, s));
        }, () => { if (esta === vez) poñer(a, 0, 60); });
        return 2100;
      },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-cadea'));

  // Baixa o mar: o remuíño vai minguando, as barcas pousan e o polbo queda sen peiteado
  escenas.baixa = (paxina => {
    const g = guion();
    const cara = { 'barca-1': caras(paxina, 'barca-1'), 'barca-2': caras(paxina, 'barca-2') };
    const polbo = actor(paxina, 'polbo');
    const funil = $('.funil', paxina);
    const m = mar(paxina, (nome, seca) => cara[nome](seca ? 1 : 0));
    let seco = false;
    const ver = () => {
      const k = limitar((m.nivel - 470) / 90, 0, 1);
      polbo.poñer(polbo.poses[0].map((v, i) => mestura(v, polbo.poses[1][i], k)));
      if (seco !== k > .8) { seco = k > .8; paxina.classList.toggle('xa', seco); if (seco) choutar(g, $('.polbo-7', polbo.el.lastElementChild), 14, 460); }
      funil.style.transform = `translateY(${m.nivel.toFixed(1)}px) scaleY(${(limitar((630 - m.nivel) / 224, 0, 1) * limitar((m.nivel - m.desde) / 26, 0, 1)).toFixed(3)})`;
    };
    const base = marea(paxina, { m, g, sentido: 1, ver, remate: () => {} });
    return {
      ...base,
      reiniciar: () => { seco = false; base.reiniciar(); },
      paso: () => { soar(paxina, 'glu1', 100); soar(paxina, 'glu2', 800); return base.paso(); },
      extra: () => reactivar(paxina, 'outra')
    };
  })($('.c-baixa'));

  /* Páxinas nas que hai que ir tocando cousas, na orde que se queira. Quen toca fóra ou usa o botón, vai unha por unha.
     Devolve cal toca agora. */
  const conta = paxina => {
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    let feitas = [];
    return {
      get feitas() { return feitas; },
      reiniciar: () => { feitas = []; frases.forEach(frase => { frase.hidden = true; }); estrelas.forEach(estrela => estrela.classList.remove('si')); },
      apuntar: k => {
        feitas.push(k);
        paxina.classList.add(`v${k - 1}`);
        frases.forEach((frase, i) => { frase.hidden = i !== k - 1; });
        estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < feitas.length));
        return k;
      }
    };
  };
  const maquinas = (paxina, tocada = () => false) => {
    const lista = conta(paxina);
    let escollida = 0;
    $('.lamina', paxina).addEventListener('click', evento => {
      if (feita(paxina)) return;
      const k = Number(evento.target.closest('.maquina')?.dataset.maquina || 0);
      if (lista.feitas.includes(k) || tocada(k, evento)) return;
      escollida = k;
      dar(paxina, true, evento);
    });
    return {
      reiniciar: () => { escollida = 0; lista.reiniciar(); },
      seguinte: () => {
        const k = escollida || [1, 2, 3].find(i => !lista.feitas.includes(i));
        escollida = 0;
        return lista.apuntar(k);
      }
    };
  };

  // A nena vai ata cada cousa e, de cada cousa, sae alguén
  escenas.fondo = (paxina => {
    const g = guion();
    const lista = maquinas(paxina);
    const nena = actor(paxina, 'nena');
    let onde = 0;
    return {
      reiniciar: () => { g.esquecer(); lista.reiniciar(); onde = 0; nena.pose(0); },
      paso: n => {
        g.rematar();
        const k = lista.seguinte();
        const [a, b] = [nena.poses[onde], nena.poses[k]];
        const lonxe = Math.abs(a[0] - b[0]);
        const ms = 380 + lonxe * 1.6;
        const pasos = Math.max(1, Math.round(lonxe / 70));
        g.mover(nena.el, Array.from({ length: pasos * 2 + 1 }, (_, i) => ({ transform: t(mestura(a[0], b[0], i / pasos / 2), mestura(a[1], b[1], i / pasos / 2) - (i % 2 ? 26 : 0), i % 2 ? (i % 4 === 1 ? 4 : -4) : 0) })), ms);
        nena.pose(k);
        onde = k;
        g.en(ms * .7, () => choutar(g, $(`.b${k}`, paxina), k === 3 ? 8 : 24, k === 3 ? 900 : 620));
        return n === 3 ? ms + 1500 : 0;
      },
      extra: () => choutar(g, $('.pasea', paxina), 44),
      propio: true
    };
  })($('.c-fondo'));

  // Colle aire, colle máis aire… e plic
  escenas.poza = (paxina => {
    const g = guion();
    const cara = caras(paxina, 'balea');
    const corpo = $('.corpo-b', paxina);
    return {
      reiniciar: () => { g.esquecer(); cara(0); },
      paso: n => {
        g.rematar();
        if (n < 3) {
          cara(1);
          soar(paxina, n);
          const f = n * .03;
          g.mover(corpo, [{ transform: 'none' }, { transform: `scale(${1 + f}, ${1 + f * 1.6})`, offset: .6 }, { transform: `scale(${1 - f * .4}, ${1 + f * 2})`, offset: .8 }, { transform: 'none' }], 1000);
          g.en(1050, () => cara(0));
          return 0;
        }
        cara(1);
        g.mover(corpo, [{ transform: 'none' }, { transform: 'scale(1.08, .86)', offset: .5 }, { transform: 'scale(.94, 1.12)', offset: .72 }, { transform: 'none' }], 1500);
        g.en(1050, () => { paxina.classList.add('xa'); cara(2); });
        return 2500;
      },
      extra: () => { reactivar(paxina, 'outra'); choutar(g, corpo, 6, 500); }
    };
  })($('.c-poza'));

  // Debaixo da barca, non. Debaixo da alga, tampouco. Quen lle toque ao polbo xa o sabía
  escenas.burato = (paxina => {
    const g = guion();
    const barca = caras(paxina, 'barca');
    const lista = maquinas(paxina, (k, evento) => {
      if (k !== 3) return false;
      evento.stopPropagation();
      while (!feita(paxina)) dar(paxina, false, evento);
      return true;
    });
    return {
      reiniciar: () => { g.esquecer(); lista.reiniciar(); barca(0); },
      paso: n => {
        g.rematar();
        const k = lista.seguinte();
        if (k === 1) barca(1);
        if (k < 3) soar(paxina, k);
        if (n < 3) return 0;
        // Os outros miran para el. El, para abaixo
        const polbo = $('.salta-p', paxina);
        g.mover(polbo, [0, -6, 6, -6, 6, -4, 0].map(x => ({ transform: `translateX(${x}px)` })), 560);
        g.en(700, () => {
          paxina.classList.add('xa');
          g.mover(polbo, [{ transform: 'translateY(60px) scale(1.12, .7)' }, { transform: 'translateY(-54px) scale(.92, 1.12)', offset: .45 }, { transform: 'translateY(6px) scale(1.03, .97)', offset: .8 }, { transform: 'none' }], 700);
        });
        return 1900;
      },
      extra: () => { reactivar(paxina, 'outra'); choutar(g, $('.salta-p', paxina), 26, 520); },
      propio: true
    };
  })($('.c-burato'));

  // Tres tapóns que non o son. Cada un marcha á súa maneira
  escenas.proba = (paxina => {
    const g = guion();
    const lista = conta(paxina);
    const [bx, by] = $('.debuxo', paxina).dataset.burato.split(' ').map(Number);
    const soltas = [0, 1, 2].map(k => actor(paxina, `tapa-${k}`));
    const [estrela, polbo] = [caras(paxina, 'estrela'), caras(paxina, 'polbo')];
    let [man, onde] = [null, null];
    const libre = () => [0, 1, 2].filter(k => !lista.feitas.includes(k + 1));
    const soltar = arrastrar(paxina, {
      colle: q => {
        man = libre().map(k => ({ k, d: Math.hypot(q.x - soltas[k].poses[0][0], q.y + 44 - soltas[k].poses[0][1]) })).filter(({ d }) => d < 84).sort((a, b) => a.d - b.d)[0]?.k ?? null;
        onde = null;
        return true;
      },
      move: (dx, dy) => {
        if (man === null) return;
        const [x, y, r, e] = soltas[man].poses[0];
        onde = [x + dx, y + dy, r * .3, e * 1.08];
        soltas[man].poñer(onde);
      },
      solta: ben => {
        if (man === null || !onde) return;
        if (ben && Math.hypot(onde[0] - bx, onde[1] - 24 - by) < 130) return dar(paxina, true);
        const { el, poses, pose } = soltas[man];
        g.mover(el, [{ transform: t(...onde) }, { transform: t(...poses[0]) }], 380);
        pose(0);
        [man, onde] = [null, null];
      }
    });
    return {
      reiniciar: () => {
        g.esquecer();
        soltar();
        lista.reiniciar();
        [man, onde] = [null, null];
        soltas.forEach(({ el, pose }) => { pose(0); el.classList.remove('usada'); });
        estrela(0);
        polbo(0);
      },
      paso: (n, coaMan) => {
        g.rematar();
        const i = man ?? libre()[0];
        const { el, poses, pose } = soltas[i];
        const de = coaMan && onde ? onde : poses[0];
        [man, onde] = [null, null];
        lista.apuntar(i + 1);
        const ms = coaMan ? 200 : 560;
        const [, oco, fin] = poses.map(p => t(...p));
        pose(2);
        const agarda = [900, 620, 700][i];
        g.mover(el, [{ transform: t(...de), easing: 'ease-in-out' }, ...(coaMan ? [] : [{ transform: t((de[0] + bx) / 2, by - 130, -10, de[3] * 1.1), offset: ms * .5 / (ms + agarda), easing: 'ease-in' }]), { transform: oco, offset: ms / (ms + agarda) }, { transform: oco }], { duration: ms + agarda });
        const dende = ms + agarda;
        polbo(0);
        if (i === 0) {
          // As burbullas fanlle cóxegas
          g.en(ms, () => { estrela(1); soar(paxina, 0); g.mover($('.corpo-t', el), Array.from({ length: 13 }, (_, k) => ({ transform: `rotate(${k % 2 ? 9 : -9}deg) translateY(${k % 3 * -5}px)` })), agarda); });
          g.en(dende, () => { estrela(2); g.mover(el, [{ transform: oco }, { transform: t((bx + poses[2][0]) / 2, by - 190, -200, 1.1), offset: .5 }, { transform: fin.replace('rotate(8deg)', 'rotate(-352deg)') }], 760); });
        } else if (i === 1) {
          g.en(ms, () => { soar(paxina, 1, 380); g.mover($('.corpo-t', el), [0, 3, -3, 4, -4, 6, -6, 0].map(x => ({ transform: `translate(${x}px, ${Math.abs(x)}px)` })), agarda); });
          g.en(dende, () => {
            g.mover(el, [{ transform: oco, easing: 'cubic-bezier(.1, .7, .4, 1)' }, { transform: t((bx + poses[2][0]) / 2, 150, 90, 1.3), offset: .5, easing: 'cubic-bezier(.6, 0, .9, .4)' }, { transform: fin }], 1050);
            g.en(1050, () => { polbo(1); choutar(g, $('.treme-p', paxina), 12, 420); });
          });
        } else {
          g.en(ms, () => g.mover($('.corpo-t', el), [{ transform: 'none' }, { transform: 'scale(1.1, .9)', offset: .5 }, { transform: 'scale(.86, 1.12)' }], agarda));
          g.en(dende - 60, () => soar(paxina, 2));
          g.en(dende, () => { g.mover(el, [{ transform: oco }, { transform: fin }], { duration: 180, easing: 'ease-in' }); g.en(180, () => el.classList.add('usada')); });
        }
        if (n < 3) return 0;
        g.en(dende + 1150, () => { polbo(2); reactivar(paxina, 'presumida'); });
        return dende + 1700;
      },
      extra: () => reactivar(paxina, 'presumida'),
      propio: true
    };
  })($('.c-proba'));

  // O sombreiro volve ser tapón
  escenas.sombreiro = (paxina => {
    const g = guion();
    const tapon = actor(paxina, 'sombreiro');
    const [cabeza, oco] = tapon.poses;
    let onde = null;
    const despeitear = () => { if (!paxina.classList.contains('xa')) paxina.classList.add('xa'); };
    const soltar = arrastrar(paxina, {
      move: (dx, dy, q, agarre) => {
        if (agarre.andado < 9) return;
        onde = [cabeza[0] + dx, cabeza[1] + dy, cabeza[2] * .4, cabeza[3] * 1.04];
        tapon.poñer(onde);
        // Sen el, a cresta sae toda
        if (Math.hypot(dx, dy) > 70) despeitear();
        if (Math.hypot(onde[0] - oco[0], onde[1] - oco[1]) < 74) { soltar(); dar(paxina, true); }
      },
      solta: ben => {
        if (!onde) return;
        if (ben && Math.hypot(onde[0] - oco[0], onde[1] - oco[1]) < 140) return dar(paxina, true);
        g.mover(tapon.el, [{ transform: t(...onde) }, { transform: t(...cabeza) }], 420);
        tapon.pose(0);
        onde = null;
        paxina.classList.remove('xa');
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); onde = null; tapon.pose(0); },
      paso: (n, coaMan) => {
        const de = coaMan && onde ? onde : cabeza;
        onde = null;
        tapon.pose(1);
        const arriba = [oco[0], oco[1] - 90, 0, oco[3]];
        const ms = coaMan ? 340 : 1050;
        g.mover(tapon.el, [{ transform: t(...de), easing: 'ease-out' }, ...(coaMan ? [] : [{ transform: t((de[0] + oco[0]) / 2, de[1] - 90, -14, oco[3]), offset: .45, easing: 'ease-in-out' }, { transform: t(...arriba), offset: .8, easing: 'ease-in' }]), { transform: t(...oco) }], ms);
        if (!coaMan) g.en(200, despeitear);
        g.en(ms, () => { despeitear(); paxina.classList.add('tapado'); g.mover($('.corpo-t', tapon.el), [{ transform: 'translateY(8px) scale(1.06, .88)' }, { transform: 'translateY(-7px) scale(.98, 1.05)', offset: .45 }, { transform: 'none' }], 460); });
        return ms + 1300;
      },
      extra: () => reactivar(paxina, 'outra'),
      propio: true
    };
  })($('.c-sombreiro'));

  // Sobe o mar: a barca esperta, o polbo péitease e a balea solta o que gardaba
  escenas.sobe = (paxina => {
    const g = guion();
    const [barca, balea] = [caras(paxina, 'barca'), caras(paxina, 'balea')];
    const polbo = actor(paxina, 'polbo');
    const m = mar(paxina, (nome, seca) => { if (nome === 'barca') barca(seca ? 0 : 1); });
    const ver = () => {
      const k = limitar((590 - m.nivel) / 110, 0, 1);
      polbo.poñer(polbo.poses[0].map((v, i) => mestura(v, polbo.poses[1][i], k)));
      paxina.classList.toggle('na-auga', k > .3);
    };
    const chorro = () => { paxina.classList.add('xa'); balea(1); reactivar(paxina, 'bota'); };
    const base = marea(paxina, { m, g, sentido: -1, ver, remate: () => g.en(250, chorro) });
    return { ...base, reiniciar: () => { base.reiniciar(); balea(0); }, paso: () => base.paso() + 500, extra: () => reactivar(paxina, 'bota') };
  })($('.c-sobe'));

  /* Cada volta da agulla é unha marea: o cangrexo quita o tapón, o mar baixa; pono, e sobe. Co dedo, a agulla vai con el
     (só cara a diante) e o mar vai coa agulla. */
  escenas.marea = (paxina => {
    const g = guion();
    const [cx, cy] = $('.debuxo', paxina).dataset.reloxo.split(' ').map(Number);
    const [mx, my, aro] = $('.debuxo', paxina).dataset.cadea.split(' ').map(Number);
    const agulla = $('.agulla', paxina);
    const [cangrexo, barca] = [caras(paxina, 'cangrexo'), caras(paxina, 'barca')];
    const tapon = actor(paxina, 'tapon');
    const liña = cadea(paxina, '.cadea-9');
    const m = mar(paxina, (nome, seca) => barca(seca ? 1 : 0));
    let [graos, vez, antes] = [0, 0, null];
    const poñer = v => {
      graos = v;
      const volta = (v % 360 + 360) % 360;
      agulla.style.transform = `rotate(${v.toFixed(1)}deg)`;
      m.poñer(mestura(m.desde, m.ata, (1 - Math.cos(v * Math.PI / 180)) / 2));
      // O tapón está fóra mentres o mar baixa
      const fora = limitar(Math.min(volta / 22, (190 - volta) / 22), 0, 1);
      const pose = tapon.poses[0].map((w, i) => mestura(w, tapon.poses[1][i], fora));
      tapon.poñer(pose);
      const [a, b] = xirado(0, aro * pose[3], pose[2]);
      liña(mx, my, pose[0] + a, pose[1] + b, mestura(26, 8, fora));
    };
    const angulo = q => Math.atan2(q.y - cy, q.x - cx) * 180 / Math.PI;
    const soltar = arrastrar(paxina, {
      colle: q => { vez++; antes = angulo(q); return true; },
      move: (dx, dy, q) => {
        const agora = angulo(q);
        const salto = ((agora - antes + 540) % 360) - 180;
        antes = agora;
        if (Math.hypot(q.x - cx, q.y - cy) < 16) return;
        cangrexo(1);
        vez++;
        const meta = (paxina.feitos + 1) * 360;
        poñer(limitar(graos + salto, paxina.feitos * 360, meta));
        if (graos >= meta - 14) dar(paxina, true);
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); cangrexo(0); barca(0); },
      paso: n => {
        g.rematar();
        cangrexo(1);
        const [de, a, esta] = [graos, n * 360, ++vez];
        const ms = Math.max(160, 2300 * (a - de) / 360);
        const fin = () => { if (n === 2) { cangrexo(2); barca(2); choutar(g, $('.corpo-c', paxina), 14); } };
        animar(ms, k => { if (esta === vez) poñer(mestura(de, a, ms < 400 ? k : suave(k))); }, () => { if (esta === vez || n === 2) fin(); });
        return ms + 900;
      },
      extra: () => choutar(g, $('.corpo-c', paxina), 14),
      propio: true
    };
  })($('.c-marea'));

  // A última: todos miran para quen ten o dedo enriba do tapón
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
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.1, .1, .3, .5] : [.4, .4, .22, .26]; },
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
