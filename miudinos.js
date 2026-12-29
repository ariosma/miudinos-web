(() => {
  'use strict';
  const TELEFONO = '34665369101';
  const CORREO = 'contacto@xn--miudios-8za.gal';
  const castelan = document.documentElement.lang === 'es';
  const t = (gl, es) => castelan ? es : gl;
  const $ = (selector, raiz = document) => raiz.querySelector(selector);
  const $$ = (selector, raiz = document) => [...raiz.querySelectorAll(selector)];
  const whatsapp = mensaxe => `https://wa.me/${TELEFONO}?text=${encodeURIComponent(mensaxe)}`;

  // Menú
  const menu = $('.menu');
  const abrir = $('.abrir');
  const alternarMenu = aberto => {
    menu.classList.toggle('aberto', aberto);
    abrir.setAttribute('aria-expanded', String(aberto));
    abrir.setAttribute('aria-label', aberto ? t('Pechar o menú', 'Cerrar el menú') : t('Abrir o menú', 'Abrir el menú'));
  };
  abrir.addEventListener('click', () => alternarMenu(!menu.classList.contains('aberto')));
  document.addEventListener('keydown', evento => {
    if (evento.key === 'Escape' && menu.classList.contains('aberto')) {
      alternarMenu(false);
      abrir.focus();
    }
  });

  // Chuvia: se se para nunha páxina, segue parada nas demais
  const lembrar = valor => { try { sessionStorage.setItem('escampou', valor ? '1' : ''); } catch { /* sen almacenamento */ } };
  const lembrado = () => { try { return sessionStorage.getItem('escampou') === '1'; } catch { return false; } };
  const escampar = valor => {
    document.documentElement.classList.toggle('escampou', valor);
    $$('.parar').forEach(boton => { boton.textContent = valor ? boton.dataset.seguir : boton.dataset.parar; });
  };
  escampar(lembrado());
  $$('.parar').forEach(boton => boton.addEventListener('click', () => {
    const valor = !document.documentElement.classList.contains('escampou');
    escampar(valor);
    lembrar(valor);
  }));

  // Portada: idades
  const resposta = $('.resposta');
  if (resposta) {
    const bloques = $$('.bloque');
    const contar = idade => {
      const quen = idade === 0 ? t('Con menos dun ano', 'Con menos de un año') : idade === 1 ? t('Cun ano', 'Con un año') : t(`Con ${idade} anos`, `Con ${idade} años`);
      if (idade < 3) return t(`${quen}, a bebeteca: mañás de xogo en familia, contigo ao lado.`, `${quen}, la bebeteca: mañanas de juego en familia, contigo al lado.`);
      if (idade === 3) return t(`${quen} podedes escoller: a bebeteca, contigo ao lado, ou as tardes de xogo e obradoiro.`, `${quen} podéis elegir: la bebeteca, contigo al lado, o las tardes de juego y taller.`);
      return t(`${quen}, as tardes: xogo libre e obradoiro, unha hora ou a tarde enteira.`, `${quen}, las tardes: juego libre y taller, una hora o la tarde entera.`);
    };
    $$('.idades .bolas input').forEach(bola => bola.addEventListener('change', () => {
      const idade = Number(bola.value);
      resposta.textContent = contar(idade);
      bloques.forEach(bloque => bloque.classList.toggle('non', idade < Number(bloque.dataset.de) || idade > Number(bloque.dataset.a)));
    }));
  }

  // Portada: a caixa
  const xogo = $('.xogo');
  if (xogo) {
    const que = $('.que');
    const formas = [
      ['caixa', t('Unha caixa.', 'Una caja.')],
      ['barco', t('Un barco.', 'Un barco.')],
      ['forno', t('Un forno para facer pizzas.', 'Un horno para hacer pizzas.')],
      ['cama', t('Unha cama para un boneco.', 'Una cama para un muñeco.')],
      ['casa', t('Unha casa, se lle abrimos unha ventá.', 'Una casa, si le abrimos una ventana.')]
    ];
    let actual = 0;
    const cambiar = () => {
      actual = (actual + 1) % formas.length;
      xogo.dataset.agora = formas[actual][0];
      que.textContent = formas[actual][1];
      xogo.classList.remove('salta');
      void xogo.offsetWidth;
      xogo.classList.add('salta');
    };
    xogo.addEventListener('click', cambiar);
    $('.outra').addEventListener('click', cambiar);
  }

  // O espazo: a gaivota que se agocha
  const recunchos = $$('.recorrido .cadro');
  if (recunchos.length) {
    const busca = $('.busca');
    let aqui = -1;
    const agochar = () => {
      const libres = recunchos.map((_, i) => i).filter(i => i !== aqui);
      aqui = libres[Math.floor(Math.random() * libres.length)];
      recunchos.forEach((recuncho, i) => {
        recuncho.classList.toggle('aqui', i === aqui);
        $('.cazar', recuncho).hidden = i !== aqui;
      });
    };
    recunchos.forEach(recuncho => $('.cazar', recuncho).addEventListener('click', evento => {
      busca.textContent = evento.currentTarget.dataset.di;
      agochar();
    }));
    busca.classList.add('lista');
    agochar();
  }

  // Actividades: a cesta baixa segundo se le
  const montacargas = $('.montacargas');
  if (montacargas) {
    const casa = montacargas.parentElement;
    let pendente = false;
    const mover = () => {
      pendente = false;
      const { top, height } = casa.getBoundingClientRect();
      const baixa = (window.innerHeight * .5 - top - 330) / (height - 420);
      montacargas.style.setProperty('--baixa', Math.min(1, Math.max(0, baixa)).toFixed(4));
    };
    const pedir = () => { if (!pendente) { pendente = true; requestAnimationFrame(mover); } };
    addEventListener('scroll', pedir, { passive: true });
    addEventListener('resize', pedir);
    mover();
  }

  // Aniversarios: velas
  const festa = $('.festa');
  if (festa) {
    const soprar = $('.soprar');
    const pedir = $('.pedir-festa');
    const acender = () => {
      festa.classList.remove('sopradas');
      soprar.textContent = t('Soprar as velas', 'Soplar las velas');
    };
    const poñer = anos => {
      $$('.vela', festa).forEach(vela => vela.classList.toggle('fora-da-torta', Number(vela.dataset.n) > anos));
      pedir.href = whatsapp(t(
        `Ola! Queremos celebrar un aniversario en Miudiños. Fai ${anos} ${anos === 1 ? 'ano' : 'anos'}.`,
        `¡Hola! Queremos celebrar un cumpleaños en Miudiños. Cumple ${anos} ${anos === 1 ? 'año' : 'años'}.`
      ));
      acender();
    };
    $$('.xoguete .bolas input').forEach(bola => bola.addEventListener('change', () => poñer(Number(bola.value))));
    soprar.addEventListener('click', () => {
      if (festa.classList.contains('sopradas')) return acender();
      festa.classList.add('sopradas');
      soprar.textContent = t('Acender outra vez', 'Encender otra vez');
    });
    poñer(Number($('.xoguete .bolas input:checked').value));
  }

  // Obradoiros: pintar a vila
  const vila = $('.vila');
  if (vila) {
    const cores = ['#e77556', '#e9ae3a', '#8fbdba', '#b3b87f', '#3f7f83', '#c65a3f'];
    const carton = '#c8925a';
    const casas = $$('.pinta', vila);
    const brocha = $('.brocha');
    const dicir = $('.pintadas');
    const contar = () => {
      const feitas = casas.filter(casa => casa.dataset.cor).length;
      brocha.textContent = feitas === casas.length ? t('Empezar outra vila', 'Empezar otro pueblo') : t('Pintar unha casa', 'Pintar una casa');
      dicir.textContent = feitas === 0 ? t('Unha vila de cartón, sen estrear.', 'Un pueblo de cartón, sin estrenar.')
        : feitas < casas.length ? t(`${feitas} de ${casas.length} pintadas.`, `${feitas} de ${casas.length} pintadas.`)
          : t('Vila rematada. Agora falta poñerlle nome.', 'Pueblo terminado. Ahora falta ponerle nombre.');
    };
    const pintar = casa => {
      const seguinte = casa.dataset.cor === undefined || casa.dataset.cor === '' ? casas.indexOf(casa) % cores.length : (Number(casa.dataset.cor) + 1) % cores.length;
      casa.dataset.cor = String(seguinte);
      $('.tinta', casa).style.fill = cores[seguinte];
      casa.classList.remove('recen');
      void casa.getBoundingClientRect();
      casa.classList.add('recen');
      contar();
    };
    casas.forEach(casa => casa.addEventListener('click', () => pintar(casa)));
    brocha.addEventListener('click', () => {
      const pendente = casas.find(casa => !casa.dataset.cor);
      if (pendente) return pintar(pendente);
      casas.forEach(casa => { casa.dataset.cor = ''; $('.tinta', casa).style.fill = carton; });
      contar();
    });
    contar();
  }

  // Campamentos: apagar a luz
  const interruptor = $('.interruptor');
  if (interruptor) {
    interruptor.addEventListener('click', () => {
      const escuras = interruptor.closest('.sala').classList.toggle('as-escuras');
      interruptor.setAttribute('aria-pressed', String(escuras));
      interruptor.textContent = escuras ? t('Acender a luz', 'Encender la luz') : t('Apagar a luz', 'Apagar la luz');
    });
  }

  // Contacto: postal e mapa
  const postal = $('.postal');
  if (postal) {
    const nome = $('#postal-nome');
    const texto = $('#postal-texto');
    const aviso = $('.aviso', postal);
    const explicacion = aviso.textContent;
    const escribir = () => {
      const baleiro = !texto.value.trim() ? texto : !nome.value.trim() ? nome : null;
      aviso.classList.toggle('mal', Boolean(baleiro));
      aviso.textContent = !baleiro ? explicacion : baleiro === texto
        ? t('A postal está en branco: escribe a mensaxe.', 'La postal está en blanco: escribe el mensaje.')
        : t('Falta asinar a postal co teu nome.', 'Falta firmar la postal con tu nombre.');
      if (baleiro) {
        baleiro.focus();
        return null;
      }
      return t(`Ola, son ${nome.value.trim()}.\n\n${texto.value.trim()}`, `Hola, soy ${nome.value.trim()}.\n\n${texto.value.trim()}`);
    };
    [nome, texto].forEach(campo => campo.addEventListener('input', () => {
      aviso.classList.remove('mal');
      aviso.textContent = explicacion;
    }));
    postal.addEventListener('submit', evento => {
      evento.preventDefault();
      const mensaxe = escribir();
      if (mensaxe) window.location.href = whatsapp(mensaxe);
    });
    $('.por-correo').addEventListener('click', () => {
      const mensaxe = escribir();
      if (mensaxe) window.location.href = `mailto:${CORREO}?subject=${encodeURIComponent('Consulta a Miudiños')}&body=${encodeURIComponent(mensaxe)}`;
    });
  }
  const mapa = $('.mapa');
  if (mapa) {
    $('button', mapa).addEventListener('click', () => {
      const marco = document.createElement('iframe');
      marco.src = mapa.dataset.mapa;
      marco.title = t('Mapa coa localización de Miudiños en Cee', 'Mapa con la ubicación de Miudiños en Cee');
      marco.referrerPolicy = 'no-referrer-when-downgrade';
      mapa.replaceChildren(marco);
    });
  }
})();
