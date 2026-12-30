/* A voz de Inés. Está calada ata que alguén a pide; entón le cada páxina ao abrila e, despois do xesto, a frase que segue.
   As gravacións están en voz/<conto>-<lingua>/: 3a é o texto da páxina 3, 3b a frase de despois e 7c2 o segundo achado da 7. */
(() => {
  'use strict';
  const iniciar = () => {
    const libro = document.querySelector('.libro[data-voz]');
    if (!libro || !document.documentElement.classList.contains('con-conto')) return;
    const lista = libro.querySelector('.paxinas');
    const paxinas = [...lista.querySelectorAll('.paxina')];
    const [comezar, escoitar, nota, altofalante] = ['.comezar', '.escoitar', '.con-ia', '.voz'].map(selector => libro.querySelector(selector));
    // Un só reprodutor: en iOS, despois do primeiro toque xa pode soar el só
    const son = new Audio();
    let acesa = false;
    let actual = 0;
    let pendente = null;
    let espera = 0;

    const ficheiro = parte => libro.dataset.voz.replace('#', parte);
    const falando = si => libro.classList.toggle('falando', si);
    const calar = () => {
      clearTimeout(espera);
      pendente = null;
      son.pause();
      falando(false);
    };
    const poñer = si => {
      acesa = si;
      altofalante.setAttribute('aria-pressed', si);
      if (!si) calar();
    };
    const dicir = parte => {
      calar();
      son.src = ficheiro(parte);
      falando(true);
      son.play().catch(erro => {
        if (erro.name === 'AbortError') return;
        falando(false);
        if (erro.name === 'NotAllowedError') poñer(false);
      });
    };
    // O que chega mentres le agarda a que remate a frase; se chegan varias, queda a última
    const seguir = parte => {
      if (!acesa) return;
      if (libro.classList.contains('falando') || espera) pendente = parte;
      else dicir(parte);
    };
    const rematar = () => {
      const parte = pendente;
      falando(false);
      if (parte) return dicir(parte);
      // Na portada, despois do título, ábrese o conto
      if (acesa && actual === 0 && escoitar.dataset.abre) { delete escoitar.dataset.abre; comezar.click(); }
    };
    son.addEventListener('ended', rematar);
    son.addEventListener('error', () => { if (son.src) rematar(); });

    const quecer = partes => partes.forEach(parte => fetch(ficheiro(parte)).catch(() => {}));
    const entrar = i => {
      actual = i;
      if (!acesa) return;
      calar();
      espera = setTimeout(() => { const parte = pendente; espera = 0; dicir(`${i}a`); pendente = parte; }, 480);
      if (i < paxinas.length - 1) quecer(i ? [`${i}b`, `${i + 1}a`] : ['1a']);
    };
    const aVista = selector => [...paxinas[actual].querySelectorAll(selector)].find(texto => !texto.hidden && !texto.classList.contains('agarda'));
    const onde = achado => `${actual}c${[...achado.parentNode.children].indexOf(achado) + 1}`;
    const oQueSeLe = () => aVista('.logo') ? `${actual}b` : aVista('.atopados li') ? onde(aVista('.atopados li')) : `${actual}a`;

    new MutationObserver(cambios => cambios.forEach(({ target, attributeName, oldValue }) => {
      const i = paxinas.indexOf(target);
      if (i >= 0) { if (attributeName === 'hidden' && !target.hidden) entrar(i); return; }
      if (target.hidden || !paxinas[actual].contains(target)) return;
      if (attributeName === 'hidden' && target.matches('.atopados li')) seguir(onde(target));
      if (attributeName === 'class' && target.matches('.logo') && /agarda/.test(oldValue) && !target.classList.contains('agarda')) seguir(`${actual}b`);
    })).observe(lista, { subtree: true, attributes: true, attributeFilter: ['hidden', 'class'], attributeOldValue: true });

    escoitar.addEventListener('click', () => {
      poñer(true);
      escoitar.dataset.abre = '1';
      dicir('0a');
      quecer(['1a', '1b']);
    });
    comezar.addEventListener('click', () => { delete escoitar.dataset.abre; });
    altofalante.addEventListener('click', () => {
      poñer(!acesa);
      if (acesa) dicir(oQueSeLe());
    });
    document.addEventListener('visibilitychange', () => { if (document.hidden) calar(); });
    [escoitar, nota, altofalante].forEach(elemento => { elemento.hidden = false; });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
