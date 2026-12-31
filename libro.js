/* O motor dos contos: páxinas, franxa, encadre, xestos e teclado. Cada conto trae as súas escenas nun ficheiro propio. */
(() => {
  'use strict';
  // Vai na cabeceira da páxina: se este ficheiro non chega, o conto queda enteiro en vertical
  const raiz = document.documentElement;
  raiz.classList.add('con-conto');

  /* escenasDoConto(ferramentas => ({ nome: escena })). O que pode ter unha escena, todo opcional:
     reiniciar()               volve ao comezo
     entrar(), sair()          o que se move só mentres a páxina está aberta
     paso(n, coaMan, evento)   un paso do xesto; devolve canto hai que agardar para contar o que segue
     boton()                   se premer o botón non é dar un paso sen máis
     extra(evento)             tocar a lámina cando o xesto xa está feito
     propio                    a escena escoita o dedo pola súa conta
     frecha(d)                 frechas arriba (-1) e abaixo (1)
     percorrer(d, repetida)    frechas esquerda (-1) e dereita (1); devolve true se non hai que pasar páxina
     encadrar(caixa)           coloca ela mesma a cámara: { ancho, alto, escala, x, y, w, h }
     beiras                    marxes arredor da acción, en partes do lado menor: [esq, der, arriba, abaixo] */
  let facerEscenas = null;
  window.escenasDoConto = facer => { facerEscenas = facer; };

  const iniciar = () => {
    if (!facerEscenas) return raiz.classList.remove('con-conto');
    const libro = document.querySelector('.libro');
    const $ = (selector, base = libro) => base.querySelector(selector);
    const $$ = (selector, base = libro) => [...base.querySelectorAll(selector)];
    const lista = $('.paxinas');
    const paxinas = $$('.paxina');
    const atras = $('.atras');
    const adiante = $('.adiante');
    const puntos = $('.puntos');
    const contador = $('.puntos .oculto');
    const ultima = paxinas.length - 1;
    const menosMovemento = matchMedia('(prefers-reduced-motion: reduce)');
    const quieto = () => menosMovemento.matches || raiz.classList.contains('escampou');
    const limitar = (valor, min, max) => Math.min(max, Math.max(min, valor));
    let actual = 0;

    // Todo o que está en marcha na páxina: ao saír dela, para
    const esperas = new Set();
    const marchas = new Set();
    const agardar = (ms, fn) => {
      const id = setTimeout(() => { esperas.delete(id); fn(); }, ms);
      esperas.add(id);
    };
    const pausa = ms => quieto() ? 0 : ms;
    const animar = (ms, paso, fin = () => {}) => {
      if (quieto()) { paso(1); fin(); return; }
      const marcha = { viva: true };
      marchas.add(marcha);
      let inicio;
      const cadro = agora => {
        if (!marcha.viva) return;
        inicio ??= agora;
        const t = quieto() ? 1 : Math.min(1, (agora - inicio) / ms);
        paso(t);
        if (t < 1) return requestAnimationFrame(cadro);
        marchas.delete(marcha);
        fin();
      };
      requestAnimationFrame(cadro);
    };
    const parar = () => {
      esperas.forEach(clearTimeout);
      esperas.clear();
      marchas.forEach(marcha => { marcha.viva = false; });
      marchas.clear();
    };
    const suave = t => t < .5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2;
    const mola = t => 1 - Math.exp(-6.5 * t) * Math.cos(t * 13);
    const reactivar = (elemento, clase) => {
      elemento.classList.remove(clase);
      void elemento.getBoundingClientRect();
      elemento.classList.add(clase);
    };
    const choutar = (grupo, alto = 24, xiro = -3) => {
      if (quieto()) return;
      grupo.animate([
        { transform: 'none', offset: 0 },
        { transform: 'scale(1.1, .82)', offset: .17 },
        { transform: `translateY(${-alto}px) rotate(${xiro}deg) scale(.95, 1.08)`, offset: .45 },
        { transform: 'scale(1.11, .84)', offset: .72 },
        { transform: 'scale(.98, 1.04)', offset: .87 },
        { transform: 'none', offset: 1 }
      ], { duration: 640, easing: 'ease-out' });
    };

    // Encadre: a acción de cada lámina vese enteira e o máis grande posible; o fondo enche o resto
    const encadrar = paxina => {
      const [lamina, debuxo] = [$('.lamina', paxina), $('.debuxo', paxina)];
      const [ancho, alto] = [lamina.clientWidth, lamina.clientHeight];
      if (!ancho || !alto) return;
      const cuberta = $('.rotulo', paxina);
      const escena = escenaDe(paxina);
      const enColumna = getComputedStyle(libro).getPropertyValue('--en-columna').trim();
      let [ax, ay, aw, ah] = debuxo.dataset.accion.split(' ').map(Number);
      let [esq, arriba, der, abaixo] = [0, 0, 0, 0];
      if (cuberta) {
        // Na portada, o debuxo vai onde non hai letras: debaixo do rótulo ou á súa dereita
        const marco = lamina.getBoundingClientRect();
        const caixa = selector => $(selector, cuberta).getBoundingClientRect();
        if (enColumna) {
          arriba = caixa('p').bottom - marco.top + 8;
          abaixo = marco.bottom - caixa('.comezar').top + 8;
        } else {
          esq = cuberta.offsetWidth + Math.min(40, ancho * .02);
          // Se hai sitio, entra tamén o que hai arredor
          const ancha = debuxo.dataset.ancha.split(' ').map(Number);
          if ((ancho - esq) / ancha[2] > .72 * alto / ancha[3]) [ax, ay, aw, ah] = ancha;
        }
      } else if (escena.beiras) {
        const lado = Math.min(ancho, alto);
        [esq, der, arriba, abaixo] = escena.beiras.map(parte => parte * lado);
      }
      const escala = Math.min((ancho - esq - der) / aw, (alto - arriba - abaixo) / ah);
      const [w, h] = [ancho / escala, alto / escala];
      // En pantallas anchas a composición vólvese centrar na lámina completa
      const centro = ax + aw / 2 + (cuberta ? 0 : (600 - ax - aw / 2) * limitar((w / aw - 1.3) / .6, 0, 1));
      const x = centro - (esq + (ancho - esq - der) / 2) / escala;
      const y = ay + ah - (alto - abaixo) / escala;
      if (escena.encadrar) escena.encadrar({ ancho, alto, escala, x, y, w, h });
      else debuxo.setAttribute('viewBox', [x, y, w, h].map(valor => valor.toFixed(1)).join(' '));
    };

    // Punto da pantalla → coordenadas da lámina
    const punto = (paxina, evento) => {
      const debuxo = $('.debuxo', paxina);
      return new DOMPoint(evento.clientX, evento.clientY).matrixTransform(debuxo.getScreenCTM().inverse());
    };

    const escenas = facerEscenas({ $, $$, libro, quieto, limitar, agardar, pausa, animar, suave, mola, reactivar, choutar, encadrar, punto, dar });
    const escenaDe = paxina => escenas[paxina.dataset.paxina];

    /* ---------- Xestos ---------- */
    let gardaDoFoco = -Infinity;

    // Na franxa hai un só oco: marcha o botón e, cando xa non está, entra a frase
    const despedir = paxina => {
      const [boton, frase] = [$('.facer', paxina), $('.logo', paxina)];
      const trocar = () => {
        const tiñaFoco = document.activeElement === boton;
        boton.classList.remove('sae');
        boton.hidden = true;
        frase.classList.add('agarda');
        // Se o foco vai á frase, xa se le por iso: non fai falta anunciala dúas veces
        lista.setAttribute('aria-live', tiñaFoco ? 'off' : 'polite');
        frase.hidden = false;
        if (tiñaFoco) frase.focus({ preventScroll: true });
      };
      if (quieto()) return trocar();
      boton.classList.add('sae');
      agardar(210, trocar);
    };
    const contar = paxina => {
      $('.logo', paxina).classList.remove('agarda');
      adiante.classList.add('lista');
      lista.setAttribute('aria-live', 'polite');
    };
    // Un paso do xesto da páxina, veña do botón, do dedo ou do teclado
    function dar(paxina, coaMan = false, evento = null) {
      const total = Number(paxina.dataset.pasos || 0);
      if (paxina.feitos >= total) return;
      paxina.feitos += 1;
      paxina.classList.add(`p${paxina.feitos}`);
      const remata = paxina.feitos === total;
      if (remata) paxina.classList.add('feito', 'vai');
      const agarda = escenaDe(paxina).paso(paxina.feitos, coaMan, evento);
      if (!remata) return;
      despedir(paxina);
      agardar(pausa(Math.max(agarda, 320)), () => contar(paxina));
    }
    const reiniciar = paxina => {
      paxina.feitos = 0;
      // Só quedan as clases coas que naceu: as do xesto e as da escena marchan
      const fixa = paxina.dataset.pasos ? /^(?:paxina$|c-|con-)/ : /^(?:paxina$|c-|con-|feito$)/;
      paxina.className = paxina.className.split(' ').filter(clase => fixa.test(clase)).join(' ');
      if (paxina.dataset.pasos) {
        $('.facer', paxina).hidden = false;
        $('.facer', paxina).classList.remove('sae');
        $('.logo', paxina).hidden = true;
        $('.logo', paxina).classList.remove('agarda');
      }
      escenaDe(paxina).reiniciar?.();
    };

    /* ---------- Pasar páxina ---------- */
    let rematarFolla = () => {};
    const marcar = () => {
      libro.classList.toggle('na-cuberta', actual === 0);
      libro.classList.toggle('ultima', actual === ultima);
      adiante.hidden = actual === ultima;
      adiante.classList.toggle('lista', !paxinas[actual].dataset.pasos);
      puntos.style.setProperty('--n', actual);
      $$('i', puntos).forEach((bola, i) => bola.classList.toggle('lida', i < actual));
      contador.textContent = contador.dataset.texto.replace('#', actual + 1);
      reactivar(puntos, 'chouta-punto');
    };
    // Se a cabeceira e o libro non caben xuntos, o libro sobe ata arriba de todo
    const situar = () => {
      const barra = document.querySelector('.falar').getBoundingClientRect();
      const fondo = barra.width > innerWidth / 2 && barra.bottom <= innerHeight + 1 && barra.top > 0 && getComputedStyle(document.querySelector('.falar')).position === 'fixed' ? barra.top : innerHeight;
      const comezo = libro.getBoundingClientRect().top + scrollY;
      const altura = libro.offsetHeight;
      const xuntos = comezo + altura <= fondo + 1;
      const destino = xuntos ? 0 : comezo;
      const vese = scrollY <= comezo + 1 && comezo + altura - scrollY <= fondo + 1;
      if (xuntos ? !vese : Math.abs(scrollY - destino) > 1) scrollTo({ top: destino, behavior: quieto() ? 'instant' : 'smooth' });
    };
    const ir = destino => {
      if (destino < 0 || destino > ultima || destino === actual) return;
      rematarFolla();
      parar();
      const [vella, nova] = [paxinas[actual], paxinas[destino]];
      const cara = destino > actual;
      const foco = document.activeElement;
      const altura = vella.clientHeight;
      escenaDe(vella).sair?.();
      actual = destino;
      reiniciar(nova);
      nova.hidden = false;
      marcar();
      encadrar(nova);
      escenaDe(nova).entrar?.();

      // Se o botón que se premeu xa non está, o foco pasa ao seguinte que toca
      if (libro.contains(foco) && (foco.closest('.paxina') === vella || foco.hidden || actual === 0)) {
        gardaDoFoco = performance.now();
        ($('.facer:not([hidden]), .comezar', nova) || $('.le', nova)).focus({ preventScroll: true });
      }
      situar();

      if (quieto()) { vella.hidden = true; return; }
      const [folla, debaixo] = cara ? [vella, nova] : [nova, vella];
      folla.classList.add(cara ? 'vira-folla' : 'volve-folla');
      debaixo.classList.add('debaixo');
      vella.inert = true;
      vella.style.cssText = `bottom: auto; height: ${altura}px`;
      const tope = setTimeout(() => rematarFolla(), 950);
      const acabar = evento => { if (evento.target === folla) rematarFolla(); };
      folla.addEventListener('animationend', acabar);
      rematarFolla = () => {
        clearTimeout(tope);
        folla.removeEventListener('animationend', acabar);
        folla.classList.remove('vira-folla', 'volve-folla');
        debaixo.classList.remove('debaixo');
        vella.inert = false;
        vella.style.cssText = '';
        vella.hidden = true;
        rematarFolla = () => {};
      };
    };

    /* ---------- Botóns, lámina e teclado ---------- */
    // Co teclado, non deixar que a tecla que rematou un xesto pase tamén a páxina
    const deSocato = evento => evento.detail === 0 && performance.now() - gardaDoFoco < 600;
    $('.comezar').addEventListener('click', evento => { if (!deSocato(evento)) ir(1); });
    $('.outra-vez').addEventListener('click', evento => { if (!deSocato(evento)) ir(0); });
    adiante.addEventListener('click', evento => { if (!deSocato(evento)) ir(actual + 1); });
    atras.addEventListener('click', () => ir(actual - 1));

    paxinas.forEach(paxina => {
      const escena = escenaDe(paxina);
      const boton = $('.facer', paxina);
      if (boton) boton.addEventListener('click', () => escena.boton ? escena.boton() : dar(paxina));
      $('.lamina', paxina).addEventListener('click', evento => {
        if (paxina.dataset.pasos && paxina.feitos < Number(paxina.dataset.pasos)) {
          if (!escena.propio) dar(paxina, false, evento);
        } else escena.extra?.(evento);
      });
    });

    libro.addEventListener('keydown', evento => {
      if (evento.repeat && (evento.key === 'Enter' || evento.key === ' ') && evento.target.closest('button')) evento.preventDefault();
    });
    let aVista = true;
    document.addEventListener('keydown', evento => {
      if (evento.defaultPrevented || evento.altKey || evento.ctrlKey || evento.metaKey || evento.shiftKey || !aVista) return;
      if (evento.target.closest?.('input, textarea, select, [contenteditable], [role="slider"], .menu')) return;
      const lado = { ArrowRight: 1, ArrowLeft: -1 }[evento.key];
      const alto = { ArrowDown: 1, ArrowUp: -1 }[evento.key];
      const escena = escenaDe(paxinas[actual]);
      if (lado && escena.percorrer?.(lado, evento.repeat)) evento.preventDefault();
      else if (lado && actual + lado >= 0 && actual + lado <= ultima) {
        evento.preventDefault();
        ir(actual + lado);
      } else if (alto && escena.frecha && (evento.target === document.body || libro.contains(evento.target))) {
        evento.preventDefault();
        escena.frecha(alto);
      }
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([entrada]) => {
        aVista = entrada.isIntersecting;
        libro.classList.toggle('lonxe-da-vista', !aVista);
      }).observe(libro);
    }

    // Que unha liña non remate nunha raia de diálogo nin nunha palabra dunha letra
    $$('.le, .logo, .atopados li').forEach(texto => {
      const nodo = texto.firstChild;
      const unir = frase => frase.replace(/(^|\s)([¿¡]?[aeoyáó]) (?=\S)/gi, '$1$2\u00a0');
      nodo.data = unir(unir(nodo.data)).replace(/(\S)—/g, '$1\u2060—').replace(/—(?=\S)/g, '—\u2060').replace(/([.!?:] \S{1,2}|[¿¡]\S{1,2}) (?=\S)/g, '$1\u00a0');
    });
    // As onomatopeas do texto, coa letra dos ruídos
    $$('[data-ruido]').forEach(texto => {
      const nodo = texto.firstChild;
      // O texto xa leva espazos duros: búscase igual cos duns ca cos doutros
      const letras = [...texto.dataset.ruido].map(letra => /\s/.test(letra) ? '[ \\u00a0]' : letra.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
      const atopado = nodo.data.match(new RegExp(letras.join('\\u2060*')));
      if (!atopado) return;
      const resto = nodo.splitText(atopado.index);
      resto.splitText(atopado[0].length);
      const ruido = document.createElement('em');
      ruido.className = 'ruido';
      resto.replaceWith(ruido);
      ruido.append(resto);
    });

    $$('.comezar, .outra-vez').forEach(boton => { boton.hidden = false; });
    paxinas.forEach((paxina, i) => { reiniciar(paxina); paxina.hidden = i > 0; });
    lista.classList.add('listas');
    marcar();

    // A altura da franxa sae do texto máis longo de cada páxina, para que nada bote ao pasar do botón á frase
    const medir = () => {
      const alto = elemento => elemento ? elemento.getBoundingClientRect().height : 0;
      const franxas = $$('.franxa');
      libro.style.removeProperty('--franxa');
      franxas.forEach(franxa => ['--franxa', '--oco', '--achado'].forEach(nome => franxa.style.removeProperty(nome)));
      lista.classList.add('medindo');
      const medidas = franxas.map(franxa => {
        const [le, boton, frase, xesto, dereita] = ['.le', '.facer', '.logo', '.xesto', '.dereita-f'].map(selector => $(selector, franxa));
        const estilo = getComputedStyle(franxa);
        const enColumnas = estilo.display === 'grid';
        const oco = boton ? Math.max(alto(boton), alto(frase)) : alto(xesto);
        const achado = dereita ? Math.max(alto($('.conta', franxa)), ...$$('.atopados li', franxa).map(alto)) : 0;
        const outra = achado ? achado + parseFloat(getComputedStyle(dereita).rowGap) + oco : oco;
        const contido = enColumnas ? Math.max(alto(le), outra) : alto(le) + parseFloat(estilo.rowGap) + outra;
        return { franxa, oco, achado, enColumnas, total: Math.ceil(contido + parseFloat(estilo.paddingTop) + parseFloat(estilo.paddingBottom)) };
      });
      lista.classList.remove('medindo');
      const comun = Math.max(...medidas.map(medida => medida.total));
      if (medidas[0].enColumnas) libro.style.setProperty('--franxa', `${comun}px`);
      medidas.forEach(({ franxa, oco, achado, total, enColumnas }) => {
        // O botón afúndese 4 px: conta como parte do oco
        franxa.style.setProperty('--oco', `${Math.ceil(oco)}px`);
        if (achado) franxa.style.setProperty('--achado', `${Math.ceil(achado)}px`);
        if (!enColumnas) franxa.style.setProperty('--franxa', `${total}px`);
      });
      encadrar(paxinas[actual]);
    };
    medir();
    document.fonts?.ready.then(medir);
    addEventListener('resize', medir);
    escenaDe(paxinas[0]).entrar?.();
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
