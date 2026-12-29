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
  ['conto.html', 'conto-es.html'],
  ['index.html', 'es.html'],
  ['espazo.html', 'espazo-es.html'],
  ['actividades.html', 'actividades-es.html'],
  ['tarifas.html', 'tarifas-es.html'],
  ['contacto.html', 'contacto-es.html'],
  ['aniversarios-cee.html', 'cumpleanos-infantiles-cee.html'],
  ['obradoiros-infantis-cee.html', 'talleres-infantiles-cee.html'],
  ['campamentos-infantis-cee.html', 'campamentos-infantiles-cee.html']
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

test('all pages load the shared assets and only the story loads its own assets, without the Christmas campaign', () => {
  for (const file of ALL_PAGES) {
    const html = read(file);
    assert.deepEqual([...html.matchAll(/<link rel="stylesheet" href="(?!https:)([^"?]+)/g)].map(match => match[1]), file.startsWith('conto') ? ['miudinos.css', 'conto.css'] : ['miudinos.css'], file);
    assert.deepEqual([...html.matchAll(/<script src="([^"?]+)/g)].map(match => match[1]), file.startsWith('conto') ? ['conto.js', 'miudinos.js'] : ['miudinos.js'], file);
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
