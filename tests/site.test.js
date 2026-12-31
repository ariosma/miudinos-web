const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const FIXED_DATE = '2026-09-26T12:00:00';
class FixedDate extends Date {
  constructor(...args) {
    super(...(args.length ? args : [FIXED_DATE]));
  }
  static now() {
    return Date.parse(FIXED_DATE);
  }
}

function createApp() {
  const context = vm.createContext({
    Date: FixedDate,
    document: {
      addEventListener() {},
      querySelector(selector) {
        if (selector === '#bkDate') return { min: '2026-09-26', max: '2026-12-25' };
        throw new Error(`Unexpected DOM query: ${selector}`);
      }
    },
    window: { location: {} }
  });
  const source = fs.readFileSync(path.join(__dirname, '..', 'js', 'site.js'), 'utf8');
  vm.runInContext(source, context);
  return expression => vm.runInContext(expression, context);
}

test('all activities are for children no older than eight and exclude weekends', () => {
  const run = createApp();
  assert.equal(run('ACTIVITIES.every(item => item.minAge >= 0 && item.maxAge <= 8)'), true);
  assert.equal(run('ACTIVITIES.every(item => item.days.every(day => day > 0 && day < 6))'), true);
});

test('bebeteca offers weekday mornings only and accepts ages zero to two', () => {
  const run = createApp();
  run("booking.activity = 'bebeteca'");
  assert.deepEqual(Array.from(run("slotsForDate('2026-09-28')")), ['10:00', '11:30']);
  assert.equal(run("slotsForDate('2026-10-03').length"), 0);
  assert.equal(run("activity().minAge === 0 && activity().maxAge === 2"), true);
});

test('birthdays can only be requested on Fridays', () => {
  const run = createApp();
  run("booking.activity = 'cumpleanos'");
  assert.deepEqual(Array.from(run("slotsForDate('2026-10-02')")), ['16:30']);
  assert.equal(run("slotsForDate('2026-10-01').length"), 0);
  assert.equal(run("slotsForDate('2026-10-03').length"), 0);
});

test('invalid dates are rejected and WhatsApp requests encode message text', () => {
  const run = createApp();
  assert.equal(run("validDate('2026-02-30')"), false);
  assert.equal(run("validDate('2027-01-01')"), false);
  assert.equal(
    run("whatsappUrl('Peque & familia').includes('text=Peque%20%26%20familia')"),
    true
  );
});

test('weekday afternoons offer a full afternoon for 15 euros and an hour for 8 euros', () => {
  const run = createApp();
  assert.equal(run("ACTIVITIES.some(item => item.id === 'ludoteca')"), false);
  assert.equal(run("ACTIVITIES.find(item => item.id === 'talleres').price"), 15);
  assert.equal(run("ACTIVITIES.find(item => item.id === 'talleres-hora').price"), 8);
  run("booking.activity = 'talleres'");
  assert.deepEqual(Array.from(run("slotsForDate('2026-09-28')")), ['16:30']);
  run("booking.slot = '16:30'");
  assert.equal(run('bookingTime()'), '16:30–20:00');
  run("booking.activity = 'talleres-hora'");
  assert.deepEqual(Array.from(run("slotsForDate('2026-09-28')")), ['16:30', '17:00', '17:30', '18:00', '18:30', '19:00']);
  run("booking.slot = '19:00'");
  assert.equal(run('bookingTime()'), '19:00–20:00');
  assert.equal(run("slotsForDate('2026-10-03').length"), 0);
});

test('afternoon vouchers offer five, ten and twenty sessions without inventing prices', () => {
  const run = createApp();
  assert.equal(run("ACTIVITIES.find(item => item.id === 'bebeteca').price"), 7);
  assert.equal(run("ACTIVITIES.find(item => item.id === 'campamentos').price"), 100);
  assert.deepEqual(Array.from(run('VOUCHERS.map(v => v.sessions)')), [5, 10, 20]);
  assert.equal(run('VOUCHERS.every(v => !("price" in v))'), true);
});

test('activity labels and WhatsApp booking request are in Galician', () => {
  const run = createApp();
  assert.equal(run("ACTIVITIES.find(item => item.id === 'talleres').name"), 'Tardes de xogo e obradoiros');
  assert.equal(run("ACTIVITIES.find(item => item.id === 'cumpleanos').name"), 'Aniversarios dos venres');
  assert.equal(run('euros(7)'), new Intl.NumberFormat('gl-ES', { style: 'currency', currency: 'EUR' }).format(7));
  run("Object.assign(booking, { activity: 'bebeteca', date: '2026-09-28', slot: '10:00', children: 1, ages: [1], childName: 'Noa', name: 'Ana', phone: '665369101', notes: '' })");
  run('sendRequest()');
  const url = run('window.location.href');
  assert.equal(url.startsWith('https://wa.me/34665369101?text='), true);
  const message = new URL(url).searchParams.get('text');
  assert.match(message, /^Ola, gustaríame solicitar unha praza/);
  assert.match(message, /Actividade: Bebeteca\nData: 2026-09-28\nHorario proposto: 10:00/);
  assert.match(message, /idades: 1 ano/);
});

test('hourly booking request includes duration and hourly price', () => {
  const run = createApp();
  run("Object.assign(booking, { activity: 'talleres-hora', date: '2026-09-28', slot: '19:00', children: 1, ages: [5], childName: 'Noa', name: 'Ana', phone: '665369101', notes: '' })");
  run('sendRequest()');
  const message = new URL(run('window.location.href')).searchParams.get('text');
  assert.match(message, /Horario proposto: 19:00–20:00/);
  assert.match(message, /Prezo orientativo: 8,00\s*€ \/ peque e hora/);
});

test('email links encode the subject and body with the IDN domain', () => {
  const run = createApp();
  const url = run("emailUrl('Ola, son Ana. ¿Hai prazas?')");
  assert.equal(url.startsWith('mailto:contacto@xn--miudios-8za.gal?'), true);
  assert.equal(new URL(url).searchParams.get('subject'), 'Consulta a Miudiños');
  assert.equal(new URL(url).searchParams.get('body'), 'Ola, son Ana. ¿Hai prazas?');
});

test('contact form opens an email draft with the entered name and message', () => {
  const handlers = {};
  const fields = {
    '#ctName': { value: 'Ana' },
    '#ctMsg': { value: 'Quería saber se hai prazas.' },
    '#contactForm': { addEventListener(type, handler) { handlers[type] = handler; } },
    '#contactEmail': { addEventListener(type, handler) { handlers[`email-${type}`] = handler; } }
  };
  const context = vm.createContext({
    document: {
      addEventListener() {},
      querySelector(selector) { return fields[selector]; }
    },
    window: { location: {} }
  });
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'js', 'site.js'), 'utf8'), context);
  vm.runInContext('bindContactForm()', context);

  handlers['email-click']();

  const url = new URL(context.window.location.href);
  assert.equal(url.protocol, 'mailto:');
  assert.equal(url.searchParams.get('body'), 'Ola, son Ana.\n\nQuería saber se hai prazas.');
});

