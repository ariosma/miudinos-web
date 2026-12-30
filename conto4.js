/* As escenas de «O foguete que deitou os planetas». O motor está en libro.js. */
'use strict';
escenasDoConto(({ $, $$, libro, quieto, limitar, agardar, pausa, animar, suave, reactivar, punto, dar }) => {
  const escenas = {};
  const raiz = document.documentElement;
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

  /* A cadea da lámpada: tírase dela co dedo, ou tocando, e fai clic. É o primeiro xesto do conto e tamén o último. */
  const cadea = (paxina, clic) => {
    const grupo = $('.lampada .cadea', paxina);
    const [elos, bola, longo] = [$('.elos', grupo), $('.boliña', grupo), Number(grupo.dataset.longo)];
    const [TIRA, ESCALA] = [40, .72]; // canto hai que baixala para que faga clic; tamaño da lámpada na lámina
    let [tira, vez, desde, espera] = [0, 0, 0, 0];
    const tirar = d => {
      tira = d;
      elos.setAttribute('d', `M0 4V${(longo - 2 + d).toFixed(1)}`);
      bola.style.transform = `translateY(${(longo + 9 + d).toFixed(1)}px)`;
    };
    // Volve ao seu sitio, abaneando
    const recoller = (de = tira) => {
      const esta = ++vez;
      animar(700, k => { if (esta === vez) tirar(k === 1 ? 0 : de * Math.exp(-6 * k) * Math.cos(k * 16)); });
    };
    const soltar = arrastrar(paxina, {
      move: (dx, dy, q, agarre) => {
        const baixa = (dy - desde) / ESCALA;
        // Un tirón, un clic: se se segue baixando, o seguinte agarda un respiro
        if (performance.now() < espera) { desde = dy; return; }
        vez++;
        tirar(limitar(baixa, 0, TIRA));
        if (baixa < TIRA) return;
        [desde, espera] = [dy, performance.now() + pausa(280)];
        dar(paxina, true);
        recoller(TIRA);
      },
      solta: () => { desde = 0; recoller(); }
    });
    $('.lamina', paxina).addEventListener('pointerdown', () => { desde = 0; }, true);
    return {
      reiniciar: () => { vez++; [desde, espera] = [0, 0]; soltar(); tirar(0); },
      paso: (n, coaMan) => {
        if (!coaMan) {
          const esta = ++vez;
          animar(150, k => { if (esta === vez) tirar(TIRA * suave(k)); }, () => { if (esta === vez) recoller(TIRA); });
        }
        soar(paxina, n, coaMan ? 0 : 120);
        return clic(n);
      }
    };
  };

  // Portada: todos espertos. Se se tocan, choutan un detrás doutro
  escenas.cuberta = (paxina => ({
    extra: () => $$('.boia, .bota-m, .protagonista', paxina).forEach((el, i) => {
      if (!quieto()) el.animate([{ translate: '0 0' }, { translate: '0 -26px', offset: .36 }, { translate: '0 5px', offset: .74 }, { translate: '0 0' }], { duration: 720, delay: i * 70, easing: 'ease-in-out' });
    })
  }))($('.c-cuberta'));

  // Clic, clic, clic: a lámpada colle forza e sae pola fiestra
  escenas.cadea = (paxina => {
    const g = guion();
    const [lampada, fora] = [actor(paxina, 'lampada'), actor(paxina, 'voa-1')];
    const [nena, gaivota, treme] = [$('.nena-1', paxina), $('.gaivota-1', paxina), $('.lampada .treme', paxina)];
    const tremer = (forza, ms) => g.mover(treme, [0, -1, 1, -.8, .8, -.4, 0].map(k => ({ transform: `rotate(${k * forza}deg) translateY(${-Math.abs(k) * forza}px)` })), ms);
    const xogo = cadea(paxina, n => {
      g.rematar();
      if (n < 3) { tremer(n * 1.6, 420); return 0; }
      const [mx, my, , e] = lampada.poses[0];
      const [x1, y1, r1, e1] = fora.poses[1];
      paxina.classList.add('despega');
      tremer(3.4, 560);
      // A nena e a gaivota métense dun chouto; nin así esperta
      [[nena, 172, -66, .16, 0], [gaivota, 246, 12, .2, 130]].forEach(([el, dx, dy, k, atraso]) => g.mover(el, [
        { transform: 'none', opacity: 1 }, { transform: `translate(${dx * .4}px, ${dy - 90}px) scale(.8)`, opacity: 1, offset: .45 }, { transform: `translate(${dx}px, ${dy}px) scale(${k})`, opacity: 1, offset: .94 }, { transform: `translate(${dx}px, ${dy}px) scale(${k})`, opacity: 0 }
      ].map(c => ({ transformOrigin: `${mx - dx}px ${my - 80 - dy}px`, ...c })), { duration: 520, delay: 160 + atraso, easing: 'ease-in-out', fill: 'both' }));
      g.mover(lampada.el, [
        { transform: t(mx, my, 0, e) }, { transform: t(mx, my + 9, 0, e * .97), offset: .2 }, { transform: t(mx - 8, my - 46, -6, e), offset: .42 }, { transform: t(mx + 60, my - 60, 18, e * .94), offset: .66 }, { transform: t(740, 474, 30, .6) }
      ], { duration: 900, delay: 700, easing: 'cubic-bezier(.5, .1, .6, .9)', fill: 'both' });
      g.en(1600, () => {
        paxina.classList.remove('despega');
        g.mover(fora.el, [{ transform: t(740, 474, 30, .6) }, { transform: t(812, 414, 18, .54), offset: .6 }, { transform: t(x1, y1, r1, e1) }], { duration: 1100, easing: 'cubic-bezier(.2, .6, .4, 1)' });
      });
      return 2100;
    });
    return {
      reiniciar: () => { g.esquecer(); xogo.reiniciar(); lampada.pose(0); fora.pose(1); },
      paso: xogo.paso,
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => reactivar(paxina, 'abanea'),
      propio: true
    };
  })($('.c-cadea'));

  /* Mercurio dá voltas ao Sol sen parar. Se se lle acerta, cáese nas mans; se non, á terceira vai a vencida. */
  escenas.mercurio = (paxina => {
    const g = guion();
    const [cx, cy, rx, ry, xiro] = $('.debuxo', paxina).dataset.orbita.split(' ').map(Number);
    const [tras, diante, foguete, deitado] = ['.corre-m.tras', '.corre-m.diante', '.flota', '.arrola'].map(selector => $(selector, paxina));
    const [cos, sen] = [Math.cos(xiro * Math.PI / 180), Math.sin(xiro * Math.PI / 180)];
    const COMEZO = 58;
    let [viva, antes, angulo, presa, salto, directo] = [false, 0, COMEZO, 1, 0, false];
    const onde = () => {
      const a = angulo * Math.PI / 180;
      const [u, v] = [rx * Math.cos(a), ry * Math.sin(a)];
      return { x: cx + u * cos - v * sen, y: cy + u * sen + v * cos - salto, e: 1 + .2 * Math.sin(a), diante: Math.sin(a) > 0 };
    };
    const pintar = () => {
      const q = onde();
      // Por detrás do Sol vai cara ao outro lado
      [tras, diante].forEach((el, i) => {
        el.style.display = q.diante === Boolean(i) ? 'inline' : 'none';
        el.style.transform = `translate(${q.x.toFixed(1)}px, ${q.y.toFixed(1)}px) scale(${(q.diante ? q.e : -q.e).toFixed(3)}, ${q.e.toFixed(3)})`;
      });
    };
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes);
      antes = agora;
      if (quieto() || feita(paxina)) return;
      presa += (1 - presa) * (1 - Math.exp(-dt / 700));
      angulo = (angulo - dt * .108 * presa * (onde().diante ? 1 : 1.5)) % 360;
      pintar();
    };
    const esquivar = n => {
      presa = 3.1;
      soar(paxina, n);
      animar(520, k => { salto = 64 * Math.sin(Math.PI * k); });
      g.mover(foguete, [{ transform: 'none' }, { transform: 'translate(-34px, 10px) rotate(-7deg)', offset: .35 }, { transform: 'translate(6px, -4px) rotate(2deg)', offset: .75 }, { transform: 'none' }], 760);
    };
    const pillar = () => {
      const [de, matriz, base] = [onde(), deitado.getScreenCTM(), $('.debuxo', paxina).getScreenCTM().inverse()];
      if (quieto() || !matriz) { [tras, diante].forEach(el => { el.style.display = ''; }); return 0; }
      const m = base.multiply(matriz);
      const [x, y, e, r] = [m.e, m.f, Math.hypot(m.a, m.b), Math.atan2(m.b, m.a) * 180 / Math.PI];
      paxina.classList.add('no-aire');
      tras.style.display = 'none';
      diante.style.display = 'inline';
      animar(560, k => {
        const s = suave(k);
        diante.style.transform = t(mestura(de.x, x, s).toFixed(1), (mestura(de.y, y, s) - 90 * Math.sin(Math.PI * k)).toFixed(1), (r * s).toFixed(1), mestura(de.e, e, s).toFixed(3));
      });
      g.en(570, () => { paxina.classList.remove('no-aire'); [tras, diante].forEach(el => { el.style.display = ''; }); });
      return 1300;
    };
    $('.lamina', paxina).addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button) return;
      const [p, q] = [punto(paxina, evento), onde()];
      directo = Math.hypot(p.x - q.x, p.y - q.y) < 96;
      if (!directo) return dar(paxina, true);
      while (!feita(paxina)) dar(paxina, true);
      directo = false;
    });
    return {
      reiniciar: () => { g.esquecer(); paxina.classList.remove('no-aire'); [angulo, presa, salto, directo] = [COMEZO, 1, 0, false]; pintar(); },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      paso: n => {
        g.rematar();
        if (n === 3) return pillar();
        if (!directo) esquivar(n);
        return 0;
      },
      extra: () => reactivar(paxina, 'corre-soño'),
      propio: true
    };
  })($('.c-mercurio'));

  // As tres mantas de nubes: quítanse tirando delas para onde se queira e acaban dobradas
  escenas.venus = (paxina => {
    const g = guion();
    const [vx, vy] = $('.debuxo', paxina).dataset.venus.split(' ').map(Number);
    const mantas = [0, 1, 2].map(k => $(`.m${k}`, paxina));
    const dobras = [0, 1, 2].map(k => $(`.d${k}`, paxina));
    const mirar = caras(paxina, 'venus');
    const levar = (el, dx, dy, r = 0, e = 1) => { el.style.transform = t(vx + dx, vy + dy, r, e); };
    let [dx0, dy0, vez] = [0, 0, 0];
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        vez++;
        [dx0, dy0] = [dx, dy];
        levar(mantas[paxina.feitos], dx, dy, limitar(dx * .06, -14, 14));
        if (Math.hypot(dx, dy) > 150) { dar(paxina, true); return soltar(); }
      },
      solta: ben => {
        if (ben && Math.hypot(dx0, dy0) > 56) return dar(paxina, true);
        const [el, a, b, esta] = [mantas[paxina.feitos], dx0, dy0, ++vez];
        animar(420, k => { if (esta === vez) levar(el, a * (1 - suave(k)), b * (1 - suave(k))); });
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; [dx0, dy0] = [0, 0]; mantas.forEach(el => { el.style.display = ''; levar(el, 0, 0); }); mirar(0); },
      paso: (n, coaMan) => {
        g.rematar();
        const [el, dobra] = [mantas[n - 1], dobras[n - 1]];
        const [a, b] = coaMan ? [dx0, dy0] : [0, 0];
        [dx0, dy0] = [0, 0];
        // Voa ata as mans da nena e chega alí xa dobrada
        if (!quieto()) {
          const [x, y] = [216, 152 - n * 24];
          el.style.display = 'inline';
          g.mover(el, [{ transform: t(vx + a, vy + b, a * .06) }, { transform: t(vx + a * .5 + 60, vy + Math.min(b, 0) - 150, 16, .8), offset: .45 }, { transform: t(vx + x, vy + y, 4, .24), opacity: 1, offset: .94 }, { transform: t(vx + x, vy + y, 4, .22), opacity: 0 }], { duration: 860, easing: 'cubic-bezier(.4, .1, .5, 1)', fill: 'both' });
          g.mover(dobra, [{ opacity: 0, transform: 'translateY(-26px)', offset: 0 }, { opacity: 0, transform: 'translateY(-26px)', offset: .68 }, { opacity: 1, transform: 'translateY(4px) scale(1.04, .86)', offset: .84 }, { opacity: 1, transform: 'none', offset: 1 }], 1150);
        }
        g.en(260, () => mirar(n));
        g.en(880, () => { el.style.display = ''; });
        if (n === 3) g.mover($('.planeta', paxina), [{ transform: 'none' }, { transform: 'scale(1.05, 1.03)', offset: .4 }, { transform: 'scale(.985)', offset: .75 }, { transform: 'none' }], { duration: 1500, delay: 500, easing: 'ease-in-out' });
        return n === 3 ? 1700 : 0;
      },
      extra: () => reactivar(paxina, 'respira'),
      propio: true
    };
  })($('.c-venus'));

  // A saba: sacódese arriba e abaixo; a area sae voando e as lúas espirran
  escenas.marte = (paxina => {
    const g = guion();
    const [cx, cy, medio, cae] = $('.debuxo', paxina).dataset.saba.split(' ').map(Number);
    const raias = $$('.raia-s', paxina).map(el => ({ el, x: el.dataset.x.split(' ').map(Number) }));
    const dobra = $('.dobra-s', paxina);
    const [mirar, fobos, deimos] = ['marte', 'fobos', 'deimos'].map(quen => caras(paxina, quen));
    const [luaE, luaD, monton] = ['.espirra-e', '.espirra-d', '.monton-a'].map(selector => $(selector, paxina));
    let [ergue, onda, fase, vez, ultimo, viaxe] = [0, 0, 0, 0, null, 0];
    const beira = x => {
      const u = (x - cx) / medio;
      return cy + cae * u * u - ergue * Math.cos(u * 1.35) + onda * Math.sin(u * 7 - fase);
    };
    const pintar = () => {
      raias.forEach(({ el, x: [a, b] }) => {
        el.setAttribute('d', `M${[0, 1, 2, 3, 4].map(j => { const x = mestura(a, b, j / 4); return `${x.toFixed(1)} ${beira(x).toFixed(1)}`; }).join('L')}V760H${a}Z`);
      });
      dobra.setAttribute('d', `M${Array.from({ length: 25 }, (_, j) => { const x = cx - medio + 2 * medio * j / 24; return `${x.toFixed(1)} ${(beira(x) + 4).toFixed(1)}`; }).join('L')}`);
    };
    const abanar = (ms, forza) => {
      const [esta, de] = [++vez, ergue];
      animar(ms, k => {
        if (esta !== vez) return;
        ergue = de * (1 - k) ** 2 + forza * 1.5 * Math.sin(Math.PI * Math.min(1, k * 2.2)) * (k < .455 ? 1 : 0);
        onda = forza * Math.sin(Math.PI * k) * (1 - k);
        fase = k * 17;
        pintar();
      }, () => { if (esta === vez) { [ergue, onda] = [0, 0]; pintar(); } });
    };
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        vez++;
        if (ultimo !== null) viaxe += Math.abs(dy - ultimo);
        ultimo = dy;
        ergue = limitar(-dy, -40, 90);
        onda = Math.min(12, viaxe / 12);
        fase = viaxe / 26;
        pintar();
        if (viaxe < 160) return;
        [viaxe, ultimo] = [0, null];
        dar(paxina, true);
      },
      // Unha sacudida curta tamén conta
      solta: ben => {
        const abonda = ben && viaxe > 54;
        [viaxe, ultimo] = [0, null];
        if (abonda) dar(paxina, true); else abanar(620, 10);
      }
    });
    const espirrar = (n, remata) => {
      [[fobos, luaE, 0], [deimos, luaD, 170]].forEach(([cara, lua, atraso]) => {
        g.en(560 + atraso, () => {
          cara(1);
          g.mover(lua, [{ transform: 'none' }, { transform: 'translateY(-8px) rotate(-9deg)', offset: .3 }, { transform: 'translateY(5px) rotate(12deg) scale(1.08)', offset: .5 }, { transform: 'none' }], 520);
        });
        g.en(1180 + atraso, () => cara(remata ? 2 : 0));
      });
      soar(paxina, n, 720);
    };
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; [ergue, onda, viaxe, ultimo] = [0, 0, 0, null]; pintar(); mirar(0); fobos(0); deimos(0); $$('.ata1, .ata2, .ata3', paxina).forEach(el => { el.style.display = ''; }); },
      paso: (n, coaMan) => {
        g.rematar();
        abanar(coaMan ? 700 : 1000, 34);
        reactivar(paxina, 'bota');
        $$(`.ata${n}`, paxina).forEach((el, i) => {
          if (quieto()) return;
          el.style.display = 'inline';
          g.mover(el, [{ transform: 'none', opacity: 1 }, { transform: `translate(${i % 2 ? 22 : -18}px, -96px) rotate(${i % 2 ? 9 : -7}deg)`, opacity: 1, offset: .5 }, { transform: `translate(${i % 2 ? 60 : -50}px, -150px) rotate(${i % 2 ? 20 : -16}deg)`, opacity: 0 }], { duration: 620, easing: 'ease-out', fill: 'both' });
          g.en(620, () => { el.style.display = ''; });
        });
        mirar(1);
        g.en(820, () => mirar(n === 3 ? 2 : 0));
        espirrar(n, n === 3);
        if (n === 3) g.mover(monton, [{ transform: 'translateY(76px)', opacity: 0 }, { transform: 'translateY(60px)', opacity: 1, offset: .2 }, { transform: 'translateY(-5px)', offset: .8 }, { transform: 'none', opacity: 1 }], { duration: 900, delay: 420, easing: 'ease-out', fill: 'backwards' });
        return n === 3 ? 1900 : 0;
      },
      extra: () => { abanar(900, 12); },
      frecha: () => dar(paxina),
      propio: true
    };
  })($('.c-marte'));

  // A tormenta: xira enfadada ata que se lle frega a barriga a Xúpiter
  escenas.xupiter = (paxina => {
    const g = guion();
    const [tx, ty] = $('.debuxo', paxina).dataset.tormenta.split(' ').map(Number);
    const [remuiño, tormenta] = [$('.xira-t', paxina), $('.tormenta', paxina)];
    const [mirar, humor] = [caras(paxina, 'xupiter'), caras(paxina, 'tormenta')];
    const XENIO = [82, 46, 20, 0]; // graos por segundo, segundo se vai calmando
    let [viva, antes, xiro, pulo, fregado, anterior, vez] = [false, 0, 0, 0, 0, null, 0];
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes);
      antes = agora;
      if (quieto()) return;
      pulo += (XENIO[paxina.feitos] - pulo) * (1 - Math.exp(-dt / 900));
      if (Math.abs(pulo) < .2) return;
      xiro = (xiro + pulo * dt / 1000) % 360;
      remuiño.style.transform = `rotate(${xiro.toFixed(1)}deg)`;
    };
    const soltar = arrastrar(paxina, {
      move: (dx, dy, q) => {
        const [x, y] = [q.x - tx, (q.y - ty) / .6];
        const a = Math.atan2(y, x) * 180 / Math.PI;
        if (anterior && Math.hypot(x, y) < 330) {
          fregado += Math.hypot(q.x - anterior.x, q.y - anterior.y);
          // O remuíño vai co dedo
          pulo = limitar(pulo + ((a - anterior.a + 540) % 360 - 180) * 1.6, -340, 340);
        }
        anterior = { x: q.x, y: q.y, a };
        if (fregado < 560) return;
        fregado = 0;
        dar(paxina, true);
      },
      solta: () => { anterior = null; }
    });
    $('.lamina', paxina).addEventListener('pointerdown', () => { anterior = null; }, true);
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; [xiro, pulo, fregado, anterior] = [0, XENIO[0], 0, null]; remuiño.style.transform = ''; mirar(0); humor(0); },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      paso: (n, coaMan) => {
        g.rematar();
        if (!coaMan) pulo = 300;
        g.mover(tormenta, [{ transform: 'none' }, { transform: 'scale(1.05, .95)', offset: .3 }, { transform: 'scale(.98, 1.03)', offset: .65 }, { transform: 'none' }], 620);
        if (n === 1) { humor(1); mirar(1); return 0; }
        // Un bocexo longo, dos que se pegan
        humor(2);
        g.en(n === 2 ? 1500 : 1000, () => humor(n === 2 ? 1 : 3));
        if (n === 3) g.en(1500, () => mirar(2));
        return n === 3 ? 2000 : 0;
      },
      extra: () => reactivar(paxina, 'respira'),
      propio: true
    };
  })($('.c-xupiter'));

  /* Os aros de Saturno. Cada un son dúas metades, a de atrás e a de diante, para que rodeen de verdade o planeta e a punta do
     foguete. Un, dous, tres… e despois todos os demais, cada vez máis amodo. */
  escenas.saturno = (paxina => {
    const g = guion();
    const mirar = caras(paxina, 'saturno');
    const pino = $('.pino', paxina);
    const tras = $$('.aros-t .aro', paxina);
    const aros = $$('.aros-d .aro', paxina).map((el, i) => ({ partes: [tras[i], el], a: el.dataset.a.split(' ').map(Number), b: el.dataset.b.split(' ').map(Number), posto: true, vez: 0 }));
    const QUEDAN = 4;
    const por = (aro, pose) => {
      const [x, y, r, rx, ry] = aro.pose = pose;
      aro.partes.forEach((el, i) => {
        el.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) rotate(${r.toFixed(1)}deg)`;
        el.setAttribute('d', `M${(-rx).toFixed(1)} 0A${rx.toFixed(1)} ${ry.toFixed(1)} 0 0 ${i ? 0 : 1} ${rx.toFixed(1)} 0`);
      });
    };
    const entre = (p, q, k) => p.map((v, i) => mestura(v, q[i], k));
    // Sobe pola cabeza de Saturno, voa ata a punta e cae ata onde lle toca
    const levar = (aro, ms, tin) => {
      const [de, { a, b }, esta] = [aro.pose, aro, ++aro.vez];
      aro.posto = false;
      const solto = Math.hypot(de[0] - a[0], de[1] - a[1]) > 60;
      const alto = solto ? de : [a[0] - 58, a[1] - 214, a[2], ...a.slice(3)];
      const punta = [b[0], Math.min(b[1], 330) - 60, b[2], b[3] * 1.15, b[4] * 1.3];
      animar(ms, k => {
        if (esta !== aro.vez) return;
        if (k === 1) return por(aro, b);
        if (k < .34) return por(aro, entre(de, alto, suave(k / .34)));
        if (k < .72) {
          const s = suave((k - .34) / .38);
          const p = entre(alto, punta, s);
          p[1] -= 40 * Math.sin(Math.PI * s);
          return por(aro, p);
        }
        por(aro, entre(punta, b, ((k - .72) / .28) ** 2));
      }, () => {
        if (esta !== aro.vez) return;
        if (tin) soar(paxina, tin);
        g.mover(pino, [0, 5, -4, 2, 0].map(r => ({ transform: `rotate(${r}deg)` })), 700);
      });
    };
    const fora = () => aros.filter(aro => aro.posto).at(-1);
    let man = null;
    const soltar = arrastrar(paxina, {
      move: (dx, dy, q) => {
        man ||= fora();
        if (!man) return;
        man.vez++;
        const k = limitar((q.x - man.a[0]) / (man.b[0] - man.a[0]), 0, 1);
        const p = entre(man.a, man.b, suave(k));
        por(man, [q.x, q.y, ...p.slice(2)]);
        if (k > .86) { soltar(); dar(paxina, true); }
      },
      solta: ben => {
        if (!man) return;
        const [aro, de] = [man, man.pose];
        if (ben && Math.hypot(de[0] - aro.a[0], de[1] - aro.a[1]) > 90) return dar(paxina, true);
        man = null;
        const esta = ++aro.vez;
        animar(460, k => { if (esta === aro.vez) por(aro, entre(de, aro.a, suave(k))); });
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); man = null; aros.forEach(aro => { aro.vez++; aro.posto = true; por(aro, aro.a); }); mirar(0); },
      paso: n => {
        g.rematar();
        const aro = man || fora();
        man = null;
        levar(aro, n < 3 ? 1150 : 1250, n);
        mirar(1);
        if (n < 3) { g.en(1300, () => mirar(0)); return 0; }
        // E cando parecía que xa estaba…
        const resto = aros.filter(q => q.posto).reverse().slice(0, -QUEDAN);
        let cando = 420;
        resto.forEach((q, i) => { g.en(cando, () => levar(q, 1250 + i * 60, null)); cando += 250 + i * 46; });
        g.en(1900, () => mirar(2));
        return 2900;
      },
      // Se se seguen quitando, aínda hai máis
      extra: () => { const aro = fora(); if (aro) levar(aro, 1700, null); else g.mover(pino, [0, 6, -5, 3, 0].map(r => ({ transform: `rotate(${r}deg)` })), 900); },
      propio: true
    };
  })($('.c-saturno'));

  // Arroupalo: a manta sobe co dedo, amodo
  escenas.urano = (paxina => {
    const g = guion();
    const [manta, mirar] = [$('.manta-u', paxina), caras(paxina, 'urano')];
    const PERCORRE = 210;
    let [sobe, vez] = [0, 0];
    const poñer = k => { sobe = k; manta.style.transform = `translateX(${(12 * (1 - k)).toFixed(1)}px) scale(${mestura(.88, 1, k).toFixed(3)}, ${mestura(.26, 1, k).toFixed(3)})`; };
    const soltar = arrastrar(paxina, {
      move: (dx, dy) => {
        vez++;
        poñer(limitar(-dy / PERCORRE, 0, 1));
        if (sobe > .62) dar(paxina, true);
      },
      solta: () => { const [de, esta] = [sobe, ++vez]; animar(700, k => { if (esta === vez) poñer(de * (1 - suave(k))); }); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); vez++; poñer(0); mirar(0); },
      paso: (n, coaMan) => {
        const [de, esta] = [sobe, ++vez];
        const ms = coaMan ? 1100 : 2300;
        animar(ms, k => { if (esta === vez) poñer(mestura(de, 1, suave(k))); });
        g.en(ms * .8, () => mirar(1));
        return ms + 500;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => reactivar(paxina, 'respira'),
      propio: true
    };
  })($('.c-urano'));

  // Neptuno chega desde moi lonxe. Ao darlle as boas noites, para o vento e queda todo quieto
  escenas.neptuno = (paxina => {
    const g = guion();
    const [foguete, mirar] = [actor(paxina, 'foguete'), caras(paxina, 'neptuno')];
    return {
      reiniciar: () => { g.esquecer(); foguete.pose(0); mirar(0); },
      entrar: () => { if (!quieto()) reactivar(paxina, 'achega'); },
      paso: () => {
        // Se aínda viña de camiño, que apure o paso
        $('.lonxe-n', paxina).getAnimations().forEach(a => a.updatePlaybackRate(Math.max(1, (7600 - (a.currentTime || 0)) / 1900)));
        g.mover(foguete.el, [{ transform: t(...foguete.poses[0]) }, { transform: t(...foguete.poses[1]) }], { duration: 2700, easing: 'cubic-bezier(.45, 0, .25, 1)' });
        foguete.pose(1);
        g.en(2600, () => mirar(1));
        g.en(6500, () => paxina.classList.add('quieta'));
        return 3900;
      }
    };
  })($('.c-neptuno'));

  /* O achegamento: do espazo á fiestra, sen cortes. Todo está debuxado arredor da mesma luz, cada treito no seu tamaño (data-k), e
     aquí só se lle di a cada un canto medra. data-entra e data-sae son os valores entre os que aparece e marcha. */
  escenas.terra = (paxina => {
    const debuxo = $('.debuxo', paxina);
    const [x0, y0, x1, y1] = debuxo.dataset.focos.split(' ').map(Number);
    const FIN = Math.log(Number(debuxo.dataset.fin));
    const niveis = $$('.nivel', paxina).map(el => ({ el, k: Number(el.dataset.k || 0), entra: el.dataset.entra?.split(' ').map(Number), sae: el.dataset.sae?.split(' ').map(Number), fixo: el.classList.contains('fixo') }));
    const foguete = actor(paxina, 'foguete');
    const DURA = 11500;
    // Arrinca amodo, colle vento e chega aínda máis amodo
    const curva = v => {
      const [a, b] = [.22, .5];
      const n = 1 - a / 2 - b / 2;
      return v < a ? v * v / (2 * a) / n : v < 1 - b ? (v - a / 2) / n : 1 - (1 - v) ** 2 / (2 * b) / n;
    };
    const rampla = ([a, b], s) => limitar((Math.log(s) - Math.log(a)) / (Math.log(b) - Math.log(a)), 0, 1);
    const achegar = v => {
      const e = curva(v);
      const [s, f] = [Math.exp(FIN * e), suave(e)];
      const [x, y] = [mestura(x0, x1, f), mestura(y0, y1, f)];
      niveis.forEach(({ el, k, entra, sae, fixo }) => {
        const o = (entra ? rampla(entra, s) : 1) * (sae ? 1 - rampla(sae, s) : 1);
        el.style.display = o > 0 ? 'inline' : 'none';
        if (!o) return;
        el.style.opacity = o === 1 ? '' : o.toFixed(3);
        if (!fixo) el.style.transform = `translate(${x.toFixed(2)}px, ${y.toFixed(2)}px)${k ? ` scale(${(s / k).toPrecision(5)})` : ''}`;
      });
      // O foguete vai por diante, cara á luz, ata que non se ve
      const q = limitar(v / .2, 0, 1);
      const [a, b, r, m] = foguete.poses[0];
      foguete.el.style.display = q < 1 ? 'inline' : 'none';
      foguete.el.style.transform = t(mestura(a, x, suave(q)).toFixed(1), (mestura(b, y, suave(q)) - 46 * Math.sin(Math.PI * q)).toFixed(1), mestura(r, 8, q).toFixed(1), (m * (1 - q) ** 1.6 + .01).toFixed(3));
    };
    return {
      reiniciar: () => achegar(0),
      paso: () => { animar(DURA, achegar); return DURA + 300; }
    };
  })($('.c-terra'));

  // O mesmo cuarto e o mesmo xesto, pero agora apágase
  escenas.apaga = (paxina => {
    const debuxo = $('.debuxo', paxina);
    const [acesa, apagada] = [debuxo.getAttribute('aria-label'), debuxo.dataset.despois];
    const xogo = cadea(paxina, () => {
      raiz.dataset.noite = 'apagada';
      agardar(pausa(2000), () => debuxo.setAttribute('aria-label', apagada));
      return 3400;
    });
    return {
      reiniciar: () => { xogo.reiniciar(); debuxo.setAttribute('aria-label', acesa); },
      paso: xogo.paso,
      frecha: d => { if (d > 0) dar(paxina); },
      extra: () => reactivar(paxina, 'abanea'),
      propio: true
    };
  })($('.c-apaga'));

  // A última: todos dormen menos unha, que non perde de vista a quen a toca
  escenas.fin = (paxina => {
    const meniñas = $('.b-gaivota .meniñas', paxina);
    ['pointermove', 'pointerdown'].forEach(tipo => $('.lamina', paxina).addEventListener(tipo, evento => {
      const matriz = meniñas.parentNode.getScreenCTM();
      if (quieto() || !matriz) return;
      const q = new DOMPoint(evento.clientX, evento.clientY).matrixTransform(matriz.inverse());
      const d = Math.hypot(q.x - 10, q.y + 8) || 1;
      const canto = Math.min(1, d / 60) * 7;
      meniñas.style.transform = `translate(${((q.x - 10) / d * canto).toFixed(1)}px, ${((q.y + 8) / d * canto).toFixed(1)}px)`;
    }));
    return { get beiras() { const { clientWidth: w, clientHeight: h } = $('.lamina', paxina); return w < h * 1.3 ? [.3, .3, .13, .18] : [.27, .27, .13, .09]; }, reiniciar: () => { meniñas.style.transform = ''; } };
  })($('.c-fin'));

  /* A páxina vai quedando ás escuras: o papel, a cabeceira e a barra de abaixo cambian de cor con conto4.css */
  const cor = document.querySelector('meta[name="theme-color"]');
  const [corDia, NOITES] = [cor?.content, ['cuberta', 'cadea', 'mercurio', 'venus', 'marte', 'xupiter', 'saturno', 'urano', 'neptuno', 'terra', 'apaga', 'fin']];
  NOITES.forEach((nome, i) => {
    const { entrar } = escenas[nome];
    escenas[nome].entrar = () => {
      raiz.dataset.noite = i;
      if (cor) cor.content = i > 5 ? '#101f33' : corDia;
      entrar?.();
    };
  });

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
