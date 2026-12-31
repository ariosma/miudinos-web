/* As escenas de «O tesouro que quería que o atopasen». O motor está en libro.js. */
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
    ], { duration: 900, easing: 'ease-out' });
  };
  // Quen se move por unha lámina: as poses e as caras veñen xa no debuxo
  const t = (x, y, r = 0, e = 1) => `translate(${x}px, ${y}px) rotate(${r}deg) scale(${e})`;
  const actor = (paxina, nome) => {
    const el = $(`[data-actor="${nome}"]`, paxina);
    const poses = el.dataset.poses.split(';').map(pose => pose.split(' ').map(Number));
    return { el, poses, pose: i => { el.style.transform = t(...poses[i]); } };
  };
  // A cara do cofre está partida en dúas, a tapa e a pechadura: cambian xuntas
  const caras = (base, quen) => {
    const listas = $$(`[data-caras="${quen}"]`, base).map(lista => [...lista.children]);
    return i => listas.forEach(lista => lista.forEach((cara, k) => { cara.style.display = k === i ? '' : 'none'; }));
  };
  // Unha medida que se leva co dedo ou soa. Só manda a última orde
  const medida = poñer => {
    let [valor, vez] = [0, 0];
    const fixar = v => { valor = v; poñer(v); };
    return {
      get valor() { return valor; },
      fixar: v => { vez++; fixar(v); },
      ir: (a, ms, curva = suave, fin = () => {}) => {
        const [de, esta] = [valor, ++vez];
        animar(ms, k => { if (esta === vez) fixar(mestura(de, a, curva(k))); }, () => { if (esta === vez) fin(); });
      }
    };
  };
  // O dedo colle e solta; a escena só di que fai con canto se moveu, en unidades da lámina
  const arrastrar = (paxina, { colle = () => {}, move, solta = () => {} }) => {
    const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
    let agarre = null;
    const soltar = () => { agarre = null; paxina.classList.remove('collendo'); };
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button || agarre) return;
      const q = punto(paxina, evento);
      colle(q);
      agarre = { id: evento.pointerId, x: evento.clientX, y: evento.clientY, q, ultimo: q, andado: 0 };
      lamina.setPointerCapture(evento.pointerId);
      paxina.classList.add('collendo');
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const e = debuxo.getScreenCTM().a;
      const [dx, dy] = [(evento.clientX - agarre.x) / e, (evento.clientY - agarre.y) / e];
      agarre.andado = Math.max(agarre.andado, Math.hypot(dx, dy));
      const q = punto(paxina, evento);
      if (agarre.andado >= 9) move({ dx, dy, q, desde: agarre.q, tramo: Math.hypot(q.x - agarre.ultimo.x, q.y - agarre.ultimo.y) });
      if (agarre) agarre.ultimo = q;
      if (feita(paxina)) soltar();
    });
    ['pointerup', 'pointercancel'].forEach(tipo => lamina.addEventListener(tipo, evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const { andado, q } = agarre;
      soltar();
      if (andado < 9 && tipo === 'pointerup') dar(paxina, false, q);
      else solta();
    }));
    return soltar;
  };
  const chouto = (g, el, alto = 26, ms = 620) => g.mover(el, [
    { transform: 'none' }, { transform: 'scale(1.07, .88)', offset: .18 }, { transform: `translateY(${-alto}px) scale(.96, 1.06)`, offset: .48 }, { transform: 'scale(1.06, .92)', offset: .78 }, { transform: 'none' }
  ], ms);
  const xa = paxina => paxina.classList.add('xa');

  // Portada: o cofre brinca para que o vexan
  escenas.cuberta = (paxina => ({ extra: () => reactivar(paxina, 'insiste') }))($('.c-cuberta'));

  // Cada pasada do dedo leva un pouco de area aos lados
  escenas.area = (paxina => {
    const cara = caras(paxina, 'cofre');
    const [morea, lados] = [$('.morea-1', paxina), $$('.lado-1', paxina)];
    const area = medida(v => {
      morea.style.transform = `scale(${(1 + .07 * v).toFixed(3)}, ${(1 - .3 * v).toFixed(3)})`;
      lados.forEach(lado => { lado.style.transform = `scale(${(.4 + .2 * v).toFixed(3)}, ${(.1 + .3 * v).toFixed(3)})`; });
    });
    const soltar = arrastrar(paxina, {
      colle: () => area.fixar(area.valor),
      move: ({ tramo }) => {
        area.fixar(Math.min(paxina.feitos + 1, area.valor + tramo / 260));
        if (area.valor >= paxina.feitos + 1) dar(paxina, true);
      }
    });
    return {
      reiniciar: () => { soltar(); area.fixar(0); cara(0); },
      paso: (n, coaMan) => {
        cara(n);
        if (!coaMan) area.ir(n, 640);
        if (n === 3) reactivar(paxina, 'fóra');
        return n === 3 ? 1000 : 0;
      },
      extra: () => reactivar(paxina, 'fóra'),
      propio: true
    };
  })($('.c-area'));

  // O mapa xira arredor do seu centro. Cando por fin está do dereito, dá igual
  escenas.mapa = (paxina => {
    const g = guion();
    const [capita, mapa] = [actor(paxina, 'capita'), actor(paxina, 'mapa')];
    const [cara, caraCofre] = [caras(paxina, 'capita'), caras(paxina, 'cofre')];
    const [[x, y], [, alto]] = mapa.poses;
    const xiro = medida(v => { mapa.el.style.transform = t(x, y, v); });
    const angulo = q => Math.atan2(q.y - y, q.x - x) * 180 / Math.PI;
    const normal = a => ((a + 540) % 360) - 180;
    let antes = 0;
    const soltar = arrastrar(paxina, {
      colle: q => { xiro.fixar(xiro.valor); antes = angulo(q); },
      move: ({ q }) => {
        const agora = angulo(q);
        xiro.fixar(xiro.valor + normal(agora - antes));
        antes = agora;
        if (Math.abs(normal(xiro.valor)) < 16) { xiro.fixar(normal(xiro.valor)); dar(paxina, true); }
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); xiro.fixar(180); capita.pose(0); cara(0); caraCofre(0); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 160 : 760;
        // Polo lado máis curto
        xiro.ir(xiro.valor - normal(xiro.valor), ms);
        g.en(ms + 620, () => {
          const [de, a] = capita.poses;
          g.mover(capita.el, [{ transform: t(...de) }, { transform: t(de[0], de[1] + 6, 0, de[3] * .96), offset: .16 }, { transform: t(de[0], (de[1] + a[1]) / 2 - 90, 90, de[3]), offset: .55 }, { transform: t(a[0], a[1] + 8, 180, a[3]), offset: .86 }, { transform: t(...a) }], 900);
          g.mover(mapa.el, [{ transform: t(x, y) }, { transform: t(x, alto - 120, -16), offset: .55 }, { transform: t(x, alto) }], 900);
          capita.pose(1);
          mapa.pose(1);
          cara(1);
        });
        g.en(ms + 1500, () => { caraCofre(1); xa(paxina); });
        return ms + 1700;
      },
      extra: () => reactivar(paxina, 'insiste'),
      propio: true
    };
  })($('.c-mapa'));

  // A bandeira sobe tirando dela. Se se solta antes de tempo, escorrega
  escenas.bandeira = (paxina => {
    const ABAIXO = 176;
    const g = guion();
    const tea = $('.bandeira-3', paxina);
    const cara = caras(paxina, 'cofre');
    const altura = medida(v => { tea.style.transform = `translateY(${v.toFixed(1)}px)`; });
    let de = 0;
    const soltar = arrastrar(paxina, {
      colle: () => { altura.fixar(altura.valor); de = altura.valor; },
      move: ({ dy }) => {
        altura.fixar(limitar(de + dy, 0, ABAIXO + 12));
        if (altura.valor < 14) dar(paxina, true);
      },
      solta: () => altura.ir(ABAIXO, 480)
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); altura.fixar(ABAIXO); cara(0); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 120 : 760;
        altura.ir(0, ms);
        g.en(ms + 560, () => xa(paxina));
        g.en(ms + 940, () => {
          cara(1);
          g.mover($('.esmaga', paxina), [{ transform: 'none' }, { transform: 'scale(1.08, .82)', offset: .3 }, { transform: 'scale(.97, 1.04)', offset: .65 }, { transform: 'none' }], 520);
        });
        return ms + 1500;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => reactivar(paxina, 'insiste'),
      propio: true
    };
  })($('.c-bandeira'));

  // Tres cruces, cada unha máis grande. O risco sae conforme anda o dedo
  escenas.cruz = (paxina => {
    const g = guion();
    const cofre = actor(paxina, 'cofre');
    const cara = caras(paxina, 'cofre');
    const riscos = [1, 2, 3].map(k => {
      const el = $(`.x${k}`, paxina);
      const trazos = $$('.trazo', el);
      return medida(v => {
        el.style.display = v > .02 ? '' : 'none';
        // Primeiro un pau da cruz, despois o outro; cada un ten a súa beira e o seu suco
        trazos.forEach((trazo, i) => {
          const canto = limitar(v * 2 - i % 2, 0, 1);
          trazo.setAttribute('stroke-dasharray', `${canto.toFixed(3)} 2`);
          trazo.style.display = canto > .01 ? '' : 'none';
        });
      });
    });
    const LONGO = [170, 300, 520];
    const soltar = arrastrar(paxina, {
      colle: () => riscos[paxina.feitos].fixar(riscos[paxina.feitos].valor),
      move: ({ tramo }) => {
        const risco = riscos[paxina.feitos];
        reactivarRisca(true);
        risco.fixar(Math.min(1, risco.valor + tramo / LONGO[paxina.feitos]));
        if (risco.valor >= 1) dar(paxina, true);
      },
      solta: () => reactivarRisca(false)
    });
    const reactivarRisca = si => paxina.classList.toggle('riscando', si);
    return {
      reiniciar: () => { g.esquecer(); soltar(); riscos.forEach(risco => risco.fixar(0)); cofre.pose(0); cara(0); },
      paso: (n, coaMan) => {
        g.rematar();
        const ms = coaMan ? 60 : 620;
        if (!coaMan) { reactivarRisca(true); riscos[n - 1].ir(1, ms); }
        g.en(ms, () => {
          reactivarRisca(false);
          if (n === 3) return;
          const [a, b] = [cofre.poses[n - 1], cofre.poses[n]];
          g.mover(cofre.el, [{ transform: t(...a) }, { transform: t((a[0] + b[0]) / 2, Math.min(a[1], b[1]) - 44, 7, (a[3] + b[3]) / 2), offset: .5 }, { transform: t(...b) }], 460);
          cofre.pose(n);
        });
        if (n < 3) return 0;
        g.en(ms + 700, () => { xa(paxina); cara(1); });
        return ms + 1700;
      },
      extra: () => reactivar(paxina, 'insiste'),
      propio: true
    };
  })($('.c-cruz'));

  // No círculo vese o que ve ela. O cofre está aí mesmo, pero polo revés parece moi lonxe
  escenas.tubo = (paxina => {
    const g = guion();
    const [vista, tubo] = [$('.vista', paxina), $('.tubo-5', paxina)];
    const [cara, caraCofre] = [caras(paxina, 'capita'), caras(paxina, 'cofre')];
    const mira = medida(v => {
      vista.style.transform = `translateX(${(-v).toFixed(1)}px)`;
      tubo.style.transform = `rotate(${(-v / 24).toFixed(2)}deg)`;
    });
    const COMEZO = 290;
    let de = 0;
    const soltar = arrastrar(paxina, {
      colle: () => { mira.fixar(mira.valor); de = mira.valor; },
      // Vai co dedo: cara á dereita ou cara abaixo, que é onde está o cofre
      move: ({ dx, dy }) => {
        mira.fixar(limitar(de - (Math.abs(dx) > Math.abs(dy) ? dx : dy) * 1.15, 0, 350));
        if (mira.valor < 12) dar(paxina, true);
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); mira.fixar(COMEZO); cara(0); caraCofre(0); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 140 : 1100;
        mira.ir(0, ms);
        g.en(ms + 200, () => { xa(paxina); cara(1); });
        g.en(ms + 1000, () => caraCofre(1));
        return ms + 1200;
      },
      extra: () => reactivar(paxina, 'insiste'),
      propio: true
    };
  })($('.c-tubo'));

  // O cofre pesa: segue o dedo e, se non chega, volve ao seu sitio
  escenas.aparta = (paxina => {
    const g = guion();
    const cofre = actor(paxina, 'cofre');
    const cara = caras(paxina, 'cofre');
    const [[x0, y, , e], [x1]] = cofre.poses;
    const sitio = medida(v => { cofre.el.style.transform = t(v, y, 0, e); });
    let de = 0;
    const soltar = arrastrar(paxina, {
      colle: () => { sitio.fixar(sitio.valor); de = sitio.valor; },
      move: ({ dx }) => {
        cara(1);
        sitio.fixar(limitar(de + dx * .9, x0, x1));
        if (sitio.valor > x1 - 18) dar(paxina, true);
      },
      solta: () => { cara(0); sitio.ir(x0, 420); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); sitio.fixar(x0); cara(0); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 100 : 760;
        cara(1);
        sitio.ir(x1, ms);
        g.en(ms + 260, () => cara(0));
        g.en(ms + 620, () => xa(paxina));
        g.en(ms + 1300, () => cara(2));
        return ms + 1500;
      },
      extra: () => reactivar(paxina, 'insiste'),
      propio: true
    };
  })($('.c-aparta'));

  // Un, dous, tres choutos. E xa está
  escenas.busca = (paxina => {
    const g = guion();
    const [cofre, capita] = [actor(paxina, 'cofre'), actor(paxina, 'capita')];
    const [caraCofre, cara] = [caras(paxina, 'cofre'), caras(paxina, 'capita')];
    const tapa = $('.tapa-e', paxina);
    const abrir = medida(v => { tapa.style.transform = `translateY(${(-v).toFixed(1)}px)`; });
    const chouta = $('.chouta-c', paxina);
    return {
      reiniciar: () => { g.esquecer(); cofre.pose(0); capita.pose(0); abrir.fixar(0); caraCofre(0); cara(0); },
      paso: () => {
        const [a, b] = cofre.poses;
        const en = k => [mestura(a[0], b[0], k), a[1], 0, a[3]];
        [1, 2, 3].forEach(n => g.en(120 + (n - 1) * 480, () => {
          soar(paxina, n);
          chouto(g, chouta, 40, 440);
          g.mover(cofre.el, [{ transform: t(...en((n - 1) / 3)) }, { transform: t(...en(n / 3)) }], 440);
          cofre.el.style.transform = t(...en(n / 3));
        }));
        g.en(1640, () => {
          xa(paxina);
          caraCofre(1);
          cara(1);
          abrir.ir(34, 620, mola);
          const [de, ata] = capita.poses;
          g.mover(capita.el, [{ transform: t(...de) }, { transform: t(ata[0], ata[1] - 34, 0, ata[3]), offset: .5 }, { transform: t(ata[0], ata[1] + 8, 0, ata[3]), offset: .8 }, { transform: t(...ata) }], 620);
          capita.pose(1);
        });
        return 2500;
      },
      extra: () => { reactivar(paxina, 'outra'); chouto(g, chouta); }
    };
  })($('.c-busca'));

  // A tapa vai co dedo cara arriba, e a cara do cofre con ela
  escenas.tapa = (paxina => {
    const ABERTA = 104;
    const g = guion();
    const [tapa, dentro] = [$('.tapa-e', paxina), $('.dentro-e', paxina)];
    const [caraCofre, cara] = [caras(paxina, 'cofre'), caras(paxina, 'capita')];
    const e = tapa.getScreenCTM && $('.corpo-c', paxina).parentNode.transform.baseVal.consolidate().matrix.a;
    const abrir = medida(v => {
      tapa.style.transform = `translateY(${(-v).toFixed(1)}px)`;
      const k = limitar(v / ABERTA, 0, 1.1);
      dentro.style.display = k < .06 ? 'none' : '';
      dentro.style.transform = `translateY(-106px) scale(${(.6 + .4 * Math.min(1, k)).toFixed(3)}, ${k.toFixed(3)}) translateY(106px)`;
    });
    let de = 0;
    const soltar = arrastrar(paxina, {
      colle: () => { abrir.fixar(abrir.valor); de = abrir.valor; },
      move: ({ dy }) => {
        caraCofre(1);
        abrir.fixar(limitar(de - dy / e, 0, ABERTA));
        if (abrir.valor > ABERTA - 12) dar(paxina, true);
      },
      solta: () => { caraCofre(0); abrir.ir(0, 320); }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); abrir.fixar(0); caraCofre(0); cara(0); },
      paso: (n, coaMan) => {
        caraCofre(1);
        abrir.ir(ABERTA, coaMan ? 260 : 1000, mola);
        g.en(coaMan ? 320 : 760, () => { xa(paxina); caraCofre(2); cara(1); });
        return coaMan ? 1100 : 1500;
      },
      frecha: d => { if (d < 0) dar(paxina); },
      extra: () => reactivar(paxina, 'insiste'),
      propio: true
    };
  })($('.c-tapa'));

  // As lentes van da asa do cofre ao nariz da capitá
  escenas.lentes = (paxina => {
    const g = guion();
    const lentes = actor(paxina, 'lentes');
    const [cara, caraCofre] = [caras(paxina, 'capita'), caras(paxina, 'cofre')];
    const [inicio, fin] = lentes.poses;
    let onde = null;
    const soltar = arrastrar(paxina, {
      move: ({ dx, dy }) => {
        onde = [inicio[0] + dx, inicio[1] + dy, inicio[2], fin[3]];
        lentes.el.style.transform = t(...onde);
        if (Math.hypot(onde[0] - fin[0], onde[1] - fin[1]) < 44) dar(paxina, true);
      },
      solta: () => {
        if (!onde) return;
        g.mover(lentes.el, [{ transform: t(...onde) }, { transform: t(...inicio) }], 380);
        lentes.pose(0);
        onde = null;
      }
    });
    return {
      reiniciar: () => { g.esquecer(); soltar(); onde = null; lentes.pose(0); cara(0); caraCofre(0); },
      paso: (n, coaMan) => {
        const ms = coaMan ? 160 : 760;
        const de = coaMan && onde ? onde : inicio;
        g.mover(lentes.el, [{ transform: t(...de) }, ...(coaMan ? [] : [{ transform: t((de[0] + fin[0]) / 2, Math.min(de[1], fin[1]) - 70, 8, fin[3]), offset: .55 }]), { transform: t(...fin) }], ms);
        lentes.pose(1);
        // Un intre para enfocar
        g.en(ms + 480, () => {
          xa(paxina);
          cara(1);
          caraCofre(1);
          chouto(g, $('.brinca', paxina), 34, 700);
        });
        return ms + 1300;
      },
      extra: () => { reactivar(paxina, 'outra'); chouto(g, $('.brinca', paxina), 34, 700); },
      propio: true
    };
  })($('.c-lentes'));

  // A última: o cofre conta, pero hai un ollo que non cumpre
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
        // Está a medio pechar: só pode mirar cara abaixo e cara aos lados
        el.style.transform = `translate(${(a * canto - dx).toFixed(1)}px, ${(Math.max(r * .12, b * canto) - dy).toFixed(1)}px)`;
      });
    }));
    return {
      get beiras() { const { clientWidth: w, clientHeight: h } = lamina; return w < h * 1.3 ? [.14, .14, .24, .52] : [.42, .4, .2, .3]; },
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