const ROOT = path.join(__dirname, '..');
const SITE = 'https://www.xn--miudios-8za.gal/';
const PAGES = [
  ['index.html', 'es.html'],
  ['espazo.html', 'espazo-es.html'],
  ['actividades.html', 'actividades-es.html'],
  ['tarifas.html', 'tarifas-es.html'],
  ['contacto.html', 'contacto-es.html'],
  ['aniversarios-cee.html', 'cumpleanos-infantiles-cee.html'],
  ['obradoiros-infantis-cee.html', 'talleres-infantiles-cee.html'],
  ['campamentos-infantis-cee.html', 'campamentos-infantiles-cee.html'],
  ['contos.html', 'contos-es.html'],
  ['conto.html', 'conto-es.html'],
  ['conto2.html', 'conto2-es.html'],
  ['conto3.html', 'conto3-es.html'],
  ['conto4.html', 'conto4-es.html'],
  ['conto5.html', 'conto5-es.html']
];
const ALL_PAGES = PAGES.flat();
const read = file => fs.readFileSync(path.join(ROOT, file), 'utf8');
const absolute = file => SITE + (file === 'index.html' ? '' : file);
const plain = html => html.replace(/<[^>]+>/g, ' ').replace(/&nbsp;|\u2060/g, match => match === '\u2060' ? '' : ' ').replace(/\s+/g, ' ');

test('every page has a Galician and a Spanish version that point to each other', () => {
  for (const [gl, es] of PAGES) {
    for (const [file, lang] of [[gl, 'gl'], [es, 'es']]) {
      const html = read(file);
      assert.match(html, new RegExp(`<html lang="${lang}">`), file);
      assert.ok(html.includes(`<link rel="canonical" href="${absolute(file)}">`), file);
      assert.ok(html.includes(`<link rel="alternate" hreflang="gl" href="${absolute(gl)}">`), file);
      assert.ok(html.includes(`<link rel="alternate" hreflang="es" href="${absolute(es)}">`), file);
      assert.ok(html.includes(`<meta property="og:url" content="${absolute(file)}">`), file);
      assert.equal((html.match(/<h1[ >]/g) || []).length, 1, file);
      assert.ok(html.includes(`href="${lang === 'gl' ? es : gl}" lang="${lang === 'gl' ? 'es' : 'gl'}"`), file);
    }
  }
  for (const version of [0, 1]) {
    const titles = PAGES.map(pair => read(pair[version]).match(/<title>([^<]+)<\/title>/)[1]);
    assert.equal(new Set(titles).size, PAGES.length);
  }
});

test('internal links, anchors and images resolve', () => {
  for (const file of ALL_PAGES) {
    const html = read(file);
    for (const [, target] of html.matchAll(/ (?:href|src)="([^"]+)"/g)) {
      if (/^(?:https?:|mailto:)/.test(target)) continue;
      const [url, anchor] = target.split('#');
      const destination = url.split('?')[0] || file;
      assert.ok(fs.existsSync(path.join(ROOT, destination)), `${file} -> ${target}`);
      if (anchor) assert.ok(read(destination).includes(`id="${anchor}"`), `${file} -> ${target}`);
    }
    const image = html.match(/<meta property="og:image" content="([^"]+)">/)[1];
    assert.ok(image.startsWith(SITE), file);
    assert.ok(fs.existsSync(path.join(ROOT, image.slice(SITE.length))), `${file} -> ${image}`);
  }
});

test('all pages share one style sheet and script, each story adds the book and its own scenes, without the Christmas campaign', () => {
  for (const file of ALL_PAGES) {
    const html = read(file);
    const story = STORIES.find(({ files }) => files.includes(file));
    assert.deepEqual([...html.matchAll(/<link rel="stylesheet" href="(?!https:)([^"?]+)/g)].map(match => match[1]), story ? ['miudinos.css', 'libro.css', `${story.name}.css`] : ['miudinos.css'], file);
    assert.deepEqual([...html.matchAll(/<script src="([^"?]+)/g)].map(match => match[1]), story ? ['libro.js', 'voz.js', `${story.name}.js`, 'miudinos.js'] : ['miudinos.js'], file);
    assert.doesNotMatch(html, /nadal|navidad|christmas|papanoel|papá noel|seasonal/i, file);
  }
});

test('ages, timetables and prices agree in both languages', () => {
  for (const [file, texts] of Object.entries({
    'actividades.html': ['De luns a venres, 10:00–13:00 De 0 a 3 anos', 'De luns a venres, 16:30–20:00 De 3 a 8 anos', '7 € bebé e acompañante', '15 € por crianza, a tarde completa', '8 € por crianza e hora'],
    'actividades-es.html': ['De lunes a viernes, 10:00–13:00 De 0 a 3 años', 'De lunes a viernes, 16:30–20:00 De 3 a 8 años', '7 € bebé y acompañante', '15 € por peque, la tarde completa', '8 € por peque y hora'],
    'tarifas.html': ['7 € bebé e acompañante', '8 € por crianza', '15 € por crianza', '5 tardes', '10 tardes', '20 tardes', 'Aínda non hai reservas'],
    'tarifas-es.html': ['7 € bebé y acompañante', '8 € por peque', '15 € por peque', '5 tardes', '10 tardes', '20 tardes', 'Las reservas aún no están abiertas']
  })) {
    const text = plain(read(file));
    for (const expected of texts) assert.ok(text.includes(expected), `${file}: ${expected}`);
  }
  for (const file of ALL_PAGES) assert.doesNotMatch(plain(read(file)), /0 a 2 an|0 a 2 añ/, file);
  for (const file of ALL_PAGES) assert.doesNotMatch(plain(read(file)), /\b20(?:2[7-9]|[3-9]\d)\b/, `${file} mentions a future date`);
});

