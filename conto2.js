/* As escenas de «A mesa que non paraba de medrar». O motor está en libro.js. */
'use strict';
escenasDoConto(({ $, $$, libro, quieto, limitar, agardar, pausa, animar, suave, reactivar, choutar, encadrar, dar }) => {
  const escenas = {};
  const feita = paxina => paxina.classList.contains('feito');

  // Portada: polos pratos pasa unha onda, desde a casa ata quen le
  escenas.cuberta = (paxina => {
    const pratos = $$('.onda-m', paxina);
    // Cada letra, un pouco máis grande ca anterior. Quen escoita a páxina oe a palabra enteira
    const palabra = $('h1 b', paxina);
    const [oida, vista] = [document.createElement('span'), document.createElement('span')];
    [oida.className, vista.className] = ['oculto', 'medra'];
    oida.textContent = palabra.textContent;
    vista.setAttribute('aria-hidden', 'true');
    [...palabra.textContent].forEach((letra, k) => {
      const i = document.createElement('i');
      i.textContent = letra;
      i.style.setProperty('--k', k);
      vista.append(i);
    });
    palabra.replaceChildren(oida, vista);
    const onda = alto => {
      if (quieto()) return;
      pratos.forEach((prato, i) => prato.animate([
        { transform: 'none' }, { transform: `translateY(${-alto}px) rotate(${i % 2 ? 7 : -7}deg)`, offset: .4 }, { transform: 'translateY(2px) scale(1.06, .9)', offset: .75 }, { transform: 'none' }
      ], { duration: 460, delay: i * 42, easing: 'ease-in-out' }));
      agardar(pratos.length * 42 - 120, () => choutar($('.trae', paxina), 14, 3));
    };
    const rolda = ms => agardar(ms, () => {
      if (!document.hidden && !libro.classList.contains('lonxe-da-vista')) onda(15);
      rolda(5200);
    });
    return { entrar: () => rolda(1500), extra: () => onda(30) };
  })($('.c-cuberta'));

  escenas.altura = (paxina => {
    const [casa, cangrexo] = [$('.casa-g', paxina), $('.arriba', paxina)];
    return {
      paso: n => { choutar(casa, 10 + n * 5, 2); return n === 3 ? 1750 : 0; },
      extra: () => { if (!quieto()) cangrexo.animate([{ transform: 'none' }, { transform: 'translateY(56px)', offset: .3 }, { transform: 'translateY(56px)', offset: .55 }, { transform: 'translateY(-12px)', offset: .8 }, { transform: 'none' }], { duration: 1000, easing: 'ease-in-out' }); }
    };
  })($('.c-altura'));

  escenas.brais = (paxina => {
    const brais = $('.xira', paxina);
    return {
      paso: n => n === 2 ? 2000 : 0,
      extra: () => { if (!quieto()) brais.animate([{ transform: 'none' }, { transform: 'rotate(-7deg) translateY(-8px)', offset: .3 }, { transform: 'rotate(6deg) translateY(-8px)', offset: .65 }, { transform: 'none' }], { duration: 760, easing: 'ease-in-out' }); }
    };
  })($('.c-brais'));

  escenas.porta = (paxina => {
    const golpe = () => reactivar(paxina, 'golpe');
    return { paso: n => n === 3 ? 1700 : 0, extra: golpe };
  })($('.c-porta'));

  /* Silencio: o xesto é non tocar nada. A vieira vaise abrindo mentres ninguén toque a lámina;
     se alguén a toca, pecha de golpe e volve empezar soa. */
  escenas.silencio = (paxina => {
    const [lamina, boton] = [$('.lamina', paxina), $('.facer', paxina)];
    const [abano, cuncha, corpo, bote] = ['.v-abano', '.v-cuncha', '.v-corpo', '.v-bote'].map(selector => $(selector, paxina));
    const DURA = 4000;
    let [aberta, vez] = [0, 0];
    const abrir = p => {
      aberta = p;
      abano.style.transform = `scaleY(${Math.max(.02, p * 1.14)})`;
      corpo.style.transform = `translateY(${46 * (1 - Math.min(1, p / .4))}px)`;
      bote.style.transform = `translateY(${64 * (1 - limitar((p - .35) / .5, 0, 1))}px)`;
      cuncha.style.transform = `translateY(${-14 - 92 * p}px) scaleY(${1 - .9 * Math.min(1, p / .5)})`;
      cuncha.style.opacity = p >= .5 ? 0 : 1;
    };
    const agardando = () => paxina.classList.contains('calados') && !feita(paxina);
    // Cada intento leva o seu número: se se interrompe, o anterior queda en nada
    const empezar = () => {
      const esta = ++vez;
      paxina.classList.add('calados');
      boton.classList.add('premido');
      boton.setAttribute('aria-disabled', 'true');
      // Primeiro asoma con medo; despois, abre
      animar(DURA, t => { if (esta === vez) abrir(t < .3 ? .12 * Math.sin(t / .3 * Math.PI) ** 2 : suave((t - .3) / .7)); }, () => { if (esta === vez) dar(paxina); });
    };
    const pechar = () => {
      const [esta, desde] = [++vez, aberta];
      animar(110, t => { if (esta === vez) abrir(desde * (1 - t)); });
      reactivar(paxina, 'clac-agora');
      choutar($('.vieira', paxina), 10, 0);
      if (!paxina.classList.contains('calados')) return;
      paxina.classList.remove('calados');
      agardar(1200, () => { if (esta === vez) empezar(); });
    };
    lamina.addEventListener('pointerdown', () => { if (!feita(paxina) && !quieto()) pechar(); });
    return {
      reiniciar: () => { vez++; abrir(0); boton.classList.remove('premido'); boton.removeAttribute('aria-disabled'); },
      sair: () => { vez++; },
      boton: () => { if (!boton.classList.contains('premido')) empezar(); },
      paso: () => { abrir(1); return 500; },
      extra: () => {
        if (quieto()) return;
        const esta = ++vez;
        reactivar(paxina, 'clac-agora');
        animar(1500, t => { if (esta === vez) abrir(t < .08 ? 1 - t / .08 : t < .45 ? 0 : suave((t - .45) / .55)); });
      },
      propio: true
    };
  })($('.c-silencio'));

  // A mesa estírase tirando da punta; cada tirón trae un anaco e a cámara vai detrás
  escenas.estira = (paxina => {
    const [lamina, tiron] = [$('.lamina', paxina), $('.tiron', paxina)];
    const [TIRON, RESPIRO] = [96, 700];
    let agarre = null;
    const tirar = x => { tiron.style.transform = x ? `translateX(${x}px)` : ''; };
    const escala = () => $('.debuxo', paxina).getScreenCTM().a;
    lamina.addEventListener('pointerdown', evento => {
      if (feita(paxina) || evento.button) return;
      agarre = { id: evento.pointerId, x: evento.clientX, andado: 0, deu: false, desde: 0 };
      lamina.setPointerCapture(evento.pointerId);
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      // Un tirón, un anaco: se se segue arrastrando, o seguinte agarda un respiro
      if (performance.now() < agarre.desde) { agarre.x = evento.clientX; return; }
      const dx = (evento.clientX - agarre.x) / escala();
      agarre.andado = Math.max(agarre.andado, Math.abs(dx));
      if (dx < TIRON) return tirar(limitar(dx, -14, TIRON) * .5);
      agarre.x = evento.clientX;
      agarre.deu = true;
      agarre.desde = performance.now() + pausa(RESPIRO);
      tirar(0);
      dar(paxina, true);
      if (feita(paxina)) agarre = null;
    });
    const soltar = evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const toque = !agarre.deu && agarre.andado < 8 && evento.type === 'pointerup';
      agarre = null;
      tirar(0);
      if (toque) dar(paxina);
    };
    lamina.addEventListener('pointerup', soltar);
    lamina.addEventListener('pointercancel', soltar);
    return {
      reiniciar: () => { agarre = null; tirar(0); },
      paso: n => n === 3 ? 1500 : 0,
      extra: () => reactivar(paxina, 'bufa'),
      propio: true
    };
  })($('.c-estira'));

  /* A costa: un mundo de case catro pantallas. `s` vai de 0 (a sala) a 1 (o mar). O foco é o punto do mundo que se
     está a mirar: percorre a pantalla de esquerda a dereita, para que en pantallas anchas tamén haxa camiño. */
  escenas.costa = (paxina => {
    const [lamina, mundo, lonxe, corre] = ['.lamina', '.debuxo', '.lonxe', '.corre-6'].map(selector => $(selector, paxina));
    const rodas = $$('.corre-6 .roda', paxina);
    const [frases, estrelas] = [$$('.atopados li', paxina), $$('.conta i', paxina)];
    const [INICIO, , LONGO] = mundo.getAttribute('viewBox').split(' ').map(Number);
    const [F0, F1] = mundo.dataset.foco.split(' ').map(Number);
    const [CA, CB, CAE] = mundo.dataset.costa.split(' ').map(Number);
    const paradas = mundo.dataset.alvos.split(' ').map(x => limitar((x - F0) / (F1 - F0), 0, 1));
    const [ARRIBA, BRAIS_DE, BRAIS_A] = [-60, 1130, 2684];
    let caixa = null;
    let [s, meta, limite, velocidade, vistos] = [0, 0, paradas[0], 0, 0];
    let [viva, antes, modo, viaxe, agarre] = [false, 0, 'libre', null, null];
    let xAnterior = BRAIS_DE;

    const chan = x => CAE * limitar((x - CA) / (CB - CA), 0, 1);
    const pintar = () => {
      if (!caixa) return;
      const { escala, w, h } = caixa;
      const foco = F0 + (F1 - F0) * s;
      const cx = INICIO + (LONGO - w) * s;
      // A cámara baixa coa rúa, un pouco antes ca ela para que se vexa a onde vai
      const baixa = (chan(foco - 90) + chan(foco + 90)) / 2 / CAE;
      const cy = 750 + 330 * suave(baixa) - h;
      mundo.style.transform = `translate3d(${(INICIO - cx) * escala}px, ${(ARRIBA - cy) * escala}px, 0)`;
      const horizonte = 432 + 200 * suave(baixa);
      lonxe.style.transform = `translate3d(${-.3 * (cx - INICIO) * escala}px, ${(horizonte - cy - 380) * escala}px, 0)`;
      lamina.style.setProperty('--tarde', s.toFixed(3));
      const x = limitar(foco - 212, BRAIS_DE, BRAIS_A);
      const xiro = Math.atan2(chan(x + 60) - chan(x - 60), 120) * 180 / Math.PI;
      corre.style.transform = `translate(${x.toFixed(1)}px, ${(722 + chan(x)).toFixed(1)}px) rotate(${xiro.toFixed(1)}deg)`;
      rodas.forEach(roda => { roda.style.transform = `rotate(${(-(x - BRAIS_DE) / 61 * 57.3).toFixed(1)}deg)`; });
      return x;
    };
    const descubrir = () => {
      const k = vistos;
      vistos += 1;
      paxina.classList.add(`v${k}`);
      frases.forEach((frase, i) => { frase.hidden = i !== k; });
      estrelas.forEach((estrela, i) => estrela.classList.toggle('si', i < vistos));
      [modo, viaxe, meta] = ['libre', null, s];
      // Unha parada curta para ler; despois ábrese o camiño ata a seguinte
      agardar(pausa(550), () => { limite = vistos < paradas.length ? paradas[vistos] : 1; });
      dar(paxina, true);
    };
    const chegou = () => vistos < paradas.length && s >= paradas[vistos] - .0015 && limite >= paradas[vistos];
    const cadro = agora => {
      if (!viva) return;
      requestAnimationFrame(cadro);
      const dt = Math.min(50, agora - antes);
      antes = agora;
      if (quieto()) return;
      if (viaxe) {
        viaxe.t = Math.min(1, viaxe.t + dt / viaxe.ms);
        s = viaxe.de + (viaxe.a - viaxe.de) * suave(viaxe.t);
        if (viaxe.t === 1) viaxe = null;
      } else if (!agarre) {
        meta = limitar(meta, 0, limite);
        s += (meta - s) * (1 - Math.exp(-dt / 150));
      }
      const x = pintar();
      velocidade += ((x - xAnterior) / Math.max(1, dt) - velocidade) * .2;
      xAnterior = x;
      paxina.classList.toggle('lanzado', Math.abs(velocidade) > .22);
      if (chegou()) descubrir();
    };
    const ir = (a, ms) => {
      if (quieto()) { s = meta = a; pintar(); if (chegou()) descubrir(); return; }
      [viaxe, meta] = [{ de: s, a, t: 0, ms }, a];
    };
    // Desde o botón: ata a seguinte parada, dunha vez
    const seguir = () => {
      if (feita(paxina)) return;
      if (modo === 'boton') { s = meta = viaxe ? viaxe.a : s; viaxe = null; pintar(); if (chegou()) descubrir(); }
      if (vistos >= paradas.length) return;
      limite = paradas[vistos];
      modo = 'boton';
      ir(limite, limitar((limite - s) * (F1 - F0) / .62, 900, 2400));
    };
    const ancho = () => (LONGO - caixa.w) * caixa.escala;
    lamina.addEventListener('pointerdown', evento => {
      if (evento.button) return;
      [viaxe, modo] = [null, 'libre'];
      agarre = { id: evento.pointerId, x: evento.clientX, s, ultimo: evento.clientX, hora: evento.timeStamp, v: 0 };
      lamina.setPointerCapture(evento.pointerId);
      lamina.classList.add('collida');
    });
    lamina.addEventListener('pointermove', evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      const dt = Math.max(1, evento.timeStamp - agarre.hora);
      agarre.v = agarre.v * .6 + (agarre.ultimo - evento.clientX) / dt * .4;
      [agarre.ultimo, agarre.hora] = [evento.clientX, evento.timeStamp];
      const quere = agarre.s + (agarre.x - evento.clientX) / ancho();
      const tope = limitar(quere, 0, limite);
      s = meta = tope + (quere - tope) * .12;
      if (quieto()) { s = meta = tope; pintar(); if (chegou()) descubrir(); }
    });
    const soltar = evento => {
      if (!agarre || evento.pointerId !== agarre.id) return;
      meta = limitar(s + agarre.v * 320 / ancho(), 0, limite);
      agarre = null;
      lamina.classList.remove('collida');
    };
    lamina.addEventListener('pointerup', soltar);
    lamina.addEventListener('pointercancel', soltar);
    lamina.addEventListener('wheel', evento => {
      if (Math.abs(evento.deltaX) <= Math.abs(evento.deltaY)) return;
      evento.preventDefault();
      [viaxe, modo] = [null, 'libre'];
      meta = limitar(meta + evento.deltaX / ancho(), 0, limite);
      if (quieto()) { s = meta; pintar(); if (chegou()) descubrir(); }
    }, { passive: false });
    const andar = d => {
      const paso = d * .34 * caixa.w / (LONGO - caixa.w);
      [viaxe, modo] = [null, 'libre'];
      meta = limitar(meta + paso, 0, limite);
      if (quieto()) { s = meta; pintar(); if (chegou()) descubrir(); }
    };
    return {
      encadrar: medidas => {
        caixa = medidas;
        mundo.style.width = `${LONGO * medidas.escala}px`;
        mundo.style.height = `${1180 * medidas.escala}px`;
        lonxe.style.width = `${2400 * medidas.escala}px`;
        lonxe.style.height = `${1080 * medidas.escala}px`;
        pintar();
      },
      reiniciar: () => {
        frases.forEach(frase => { frase.hidden = true; });
        estrelas.forEach(estrela => estrela.classList.remove('si'));
        [s, meta, limite, velocidade, vistos, modo, viaxe, agarre, xAnterior] = [0, 0, paradas[0], 0, 0, 'libre', null, null, BRAIS_DE];
        lamina.classList.remove('collida');
        pintar();
      },
      entrar: () => { viva = true; antes = performance.now(); requestAnimationFrame(cadro); },
      sair: () => { viva = false; },
      boton: seguir,
      paso: n => n === 4 ? 1300 : 0,
      frecha: andar,
      // As frechas dos lados percorren a mesa; ao chegar ao cabo, volven pasar páxina
      percorrer: (d, repetida) => {
        const cabo = d > 0 ? feita(paxina) && meta >= .999 : meta <= .001;
        if (cabo) return repetida;
        andar(d);
        return true;
      },
      propio: true
    };
  })($('.c-costa'));

  escenas.noite = (paxina => ({
    paso: () => 2100,
    extra: () => reactivar(paxina, 'abanea-7')
  }))($('.c-noite'));

  escenas.fin = { beiras: [.02, .22, .24, .06] };
  return escenas;
});
