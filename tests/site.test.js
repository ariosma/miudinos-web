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
  ['conto.html', 'conto-es.html']
];
const STORY = ['conto.html', 'conto-es.html'];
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

test('all pages share one style sheet and script, only the story adds its own, without the Christmas campaign', () => {
  for (const file of ALL_PAGES) {
    const html = read(file);
    assert.deepEqual([...html.matchAll(/<link rel="stylesheet" href="(?!https:)([^"?]+)/g)].map(match => match[1]), STORY.includes(file) ? ['miudinos.css', 'conto.css'] : ['miudinos.css'], file);
    assert.deepEqual([...html.matchAll(/<script src="([^"?]+)/g)].map(match => match[1]), STORY.includes(file) ? ['conto.js', 'miudinos.js'] : ['miudinos.js'], file);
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

const STORY_TITLE = ['A caixa que petou na porta de Miudiños', 'La caja que llamó a la puerta de Miudiños'];
// Páxina a páxina: texto, xesto e texto de despois
const STORY_PAGES = [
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
];
const inner = html => html.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const storyPages = file => read(file).match(/<article class="paxina[\s\S]*?<\/article>/g);

test('the story tells the same pages, gestures and texts in both languages', () => {
  const [gl, es] = STORY.map(storyPages);
  assert.equal(gl.length, 10);
  assert.equal(es.length, gl.length);
  const steps = pages => pages.map(page => Number(page.match(/data-pasos="(\d+)"/)?.[1] || 0));
  assert.deepEqual(steps(gl), [0, 1, 3, 3, 4, 1, 6, 4, 1, 0]);
  assert.deepEqual(steps(es), steps(gl));
  STORY.forEach((file, version) => {
    const pages = [gl, es][version];
    assert.equal(inner(pages[0].match(/<h1[\s\S]*?<\/h1>/)[0]), STORY_TITLE[version]);
    assert.ok(pages[0].includes(version ? 'Un cuento para leer juntos. Los ruidos los hacéis vosotros.' : 'Un conto para ler xuntos. Os ruídos facédelos vós.'), file);
    STORY_PAGES.forEach((texts, i) => {
      const page = pages[i + 1];
      for (const text of texts[version]) assert.ok(page.includes(`>${text}<`), `${file} p${i + 1}: ${text}`);
      assert.equal((page.match(/<button class="boton facer"/g) || []).length, steps(pages)[i + 1] ? 1 : 0, `${file} p${i + 1}`);
    });
    assert.ok(read(file).includes(version ? 'Para leer en el regazo o en el suelo. No hace falta tocarlo todo: también podéis pasar las páginas y contarlo a vuestra manera.' : 'Para ler no colo ou no chan. Non fai falta tocar todo: tamén podedes pasar as páxinas e contalo ao voso xeito.'), file);
  });
});

test('the story names itself with its full title and is linked from the home page, the space and every footer', () => {
  STORY.forEach((file, version) => {
    const html = read(file), title = STORY_TITLE[version];
    assert.ok(html.match(/<title>([^<]+)/)[1].startsWith(title), file);
    assert.ok(html.match(/<meta property="og:title" content="([^"]+)/)[1].startsWith(title), file);
    assert.ok(html.match(/<meta name="description" content="([^"]+)/)[1].startsWith(title), file);
    assert.ok(inner(read(PAGES[0][version])).includes(`${version ? 'Leer el cuento' : 'Ler o conto'}: ${title}`), PAGES[0][version]);
    assert.ok(inner(read(PAGES[1][version])).includes(`${version ? 'Leer uno ahora' : 'Ler un agora'}: ${title}`), PAGES[1][version]);
    for (const pair of PAGES) {
      if (pair === PAGES.at(-1)) continue;
      assert.ok(read(pair[version]).match(/<div class="pe">[\s\S]*?<\/footer>/)[0].includes(`<a href="${file}">${version ? 'Un cuento' : 'Un conto'}</a>`), pair[version]);
    }
    assert.doesNotMatch(html.match(/<nav class="menu"[\s\S]*?<\/nav>/)[0], /conto(?:-es)?\.html"(?! lang)/, `${file}: the main menu stays the same`);
  });
});

test('every story scene is described, framed and readable without JavaScript', () => {
  for (const file of STORY) {
    for (const page of storyPages(file)) {
      assert.match(page, /role="img" aria-label="[^"]{20,}"/, file);
      assert.match(page, /data-accion="[\d. ]+"/, file);
      assert.doesNotMatch(page.replace(/<button[^>]*>/g, ''), / hidden[ >]/, `${file}: texts are visible until conto.js runs`);
    }
    assert.match(read(file), /<div class="paxinas" aria-live="polite">/, file);
  }
  const js = read('conto.js');
  assert.doesNotMatch(js, /https?:\/\/|fetch\(|XMLHttpRequest|\bimport\b/);
});

test('in the story strip the gesture button and the new sentence can never share a place', () => {
  assert.match(read('miudinos.css'), /\.boton\[hidden\] \{ display: none; \}/);
  const css = read('conto.css');
  const slot = css.match(/^\.xesto \{([^}]+)\}/m)[1];
  assert.match(slot, /display: flex/);
  assert.doesNotMatch(css, /\.xesto > \*|\.(?:facer|logo)[^{,]*\{[^}]*(?:grid-area|position: absolute)/);
});