test('WhatsApp and Instagram shortcuts stay visible on all screens', () => {
  const labels = [
    { whatsapp: 'Abrir o chat de Miudiños en WhatsApp', instagram: 'Abrir o Instagram de Miudiños' },
    { whatsapp: 'Abrir el chat de Miudiños en WhatsApp', instagram: 'Abrir el Instagram de Miudiños' }
  ];
  const urls = { whatsapp: 'https://wa.me/34665369101', instagram: 'https://www.instagram.com/miudinos.cee/' };
  for (const pair of PAGES) {
    pair.forEach((file, version) => {
      const shortcuts = read(file).match(/<aside class="falar"[\s\S]*?<\/aside>/)?.[0];
      assert.ok(shortcuts, file);
      for (const network of ['whatsapp', 'instagram']) {
        assert.ok(shortcuts.includes(`<a class="${network}" href="${urls[network]}" target="_blank" rel="noopener" aria-label="${labels[version][network]}"><svg`), `${file}: ${network}`);
      }
    });
  }
  const css = read('miudinos.css');
  assert.match(css.match(/\.falar \{([^}]+)\}/)?.[1], /position: fixed/);
  assert.doesNotMatch(css, /\.falar(?: a| \.\w+)? \{[^}]*display: none/);
});

test('search metadata, local business data and sitemap refer to the published pages', () => {
  const html = read('index.html');
  const schemas = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map(match => JSON.parse(match[1]));
  const business = schemas.find(schema => schema['@type'] === 'LocalBusiness');
  assert.match(html, /<title>Miudiños \| Espazo infantil en Cee/);
  assert.match(html, /<meta name="twitter:card" content="summary_large_image">/);
  assert.equal(business.url, SITE);
  assert.equal(business.address.addressLocality, 'Cee');
  assert.equal(business.address.streetAddress, 'Avenida Fernando Blanco, 57');
  for (const file of ALL_PAGES) {
    for (const [, json] of read(file).matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) assert.doesNotThrow(() => JSON.parse(json), file);
  }
  const urls = [...read('sitemap.xml').matchAll(/<loc>([^<]+)<\/loc>/g)].map(match => match[1]);
  assert.deepEqual([...urls].sort(), ALL_PAGES.map(absolute).sort());
});

// Os contos. Páxina a páxina: texto, xesto e texto de despois
const STORIES = [
  {
    name: 'conto',
    files: ['conto.html', 'conto-es.html'],
    title: ['A caixa que petou na porta de Miudiños', 'La caja que llamó a la puerta de Miudiños'],
    intro: ['Un conto para ler xuntos. Os ruídos facédelos vós.', 'Un cuento para leer juntos. Los ruidos los hacéis vosotros.'],
    steps: [0, 1, 3, 3, 4, 1, 6, 4, 1, 0],
    pages: [
      [
        ['Fóra chovía a mares. E alguén petou na porta: toc, toc, toc.', 'Abre a porta', 'Non había ninguén. Só unha caixa.'],
        ['Fuera llovía a mares. Y alguien llamó a la puerta: toc, toc, toc.', 'Abre la puerta', 'No había nadie. Solo una caja.']
      ],
      [
        ['A caixa estaba mollada, tremía un pouco e facía achís.', 'Toca a caixa', 'Dentro había unha gaivota!'],
        ['La caja estaba mojada, temblaba un poco y hacía achís.', 'Toca la caja', '¡Dentro había una gaviota!']
      ],
      [
        ['Vivía nun faro, pero alguén esquecera acendelo. Así non hai quen atope a casa.', 'Sécalle as plumas', 'Moito mellor. Un pouco despeiteada.'],
        ['Vivía en un faro, pero alguien había olvidado encenderlo. Así no hay quien encuentre la casa.', 'Sécale las plumas', 'Mucho mejor. Un poco despeinada.']
      ],
      [
        ['—Nós levámoste —dixo a nena. Meteuse na caixa, e a caixa botou a navegar.', 'Sopra', 'Adeus, Cee! Volvemos para a merenda.'],
        ['—Nosotros te llevamos —dijo la niña. Se metió en la caja, y la caja echó a navegar.', 'Sopla', '¡Adiós, Cee! Volvemos para la merienda.']
      ],
      [
        ['Entón chegou unha onda das grandes, e a caixa deixou de ser un barco.', 'Dálle a volta', 'Do revés era un tellado. E salvou da chuvia un cangrexo que quedara sen casa.'],
        ['Entonces llegó una ola de las grandes, y la caja dejó de ser un barco.', 'Dale la vuelta', 'Del revés era un tejado. Y salvó de la lluvia a un cangrejo que se había quedado sin casa.']
      ],
      [
        ['Fíxose de noite. A nena acendeu a lanterna e meteuna na caixa.', 'Faille buracos', 'A caixa encheuse de estrelas, e un polbo que lle tiña medo á noite quedou durmido.'],
        ['Se hizo de noche. La niña encendió la linterna y la metió en la caja.', 'Hazle agujeros', 'La caja se llenó de estrellas, y un pulpo que tenía miedo a la noche se quedó dormido.']
      ],
      [
        ['Subírona ao máis alto do faro. A luz viuse ata en Fisterra.', 'Unha balea pequena que se perdera.', 'A súa nai, que a andaba buscando.', 'O polbo, que seguía durmindo.', 'Miudiños, coa luz acesa.', 'Move a luz', 'Esa noite non se perdeu ninguén.'],
        ['La subieron a lo más alto del faro. La luz se vio hasta en Fisterra.', 'Una ballena pequeña que se había perdido.', 'Su madre, que la andaba buscando.', 'El pulpo, que seguía durmiendo.', 'Miudiños, con la luz encendida.', 'Mueve la luz', 'Esa noche no se perdió nadie.']
      ],
      [
        ['A gaivota quedou no seu faro. A nena chegou tarde á merenda. E a caixa?', 'Mira dentro', 'Estaba baleira. Ben, case: o cangrexo xa tiña casa.'],
        ['La gaviota se quedó en su faro. La niña llegó tarde a la merienda. ¿Y la caja?', 'Mira dentro', 'Estaba vacía. Bueno, casi: el cangrejo ya tenía casa.']
      ],
      [
        ['A última páxina non está aquí. Buscade unha caixa. A quen vai salvar a vosa?', 'Xa podedes apagar a pantalla.', 'Ler outra vez'],
        ['La última página no está aquí. Buscad una caja. ¿A quién va a salvar la vuestra?', 'Ya podéis apagar la pantalla.', 'Leer otra vez']
      ]
    ]
  },
  {
    name: 'conto2',
    files: ['conto2.html', 'conto2-es.html'],
    title: ['A mesa que non paraba de medrar', 'La mesa que no paraba de crecer'],
    intro: ['Un conto para ler xuntos. Mellor á hora da merenda.', 'Un cuento para leer juntos. Mejor a la hora de la merienda.'],
    steps: [0, 3, 2, 3, 1, 3, 4, 1, 0],
    pages: [
      [
        ['Era unha mesa pequena, pero o cangrexo só lle vía as patas.', 'Arrima a caixa', 'Puxeron a caixa ao lado. Xa había mesa alta e mesa baixa.'],
        ['Era una mesa pequeña, pero el cangrejo solo le veía las patas.', 'Arrima la caja', 'Pusieron la caja al lado. Ya había mesa alta y mesa baja.']
      ],
      [
        ['Chegou Brais a toda velocidade, cunha torta no colo. Pero as cadeiras non lle deixaban sitio ás rodas.', 'Aparta as cadeiras', 'Quitaron dúas cadeiras e puxeron unha táboa longa. Brais quedou no medio, que é onde se reparte a torta.'],
        ['Llegó Brais a toda velocidad, con una tarta en el regazo. Pero las sillas no dejaban sitio a las ruedas.', 'Aparta las sillas', 'Quitaron dos sillas y pusieron una tabla larga. Brais se quedó en el medio, que es donde se reparte la tarta.']
      ],
      [
        ['O polbo trouxo oito culleres, unha para cada brazo. Xa non cabía nin unha galleta.', 'Quita a porta', 'A porta fixo de mesa. E desde aquela ninguén ten que petar.'],
        ['El pulpo trajo ocho cucharas, una para cada brazo. Ya no cabía ni una galleta.', 'Quita la puerta', 'La puerta hizo de mesa. Y desde entonces nadie tiene que llamar.']
      ],
      [
        ['Na punta da mesa había unha vieira. Cando alguén falaba alto, pechábase.', 'Gardar silencio', 'Falaron todos baixiño, e a vieira abriuse. Traía a marmelada.'],
        ['En la punta de la mesa había una vieira. Cuando alguien hablaba alto, se cerraba.', 'Guardar silencio', 'Hablaron todos bajito, y la vieira se abrió. Traía la mermelada.']
      ],
      [
        ['Faltaba a balea pequena. Pero as baleas non caben nas casas.', 'Estira a mesa', 'Entón saíu a mesa.'],
        ['Faltaba la ballena pequeña. Pero las ballenas no caben en las casas.', 'Estira la mesa', 'Entonces salió la mesa.']
      ],
      [
        ['Baixou a costa, cruzou o peirao e meteuse no mar.', 'Unha avoa que trouxo a súa cadeira.', 'Un can sen convite.', 'Unha mariñeira con sono.', 'E a balea, coa boca aberta.', 'Segue a mesa', 'E aínda quedaba sitio.'],
        ['Bajó la cuesta, cruzó el muelle y se metió en el mar.', 'Una abuela que se trajo su silla.', 'Un perro sin invitación.', 'Una marinera con sueño.', 'Y la ballena, con la boca abierta.', 'Sigue la mesa', 'Y todavía quedaba sitio.']
      ],
      [
        ['Cando se fixo de noite, sobraba unha cadeira. —Gardámola? —preguntou o polbo.', 'Acende a luz', '—Non —dixo a nena—. É para quen chegue.'],
        ['Cuando se hizo de noche, sobraba una silla. —¿La guardamos? —preguntó el pulpo.', 'Enciende la luz', '—No —dijo la niña—. Es para quien llegue.']
      ],
      [
        ['A última cadeira non está aquí. Poñede a mesa. A quen lle facedes sitio?', 'Xa podedes apagar a pantalla.', 'Ler outra vez'],
        ['La última silla no está aquí. Poned la mesa. ¿A quién le hacéis sitio?', 'Ya podéis apagar la pantalla.', 'Leer otra vez']
      ]
    ]
  },
  {
    name: 'conto3',
    files: ['conto3.html', 'conto3-es.html'],
    title: ['A peza que non tiña oco', 'La pieza que no tenía hueco'],
    intro: ['Un conto para ler xuntos. As tesoiras, para o final.', 'Un cuento para leer juntos. Las tijeras, para el final.'],
    steps: [0, 3, 3, 3, 1, 1, 3, 3, 1, 0],
    pages: [
      [
        ['Cada peza tiña o seu oco. Bóla, o redondo. Dado, o cadrado. Pico, o de tres puntas.', 'Mete as pezas', 'Plop, plop, plop. Todo no seu sitio.'],
        ['Cada pieza tenía su hueco. Bola, el redondo. Dado, el cuadrado. Pico, el de tres puntas.', 'Mete las piezas', 'Plop, plop, plop. Todo en su sitio.']
      ],
      [
        ['Un día chegou unha peza que parecía unha nube con cóbados.', 'Proba a metela', 'Non entraba polo redondo. Nin polo cadrado. Nin polo de tres puntas.'],
        ['Un día llegó una pieza que parecía una nube con codos.', 'Prueba a meterla', 'No entraba por el redondo. Ni por el cuadrado. Ni por el de tres puntas.']
      ],
      [
        ['Buscáronlle un oco por toda a casa.', 'Na zapatilla cheiraba a pé.', 'Na pota había sopa.', 'E na caixa do cangrexo, un cangrexo.', 'Busca un oco', 'Ningún era o seu.'],
        ['Le buscaron un hueco por toda la casa.', 'En la zapatilla olía a pie.', 'En la olla había sopa.', 'Y en la caja del cangrejo, un cangrejo.', 'Busca un hueco', 'Ninguno era el suyo.']
      ],
      [
        ['Á hora de durmir, cada quen entrou polo seu oco. Nube quedou fóra, coma se nada.', 'Escoita', 'Dentro sobraba sitio. E non durmía ninguén.'],
        ['A la hora de dormir, cada cual entró por su hueco. Nube se quedó fuera, como si nada.', 'Escucha', 'Dentro sobraba sitio. Y no dormía nadie.']
      ],
      [
        ['Entón Dado mirou para arriba.', 'Levanta a tapa', 'A caixa tiña tapa! Levaban toda a vida entrando polos ocos.'],
        ['Entonces Dado miró hacia arriba.', 'Levanta la tapa', '¡La caja tenía tapa! Llevaban toda la vida entrando por los huecos.']
      ],
      [
        ['Saíron todos. Fóra ía frío, e Nube abriu os cóbados.', 'Arrímaos', 'Nube non tiña oco. Tiña tres.'],
        ['Salieron todos. Fuera hacía frío, y Nube abrió los codos.', 'Arrímalos', 'Nube no tenía hueco. Tenía tres.']
      ],
      [
        ['A caixa quedou aberta. Agora entra quen quere.', 'Que pasen', 'Pasaron un cangrexo, unha zapatilla e media gaivota.'],
        ['La caja se quedó abierta. Ahora entra quien quiere.', 'Que pasen', 'Pasaron un cangrejo, una zapatilla y media gaviota.']
      ],
      [
        ['A Nube aínda lle quedaba un oco. Era este.', 'Pon a man', 'É o teu.'],
        ['A Nube aún le quedaba un hueco. Era este.', 'Pon la mano', 'Es el tuyo.']
      ],
      [
        ['A última peza non está aquí. Recortádea vós. Quen cabe nela?', 'Xa podedes apagar a pantalla.', 'Ler outra vez'],
        ['La última pieza no está aquí. Recortadla vosotros. ¿Quién cabe en ella?', 'Ya podéis apagar la pantalla.', 'Leer otra vez']
      ]
    ]
  },
  {
    name: 'conto4',
    files: ['conto4.html', 'conto4-es.html'],
    title: ['O foguete que deitou os planetas', 'El cohete que acostó a los planetas'],
    intro: ['Un conto para ler xuntos. Mellor xa co pixama posto.', 'Un cuento para leer juntos. Mejor ya con el pijama puesto.'],
    steps: [0, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, 0],
    pages: [
      [
        ['Era hora de durmir. Pero o ceo estaba cheo de luces acesas.', 'Tira da cadea', 'Tres, dous, un… A lámpada era un foguete!'],
        ['Era hora de dormir. Pero el cielo estaba lleno de luces encendidas.', 'Tira de la cadena', 'Tres, dos, uno… ¡La lámpara era un cohete!']
      ],
      [
        ['Mercurio era o máis pequeno e non paraba de correr.', 'Cólleo', 'Quedou durmido correndo.'],
        ['Mercurio era el más pequeño y no paraba de correr.', 'Cógelo', 'Se quedó dormido corriendo.']
      ],
      [
        ['Venus tiña moita calor e non podía durmir.', 'Quítalle a manta', 'Levaba postas todas as nubes.'],
        ['Venus tenía mucho calor y no podía dormir.', 'Quítale la manta', 'Llevaba puestas todas las nubes.']
      ],
      [
        ['Marte tiña a cama chea de area.', 'Sacode as sabas', 'Coma cando volves da praia.'],
        ['Marte tenía la cama llena de arena.', 'Sacude las sábanas', 'Como cuando vuelves de la playa.']
      ],
      [
        ['Xúpiter era o máis grande e tiña unha tormenta na barriga.', 'Frégalle a barriga', 'Á tormenta tamén lle entrou o sono.'],
        ['Júpiter era el más grande y tenía una tormenta en la barriga.', 'Frótale la barriga', 'A la tormenta también le entró sueño.']
      ],
      [
        ['Saturno non sabía durmir cos aneis postos.', 'Quítallos', 'Un, dous, tres… Tiña moitísimos.'],
        ['Saturno no sabía dormir con los anillos puestos.', 'Quítaselos', 'Uno, dos, tres… Tenía muchísimos.']
      ],
      [
        ['Urano xa estaba deitado.', 'Arróupao', 'De lado, coma ti.'],
        ['Urano ya estaba tumbado.', 'Arrópalo', 'De lado, como tú.']
      ],
      [
        ['Neptuno estaba tan lonxe que ninguén lle daba as boas noites.', 'Dálle as boas noites', 'E o vento calou.'],
        ['Neptuno estaba tan lejos que nadie le daba las buenas noches.', 'Dale las buenas noches', 'Y el viento se calló.']
      ],
      [
        ['De volta viron un planeta azul, cunha luz acesa.', 'Achégate', 'Era a túa.'],
        ['De vuelta vieron un planeta azul, con una luz encendida.', 'Acércate', 'Era la tuya.']
      ],
      [
        ['Só quedaba unha luz.', 'Tira da cadea', 'Boas noites.'],
        ['Solo quedaba una luz.', 'Tira de la cadena', 'Buenas noches.']
      ],
      [
        ['A última luz non está aquí. Apagádea vós. Quen deita a quen?', 'Xa podedes apagar a pantalla.', 'Ler outra vez'],
        ['La última luz no está aquí. Apagadla vosotros. ¿Quién acuesta a quién?', 'Ya podéis apagar la pantalla.', 'Leer otra vez']
      ]
    ]
  },
  {
    name: 'conto5',
    files: ['conto5.html', 'conto5-es.html'],
    title: ['A escavadora que falaba baixiño', 'La excavadora que hablaba bajito'],
    intro: ['Un conto para ler xuntos. Primeiro a berros, despois ao oído.', 'Un cuento para leer juntos. Primero a gritos, después al oído.'],
    steps: [0, 3, 3, 1, 3, 3, 1, 3, 3, 1, 4, 0],
    pages: [
      [
        ['A escavadora era a máquina máis ruidosa da obra.', 'Arráncaa', 'BRRRUM! Ata as nubes botaban a correr.'],
        ['La excavadora era la máquina más ruidosa de la obra.', 'Arráncala', '¡BRRRUM! Hasta las nubes echaban a correr.']
      ],
      [
        ['Cavaba e soltaba, cavaba e soltaba. Catapum!', 'Cava', 'Pero na terceira pada había un ovo.'],
        ['Cavaba y soltaba, cavaba y soltaba. ¡Catapum!', 'Cava', 'Pero en la tercera palada había un huevo.']
      ],
      [
        ['Unha píllara do tamaño dunha pataca púxose diante.', 'Escóitaa', '—Alto! —dixo. E a escavadora, que pesaba vinte toneladas, parou.'],
        ['Un chorlitejo del tamaño de una patata se puso delante.', 'Escúchalo', '—¡Alto! —dijo. Y la excavadora, que pesaba veinte toneladas, paró.']
      ],
      [
        ['O ovo precisaba calma. Había que apagalo todo.', 'O camión calou.', 'A grúa deixou de pitar.', 'A formigoneira calou. Hip! Case.', 'Apaga as máquinas', 'E por primeira vez oíuse o mar.'],
        ['El huevo necesitaba calma. Había que apagarlo todo.', 'El camión se quedó callado.', 'La grúa dejó de pitar.', 'La hormigonera se quedó callada. ¡Hip! Casi.', 'Apaga las máquinas', 'Y por primera vez se oyó el mar.']
      ],
      [
        ['Había que seguir coa obra sen facer ruído.', 'Ponlle as zapatillas', 'O camión andaba nas puntas dos pés. Con seis rodas é dificilísimo.'],
        ['Había que seguir con la obra sin hacer ruido.', 'Ponle las zapatillas', 'El camión andaba de puntillas. Con seis ruedas es dificilísimo.']
      ],
      [
        ['A grúa baixaba o tellado coma quen deita un bebé.', 'Báixao amodo', 'Nin o po se decatou.'],
        ['La grúa bajaba el tejado como quien acuesta a un bebé.', 'Bájalo despacio', 'Ni el polvo se enteró.']
      ],
      [
        ['De noite, cando todos durmían, a escavadora faláballe ao ovo. Moi baixiño.', 'Fálalle', 'Brrrum, brrrum… Era a única nana que sabía.'],
        ['De noche, cuando todos dormían, la excavadora le hablaba al huevo. Muy bajito.', 'Háblale', 'Brrrum, brrrum… Era la única nana que sabía.']
      ],
      [
        ['Unha mañá oíuse un ruído: crac. Quen fora?', 'O camión non fora.', 'A grúa tampouco.', 'A formigoneira xa non tiña impo.', 'Búscao', 'Fora o ovo.'],
        ['Una mañana se oyó un ruido: crac. ¿Quién había sido?', 'El camión no había sido.', 'La grúa tampoco.', 'La hormigonera ya no tenía hipo.', 'Búscalo', 'Había sido el huevo.']
      ],
      [
        ['A píllara pequena sacudiu a casca, mirou para todos e abriu o peteiro.', 'E que dixo?', 'BRRRUM! Sabía a nana enteira.'],
        ['El chorlitejo pequeño se sacudió la cáscara, miró a todos y abrió el pico.', '¿Y qué dijo?', '¡BRRRUM! Se sabía la nana entera.']
      ],
      [
        ['E a obra enteira contestou.', 'Fai ruído', 'Así se fixo esta casa. Por iso hai sempre tanto ruído.'],
        ['Y la obra entera contestó.', 'Haz ruido', 'Así se hizo esta casa. Por eso hay siempre tanto ruido.']
      ],
      [
        ['O último brrrum non está aquí. Facédeo vós. Quen o di máis baixiño?', 'Xa podedes apagar a pantalla.', 'Ler outra vez'],
        ['El último brrrum no está aquí. Hacedlo vosotros. ¿Quién lo dice más bajito?', 'Ya podéis apagar la pantalla.', 'Leer otra vez']
      ]
    ]
  }
];
const inner = html => html.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const storyPages = file => read(file).match(/<article class="paxina[\s\S]*?<\/article>/g);
const stepsOf = pages => pages.map(page => Number(page.match(/data-pasos="(\d+)"/)?.[1] || 0));
// Ao rematar, cada conto convida ao seguinte; o último, ao primeiro
const nextStory = story => STORIES[(STORIES.indexOf(story) + 1) % STORIES.length];
// Medidas dun JPEG, da súa cabeceira
const jpegSize = buffer => {
  for (let i = 2; i < buffer.length;) {
    const [marker, length] = [buffer[i + 1], buffer.readUInt16BE(i + 2)];
    if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker)) return [buffer.readUInt16BE(i + 7), buffer.readUInt16BE(i + 5)];
    i += 2 + length;
  }
};

test('each story tells the same pages, gestures and texts in both languages, in the same order', () => {
  for (const { files, title, intro, steps, pages: texts } of STORIES) {
    files.forEach((file, version) => {
      const pages = storyPages(file);
      assert.deepEqual(stepsOf(pages), steps, file);
      assert.equal(inner(pages[0].match(/<h1[\s\S]*?<\/h1>/)[0]), title[version]);
      assert.ok(pages[0].includes(`>${intro[version]}<`), file);
      texts.forEach((page, i) => {
        let from = 0;
        for (const text of page[version].filter((_, k, all) => k !== all.length - 2 || i === texts.length - 1)) {
          const at = pages[i + 1].indexOf(`>${text}<`, from);
          assert.ok(at >= 0, `${file} p${i + 1}: ${text}`);
          from = at;
        }
        for (const text of page[version]) assert.ok(pages[i + 1].includes(`>${text}<`), `${file} p${i + 1}: ${text}`);
        assert.equal((pages[i + 1].match(/<button class="boton facer"/g) || []).length, steps[i + 1] ? 1 : 0, `${file} p${i + 1}`);
      });
      assert.ok(read(file).includes(version ? 'Para leer en el regazo o en el suelo. No hace falta tocarlo todo: también podéis pasar las páginas y contarlo a vuestra manera.' : 'Para ler no colo ou no chan. Non fai falta tocar todo: tamén podedes pasar as páxinas e contalo ao voso xeito.'), file);
    });
  }
});

test('each story names itself with its full title and describes itself for search engines', () => {
  for (const { files, title } of STORIES) {
    files.forEach((file, version) => {
      const html = read(file);
      assert.ok(html.match(/<title>([^<]+)/)[1].startsWith(title[version]), file);
      assert.ok(html.match(/<meta property="og:title" content="([^"]+)/)[1].startsWith(title[version]), file);
      assert.ok(html.match(/<meta name="description" content="([^"]+)/)[1].startsWith(title[version]), file);
      const stories = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map(match => JSON.parse(match[1])).filter(schema => schema['@type'] === 'ShortStory');
      assert.equal(stories.length, 1, file);
      assert.deepEqual([stories[0].name, stories[0].url, stories[0].inLanguage, stories[0].isAccessibleForFree], [title[version], absolute(file), ['gl', 'es'][version], true], file);
      assert.equal(stories[0].image, html.match(/<meta property="og:image" content="([^"]+)">/)[1], file);
    });
  }
});

test('each story has its own picture to share in each language and the other pages keep the house', () => {
  const pictures = PAGES.flatMap(pair => pair.map((file, version) => {
    const picture = read(file).match(/<meta property="og:image" content="([^"]+)">/)[1].slice(SITE.length);
    const story = STORIES.find(({ files }) => files.includes(file));
    assert.equal(picture, `images/${story ? `${story.name}-compartir` : 'miudinos-compartir'}${version ? '-es' : ''}.jpg`, file);
    return story ? picture : null;
  })).filter(Boolean);
  assert.equal(new Set(pictures).size, STORIES.length * 2);
  for (const picture of pictures) {
    const buffer = fs.readFileSync(path.join(ROOT, picture));
    assert.deepEqual(jpegSize(buffer), [1200, 630], picture);
    assert.ok(buffer.length < 150 * 1024, `${picture}: ${buffer.length}`);
  }
});

test('every story is linked from the home page, the space and every footer, and each one leads to the next', () => {
  for (const version of [0, 1]) {
    const [home, space] = [read(PAGES[0][version]), read(PAGES[1][version])];
    const box = home.match(/<section class="caixa"[\s\S]*?<\/section>/)[0];
    const corner = space.match(/<li id="contos">[\s\S]*?<\/li><\/ul><\/div><\/li>/)[0];
    assert.ok(inner(corner).includes(version ? 'Un cuento más' : 'Un conto máis'));
    assert.ok(box.includes(`<h3>${version ? 'Cinco cuentos para leer juntos' : 'Cinco contos para ler xuntos'}</h3>`));
    assert.deepEqual([...box.matchAll(/<a class="ao-conto" href="([^"]+)"><svg/g)].map(match => match[1]), STORIES.map(({ files }) => files[version]));
    for (const story of STORIES) {
      const [file, title, other] = [story.files[version], story.title[version], nextStory(story)];
      assert.ok(box.match(new RegExp(`<a class="ao-conto" href="${file}">[\\s\\S]*?</a>`))?.[0].endsWith(`${title}</a>`), `home: ${file}`);
      assert.ok(corner.includes(`<a href="${file}">${title}</a>`), `space: ${file}`);
      const html = read(file);
      assert.ok(html.match(/<nav class="pasar"[\s\S]*?<\/nav>/)[0].includes(`<a class="boton segundo outro-conto" href="${other.files[version]}" aria-label="${version ? 'Otro cuento' : 'Outro conto'}: ${other.title[version]}">`), `${file}: at the end`);
      const doors = html.match(/<div class="portas ancho">[\s\S]*?<\/section>/)[0];
      assert.ok(doors.includes(`<a class="porta" href="${other.files[version]}"`) && doors.includes(`<span class="nome">${other.title[version]}</span>`), `${file}: at its doors`);
      assert.doesNotMatch(html.match(/<nav class="menu"[\s\S]*?<\/nav>/)[0], /conto\d?(?:-es)?\.html"(?! lang)/, `${file}: the main menu stays the same`);
    }
    for (const pair of PAGES) {
      assert.ok(read(pair[version]).match(/<div class="pe">[\s\S]*?<\/footer>/)[0].includes(`<a href="contos${version ? '-es' : ''}.html">${version ? 'Cuentos' : 'Contos'}</a>`), pair[version]);
    }
  }
});

test('the stories page is in the main menu and lets you choose any story by its cover', () => {
  for (const version of [0, 1]) {
    const file = ['contos.html', 'contos-es.html'][version];
    const books = [...read(file).matchAll(/<a class="libro-e" href="([^"]+)">[\s\S]*?<img src="([^"?]+)[^>]*>[\s\S]*?<span class="titulo">([^<]+)<\/span><span class="de-que">([^<]{20,})<\/span><\/a>/g)];
    assert.deepEqual(books.map(book => book[1]), STORIES.map(({ files }) => files[version]));
    assert.deepEqual(books.map(book => book[3]), STORIES.map(({ title }) => title[version]));
    for (const book of books) assert.ok(fs.statSync(path.join(ROOT, book[2])).size < 100 * 1024, book[2]);
    for (const pair of PAGES) {
      const menu = read(pair[version]).match(/<nav class="menu"[\s\S]*?<\/nav>/)[0];
      assert.match(menu, new RegExp(`<a href="${file}"[^>]*>${version ? 'Cuentos' : 'Contos'}</a>`), pair[version]);
    }
  }
});

test('every story scene is described, framed and readable without JavaScript', () => {
  for (const file of STORIES.flatMap(({ files }) => files)) {
    for (const page of storyPages(file)) {
      assert.match(page, /role="img" aria-label="[^"]{20,}"/, file);
      assert.match(page, /data-accion="[\d. ]+"/, file);
      // Os botóns e a nota da voz só serven con JavaScript
      assert.doesNotMatch(page.replace(/<button[^>]*>|<p class="con-ia" hidden>/g, ''), / hidden[ >]/, `${file}: texts are visible until libro.js runs`);
    }
    assert.match(read(file), /<div class="paxinas" aria-live="polite">/, file);
  }
});

test('one engine turns the pages of every story and each story brings a scene for every page', () => {
  const engine = read('libro.js');
  assert.match(engine, /window\.escenasDoConto = /);
  for (const { name, files } of STORIES) {
    const scenes = read(`${name}.js`);
    assert.match(scenes, /^escenasDoConto\(/m);
    for (const [, page] of read(files[0]).matchAll(/ data-paxina="(\w+)"/g)) assert.match(scenes, new RegExp(`escenas\\.${page} = `), `${name}: ${page}`);
    for (const source of [engine, scenes]) assert.doesNotMatch(source, /https?:\/\/|fetch\(|XMLHttpRequest|\bimport\b/);
    // Nada do motor repetido nas escenas
    assert.doesNotMatch(scenes, /vira-folla|--franxa|\.adiante|\.puntos/, name);
  }
});

test('Inés reads every text of each story in both languages, only when asked, and the cover credits her', () => {
  const spoken = JSON.parse(read('voz/textos.json'));
  const clean = html => html.replace(/<[^>]+>/g, '').trim();
  assert.doesNotMatch(read('voz.js'), /https?:\/\/|XMLHttpRequest|\bimport\b|autoplay/);
  for (const { name, files } of STORIES) {
    files.forEach((file, i) => {
      const key = `${name}-${['gl', 'es'][i]}`;
      const html = read(file);
      assert.match(html, new RegExp(`<section class="libro"[^>]* data-voz="voz/${key}/#\\.mp3\\?v=\\d+"`), file);
      assert.match(html, /<button class="boton segundo escoitar" type="button" hidden>/, file);
      assert.match(html, /<p class="con-ia" hidden>Voz de Inés<\/p>/, file);
      assert.match(html, /<button class="voz" type="button" aria-pressed="false" aria-label="Voz de Inés" hidden>/, file);
      assert.doesNotMatch(html, /<audio|autoplay/, file);
      const texts = { '0a': html.match(/<title>(.*?) \|/)[1] };
      storyPages(file).forEach((page, n) => {
        if (n === 0) return;
        texts[`${n}a`] = clean(page.match(/<p class="le"[^>]*>(.*?)<\/p>/)[1]);
        const found = page.match(/<ul class="atopados">(.*?)<\/ul>/);
        if (found) [...found[1].matchAll(/<li>(.*?)<\/li>/g)].forEach(([, text], k) => { texts[`${n}c${k + 1}`] = clean(text); });
        const after = page.match(/<p class="logo"[^>]*>(.*?)<\/p>/);
        if (after) texts[`${n}b`] = clean(after[1]);
      });
      assert.deepEqual(spoken[key], texts, `${file}: the recording says what the page says`);
      const folder = path.join(ROOT, 'voz', key);
      assert.deepEqual(fs.readdirSync(folder).sort(), Object.keys(texts).map(part => `${part}.mp3`).sort(), key);
      for (const part of Object.keys(texts)) {
        const { size } = fs.statSync(path.join(folder, `${part}.mp3`));
        assert.ok(size > 5000 && size < 120000, `${key}/${part}.mp3: ${size}`);
      }
    });
  }
});

test('in the story strip the gesture button and the new sentence can never share a place', () => {
  assert.match(read('miudinos.css'), /\.boton\[hidden\] \{ display: none; \}/);
  const slot = read('libro.css').match(/^\.xesto \{([^}]+)\}/m)[1];
  assert.match(slot, /display: flex/);
  for (const file of ['libro.css', ...STORIES.map(({ name }) => `${name}.css`)]) assert.doesNotMatch(read(file), /\.xesto > \*|\.(?:facer|logo)[^{,]*\{[^}]*(?:grid-area|position: absolute)/, file);
});

test('in the third story the pieces, the holes of the box and the places in Nube share one geometry', () => {
  const pages = storyPages('conto3.html');
  // Cada peza vén cos dous sitios que ten: onde agarda e o oco no que encaixa
  const places = [...pages[6].matchAll(/<g class="solta" data-peza="(\w+)" data-x="([\d.-]+)" data-y="([\d.-]+)" data-ox="([\d.-]+)" data-oy="([\d.-]+)" style="transform:translate\(([\d.-]+)px,([\d.-]+)px\)"/g)];
  assert.deepEqual(places.map(([, name]) => name), ['bola', 'dado', 'pico']);
  for (const [, name, x, y, ox, oy, px, py] of places) {
    assert.deepEqual([px, py], [ox, oy], `${name} is already in its place without JavaScript`);
    assert.notDeepEqual([x, y], [ox, oy], name);
  }
  // O raio de Bóla é o do oco redondo de Nube; os cantos de Dado e de Pico, os dos seus
  const nube = pages[0].match(/<path d="(M[^"]+)" fill="#efcf9b"/)[1];
  assert.match(nube, /A42 42 0 \d 0 /);
  assert.ok((nube.match(/A13 13 0 0 0 /g) || []).length >= 2 && /A12 12 0 0 0 /.test(nube));
  // O pomo da tapa vese en todas as páxinas, sen que ningún texto o diga antes de tempo, e o calcetín non falta en ningunha
  STORIES[2].files.forEach(file => storyPages(file).forEach((html, i) => {
    assert.match(html, /class="calcetin/, `${file}: page ${i}`);
    assert.match(html, /class="pomo"/, `${file}: page ${i}`);
    if (i < 5) assert.doesNotMatch(html.match(/aria-label="([^"]+)"/)[1] + inner(html), /\btapa\b|\bpomo\b/i, `${file}: page ${i}`);
  }));
});

test('in the fourth story the planets go to bed in their real order and are the ones of the mobile over the bed', () => {
  const order = ['mercurio', 'venus', 'terra', 'marte', 'xupiter', 'saturno', 'urano', 'neptuno'];
  STORIES[3].files.forEach(file => {
    const pages = storyPages(file);
    // A Terra é a volta: queda para despois de Neptuno
    assert.deepEqual(pages.slice(2, 10).map(page => page.match(/data-paxina="(\w+)"/)[1]), [...order.filter(name => name !== 'terra'), 'terra'], file);
    // O móbil está á vista desde a primeira páxina, na mesma orde, e na penúltima é o que brilla
    for (const [page, kind] of [[1, 'm'], [10, 'm'], [10, 'l']]) {
      const hung = [...pages[page].matchAll(new RegExp(`class="${kind}-(\\w+)" transform="translate\\((-?[\\d.]+) `, 'g'))].map(([, name, x]) => [name, Number(x)]);
      assert.deepEqual(hung.map(([name]) => name), order, `${file}: page ${page}`);
      assert.ok(hung.every(([, x], i) => !i || x > hung[i - 1][1]), `${file}: page ${page}, from left to right`);
    }
    // E ninguén o menciona ata que se apaga a luz
    pages.forEach((page, i) => assert.doesNotMatch(page.match(/aria-label="([^"]{20,})"/)[1] + inner(page), /m[óo]bil|m[óo]vil/i, `${file}: page ${i}`));
    assert.match(pages[10], /data-despois="[^"]*m[óo][bv]il/, file);
    // A lámpada leva sempre a súa cadeíña colgando
    pages.slice(0, 11).forEach((page, i) => assert.match(page, /class="cadea"/, `${file}: page ${i}`));
  });
});

test('in the fourth story the paper gets darker page by page and the text can always be read', () => {
  const css = read('conto4.css');
  const light = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255).map(v => v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4).reduce((sum, v, i) => sum + v * [.2126, .7152, .0722][i], 0);
  const contrast = (a, b) => (Math.max(light(a), light(b)) + .05) / (Math.min(light(a), light(b)) + .05);
  const names = [...read('conto4.html').matchAll(/ data-paxina="(\w+)"/g)].map(match => match[1]).slice(2);
  const papers = names.map(name => css.match(new RegExp(`\\.c-${name}, html\\[data-noite="\\d+"\\] \\{ --papel: (#[\\da-f]{6})`))[1]);
  papers.forEach((paper, i) => assert.ok(!i || light(paper) <= light(papers[i - 1]), `${names[i]} is not brighter than ${names[i - 1]}`));
  const night = css.match(/:is\(([^)]+)\) \{ --tinta: (#[\da-f]{6})/);
  names.forEach((name, i) => assert.ok(contrast(papers[i], night[1].includes(`.c-${name}`) ? night[2] : '#17323a') >= 7, `${name}: ${papers[i]}`));
});

test('in the fifth story every machine you touch has its own sentence, in the same order, and none sounds like another word', () => {
  STORIES[4].files.forEach((file, version) => {
    const scenes = read(file).split('<article ').filter(html => html.includes('data-maquina="'));
    assert.equal(scenes.length, 2, file);
    for (const html of scenes) {
      assert.deepEqual([...html.matchAll(/data-maquina="(\d)"/g)].map(match => match[1]).sort(), ['1', '2', '3']);
      const sentences = [...html.match(/<ul class="atopados">(.*?)<\/ul>/s)[1].matchAll(/<li>(.*?)<\/li>/g)].map(match => match[1]);
      const machines = [/camión/, /grúa/, version ? /hormigonera/ : /formigoneira/];
      assert.equal(sentences.length, 3);
      sentences.forEach((sentence, i) => assert.match(sentence, machines[i], file));
    }
  });
  // «Se calló» read aloud is «se cayó»: the lorry would seem to fall
  assert.doesNotMatch(read('conto5-es.html'), /se call(?:ó|aron)/);
});
