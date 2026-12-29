/* Miudiños: solicitudes por WhatsApp; sen pagos nin reservas automáticas. */
'use strict';

const PHONE = '34665369101';
const EMAIL = 'contacto@xn--miudios-8za.gal';
const ACTIVITIES = [
  {
    id: 'bebeteca', emoji: '🪁', name: 'Bebeteca',
    tagline: 'Primeros descubrimientos con una persona adulta',
    desc: 'Por las mañanas, los bebés de 0 a 3 años exploran materiales, texturas y movimiento a su ritmo, siempre acompañados por una persona adulta. Un momento de calma para compartir y relajarse juntos.',
    minAge: 0, maxAge: 3, ages: '0–3 años · con un acompañante',
    duration: '10:00–13:00', price: 7, priceUnit: 'bebé y acompañante',
    features: ['Una persona adulta acompaña al bebé', 'Juego sensorial y movimiento', 'Horario de 10:00 a 13:00'],
    days: [1, 2, 3, 4, 5], slots: ['10:00']
  },
  {
    id: 'talleres', emoji: '🎨', name: 'Tardes de juego y talleres',
    tagline: 'La tarde completa para jugar y crear',
    desc: 'De 16:30 a 20:00 combinamos juego libre con propuestas de arte y experimentación para peques de 3 a 8 años. Consulta qué propuesta toca cada semana.',
    minAge: 3, maxAge: 8, ages: '3–8 años',
    duration: '16:30–20:00 · tarde completa', price: 15, priceUnit: 'peque y tarde',
    features: ['Juego libre y talleres', 'Tarde completa de 16:30 a 20:00', 'Materiales incluidos'],
    days: [1, 2, 3, 4, 5], slots: ['16:30'], featured: true
  },
  {
    id: 'talleres-hora', emoji: '⏱️', name: 'Hora suelta de tarde',
    tagline: 'Una hora de juego y talleres',
    desc: 'Si prefieres una visita más corta, reserva una hora por la tarde para peques de 3 a 8 años. Indica la hora de llegada en la solicitud.',
    minAge: 3, maxAge: 8, ages: '3–8 años',
    duration: '1 hora · entre 16:30 y 20:00', price: 8, priceUnit: 'peque y hora',
    features: ['Juego y talleres', 'Una hora entre 16:30 y 20:00', 'Materiales incluidos'],
    days: [1, 2, 3, 4, 5], slots: ['16:30', '17:00', '17:30', '18:00', '18:30', '19:00']
  },
  {
    id: 'campamentos', emoji: '🏕️', name: 'Campamentos',
    tagline: 'Mañanas de vacaciones para explorar',
    desc: 'Propuesta de mañanas durante las vacaciones. Pregunta por las fechas, el programa y las plazas disponibles.',
    minAge: 3, maxAge: 8, ages: '3–8 años',
    duration: '5 mañanas · 9:30–14:00', price: null, priceUnit: 'peque y semana',
    features: ['Cinco mañanas laborables', 'Horario propuesto: 9:30–14:00', 'Fechas por confirmar'],
    days: [1, 2, 3, 4, 5], slots: ['09:30']
  },
  {
    id: 'cumpleanos', emoji: '🎂', name: 'Cumpleaños de los viernes',
    tagline: 'Una celebración a su manera',
    desc: 'Celebraciones para peques, solo los viernes. Cuéntanos cuántos vendréis y prepararemos un presupuesto personalizado.',
    minAge: 0, maxAge: null, ages: '',
    duration: 'Viernes · horario por acordar', price: null, priceUnit: '',
    features: ['Solo los viernes', 'Propuesta según el grupo', 'Presupuesto antes de confirmar'],
    days: [5], slots: ['16:30'], maxChildren: 20
  }
];
const VOUCHERS = [
  { sessions: 5 },
  { sessions: 10 },
  { sessions: 20 }
];
const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
const booking = {
  activity: null, date: '', slot: '', children: 1, ages: [null],
  childName: '', name: '', phone: '', notes: ''
};
let currentStep = 1;

function toast(message) {
  const el = $('#toast');
  el.textContent = message;
  el.classList.add('is-visible');
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => el.classList.remove('is-visible'), 3000);
}

function activity() {
  return ACTIVITIES.find(item => item.id === booking.activity);
}

function euros(value) {
  return value.toLocaleString('es-ES', { style: 'currency', currency: 'EUR' });
}

function whatsappUrl(message) {
  return `https://wa.me/${PHONE}?text=${encodeURIComponent(message)}`;
}

function emailUrl(message) {
  return `mailto:${EMAIL}?subject=${encodeURIComponent('Consulta a Miudiños')}&body=${encodeURIComponent(message)}`;
}

function openWhatsapp(message) {
  window.location.href = whatsappUrl(message);
}

function makeButton(label, className, handler) {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = className;
  button.textContent = label;
  button.addEventListener('click', handler);
  return button;
}

function renderActivities() {
  const grid = $('#activitiesGrid');
  grid.replaceChildren();
  for (const item of ACTIVITIES) {
    const card = document.createElement('article');
    card.className = 'activity-card';
    const body = document.createElement('div');
    body.className = 'activity-body';
    const icon = document.createElement('div');
    icon.className = 'activity-emoji';
    icon.textContent = item.emoji;
    const heading = document.createElement('h3');
    heading.textContent = item.name;
    const meta = document.createElement('p');
    meta.className = 'activity-meta';
    meta.textContent = [item.ages, item.duration].filter(Boolean).join(' · ');
    const desc = document.createElement('p');
    desc.textContent = item.desc;
    const price = document.createElement('p');
    price.className = 'activity-price';
    price.textContent = item.price === null ? 'Precio por consultar' : `${euros(item.price)} / ${item.priceUnit}`;
    body.append(heading, meta, desc, price, makeButton('Solicitar plaza', 'btn btn-ghost btn-sm', () => startBooking(item.id)));
    card.append(icon, body);
    grid.append(card);
  }
}

function renderPricing() {
  const grid = $('#pricingGrid');
  grid.replaceChildren();
  for (const item of ACTIVITIES) {
    const card = document.createElement('div');
    card.className = `price-card${item.featured ? ' featured' : ''}`;
    const heading = document.createElement('h3');
    heading.textContent = `${item.emoji} ${item.name}`;
    const price = document.createElement('p');
    price.className = 'price-amount';
    price.textContent = item.price === null ? 'Por consultar' : euros(item.price);
    const unit = document.createElement('p');
    unit.className = 'activity-meta';
    unit.textContent = item.price === null ? 'Presupuesto según el grupo' : `Por ${item.priceUnit} · ${item.duration}`;
    const features = document.createElement('ul');
    for (const feature of item.features) {
      const li = document.createElement('li');
      li.textContent = feature;
      features.append(li);
    }
    card.append(heading, price, unit, features, makeButton('Solicitar plaza', 'btn btn-ghost', () => startBooking(item.id)));
    grid.append(card);
  }
}

function renderVouchers() {
  const grid = $('#voucherGrid');
  grid.replaceChildren();
  for (const voucher of VOUCHERS) {
    const card = document.createElement('div');
    card.className = 'voucher-card';
    const heading = document.createElement('h3');
    heading.textContent = `🎟️ Bono de ${voucher.sessions} tardes`;
    const price = document.createElement('p');
    price.className = 'voucher-sessions';
    price.textContent = 'Precio por consultar';
    const info = document.createElement('p');
    info.textContent = 'Para tardes completas de juego y talleres (16:30–20:00). Consulta el precio, la disponibilidad y las condiciones con el espacio.';
    const link = document.createElement('a');
    link.className = 'btn btn-ghost';
    link.href = whatsappUrl(`Hola, me gustaría consultar el bono de ${voucher.sessions} tardes completas de juego y talleres. ¿Podríais decirme el precio y las condiciones?`);
    link.target = '_blank';
    link.rel = 'noopener';
    link.textContent = 'Consultar bono';
    card.append(heading, price, info, link);
    grid.append(card);
  }
}

function renderActivityPicker() {
  const picker = $('#activityPicker');
  picker.replaceChildren();
  for (const item of ACTIVITIES) {
    const button = makeButton([`${item.emoji} ${item.name}`, item.ages, item.price === null ? 'Por consultar' : euros(item.price)].filter(Boolean).join(' · '), 'pick-card', () => selectActivity(item.id));
    button.dataset.activity = item.id;
    button.setAttribute('aria-pressed', 'false');
    picker.append(button);
  }
}

function startBooking(id) {
  selectActivity(id);
  if (currentStep !== 1) goToStep(1);
  $('#reservas').scrollIntoView({ behavior: 'smooth' });
}

function selectActivity(id) {
  if (!ACTIVITIES.some(item => item.id === id)) return;
  booking.activity = id;
  booking.slot = '';
  booking.children = Math.min(booking.children, activity().maxChildren ?? 10);
  booking.ages = Array.from({ length: booking.children }, () => null);
  $$('#activityPicker .pick-card').forEach(button => {
    const selected = button.dataset.activity === id;
    button.classList.toggle('is-selected', selected);
    button.setAttribute('aria-pressed', String(selected));
  });
  $('#ageHint').textContent = `${activity().ages}`;
  $('#err-activity').hidden = true;
  renderAgesInputs();
  updateCounter();
  renderSlots();
}

function toISODate(date) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`;
}

function validDate(value) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const parsed = new Date(`${value}T12:00:00`);
  return !Number.isNaN(parsed.getTime()) && toISODate(parsed) === value &&
    value >= toISODate(new Date()) && value >= $('#bkDate').min && value <= $('#bkDate').max;
}

function slotsForDate(value) {
  if (!activity() || !validDate(value)) return [];
  const day = new Date(`${value}T12:00:00`).getDay();
  if (!activity().days.includes(day)) return [];
  return activity().slots;
}

function renderSlots() {
  const picker = $('#slotPicker');
  booking.slot = '';
  picker.replaceChildren();
  const value = $('#bkDate').value;
  const slots = slotsForDate(value);
  if (!slots.length) {
    const hint = document.createElement('p');
    hint.className = 'hint';
    hint.textContent = value && activity() ? 'Solo abrimos de lunes a viernes. Para cumpleaños, elige un viernes.' : 'Elige actividad y fecha para ver los horarios propuestos.';
    picker.append(hint);
    return;
  }
  for (const time of slots) {
    const button = makeButton(time, 'slot', () => {
      booking.slot = time;
      $$('#slotPicker .slot').forEach(slot => slot.classList.toggle('is-selected', slot === button));
      $('#err-slot').hidden = true;
    });
    button.dataset.slot = time;
    picker.append(button);
  }
}

function renderAgesInputs() {
  $('#childrenAges').hidden = activity()?.id === 'cumpleanos';
  $('#childrenAges').style.display = activity()?.id === 'cumpleanos' ? 'none' : '';
  const row = $('#agesRow');
  row.replaceChildren();
  if (activity()?.id === 'cumpleanos') return;
  for (let index = 0; index < booking.children; index++) {
    const field = document.createElement('span');
    field.className = 'age-field';
    const label = document.createElement('label');
    label.htmlFor = `age-${index}`;
    label.textContent = `Peque ${index + 1}`;
    const input = document.createElement('input');
    input.type = 'number';
    input.id = label.htmlFor;
    input.min = activity()?.minAge ?? 0;
    input.max = activity()?.maxAge ?? 8;
    input.inputMode = 'numeric';
    input.value = booking.ages[index] ?? '';
    input.addEventListener('input', () => {
      booking.ages[index] = input.value === '' ? null : Number(input.value);
      input.classList.remove('is-invalid');
      $('#err-ages').hidden = true;
    });
    field.append(label, input);
    row.append(field);
  }
}

function updateCounter() {
  $('#bkChildren').value = booking.children;
  const max = activity()?.maxChildren ?? 10;
  $('#bkChildren').max = max;
  $$('.counter-btn').forEach(button => {
    button.disabled = Number(button.dataset.dir) < 0 ? booking.children <= 1 : booking.children >= max;
  });
}

function setError(input, message, invalid) {
  input?.classList.toggle('is-invalid', invalid);
  message.hidden = !invalid;
  return !invalid;
}

function validateStep(step) {
  if (step === 1) return setError(null, $('#err-activity'), !activity());
  if (step === 2) {
    const date = $('#bkDate').value;
    const valid = slotsForDate(date).length > 0;
    let ok = setError($('#bkDate'), $('#err-date'), !valid);
    ok = setError(null, $('#err-slot'), !booking.slot || !slotsForDate(date).includes(booking.slot)) && ok;
    const childName = $('#bkChildName').value.trim();
    ok = setError($('#bkChildName'), $('#err-childname'), childName.length < 2 || childName.length > 80) && ok;
    const ageValid = activity().id === 'cumpleanos' || booking.ages.length === booking.children &&
      booking.ages.every(age => Number.isInteger(age) && age >= activity().minAge && age <= activity().maxAge);
    $$('#agesRow input').forEach(input => {
      const age = booking.ages[Number(input.id.slice(4))];
      input.classList.toggle('is-invalid', !Number.isInteger(age) || age < activity().minAge || age > activity().maxAge);
    });
    ok = setError(null, $('#err-ages'), !ageValid) && ok;
    if (ok) {
      booking.date = date;
      booking.childName = childName;
    }
    return ok;
  }
  if (step === 3) {
    const name = $('#bkName').value.trim();
    const phone = $('#bkPhone').value.replace(/[\s-]/g, '');
    let ok = setError($('#bkName'), $('#err-name'), name.length < 3 || name.length > 100);
    ok = setError($('#bkPhone'), $('#err-phone'), !/^\+?\d{9,15}$/.test(phone)) && ok;
    if (ok) {
      booking.name = name;
      booking.phone = phone;
      booking.notes = $('#bkNotes').value.trim().slice(0, 300);
    }
    return ok;
  }
  return true;
}

function summaryLine(container, label, value) {
  const line = document.createElement('div');
  line.className = 'summary-line';
  const title = document.createElement('span');
  title.textContent = label;
  const detail = document.createElement('span');
  detail.textContent = value;
  line.append(title, detail);
  container.append(line);
}

function agesText() {
  return booking.ages.map(age => `${age} ${age === 1 ? 'año' : 'años'}`).join(', ');
}

function bookingTime() {
  if (activity().id === 'bebeteca') return '10:00–13:00';
  if (activity().id === 'campamentos') return '09:30–14:00';
  if (activity().id === 'talleres') return '16:30–20:00';
  if (activity().id !== 'talleres-hora') return booking.slot;
  const [hours, minutes] = booking.slot.split(':').map(Number);
  const end = `${String(hours + 1).padStart(2, '0')}:${String(minutes).padStart(2, '0')}`;
  return `${booking.slot}–${end}`;
}

function renderSummary() {
  const box = $('#bookingSummary');
  box.replaceChildren();
  const heading = document.createElement('h3');
  heading.textContent = 'Revisa tu solicitud';
  box.append(heading);
  summaryLine(box, 'Actividad', activity().name);
  summaryLine(box, 'Fecha', new Date(`${booking.date}T12:00:00`).toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' }));
  summaryLine(box, 'Horario propuesto', bookingTime());
  summaryLine(box, 'Peques', `${booking.childName}${booking.children > 1 ? ` y ${booking.children - 1} más` : ''}${activity().id === 'cumpleanos' ? '' : ` (${agesText()})`}`);
  summaryLine(box, 'Contacto', `${booking.name} · ${booking.phone}`);
  if (activity().price !== null) {
    summaryLine(box, 'Precio orientativo', `${euros(activity().price)} / ${activity().priceUnit}`);
  } else {
    summaryLine(box, 'Precio', 'Presupuesto por consultar');
  }
}

function goToStep(step) {
  currentStep = step;
  $$('.bstep').forEach(fieldset => fieldset.classList.toggle('is-active', Number(fieldset.dataset.step) === step));
  $$('#stepper .step').forEach(item => {
    const index = Number(item.dataset.step);
    item.classList.toggle('is-active', index === step);
    item.classList.toggle('is-done', index < step);
  });
  $('#btnPrev').disabled = step === 1;
  $('#btnNext').textContent = step === 4 ? 'Abrir WhatsApp →' : 'Continuar →';
  if (step === 4) renderSummary();
  $('.booking-shell').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function sendRequest() {
  const lines = [
    'Hola, me gustaría solicitar una plaza en Miudiños (pendiente de vuestra confirmación):',
    `Actividad: ${activity().name}`,
    `Fecha: ${booking.date}`,
    `Horario propuesto: ${bookingTime()}`,
    `Peques: ${booking.children}${activity().id === 'cumpleanos' ? '' : `; edades: ${agesText()}`}`,
    `Nombre del peque: ${booking.childName}`,
    `Contacto: ${booking.name} · ${booking.phone}`,
    ...(activity().price === null ? [] : [`Precio orientativo: ${euros(activity().price)} / ${activity().priceUnit}`]),
    ...(booking.notes ? [`Comentario: ${booking.notes}`] : [])
  ];
  openWhatsapp(lines.join('\n'));
}

function bindNav() {
  const toggle = $('#navToggle');
  const nav = $('#mainNav');
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Cerrar el menú' : 'Abrir el menú');
  });
  $$('#mainNav a').forEach(link => link.addEventListener('click', () => {
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
  }));
}

function bindContactForm() {
  function contactMessage() {
    const name = $('#ctName').value.trim();
    const message = $('#ctMsg').value.trim();
    if (name.length < 2 || name.length > 100 || message.length < 5 || message.length > 1000) {
      toast('Revisa tu nombre y el mensaje antes de continuar.');
      return null;
    }
    return `Hola, soy ${name}.\n\n${message}`;
  }
  $('#contactForm').addEventListener('submit', event => {
    event.preventDefault();
    const message = contactMessage();
    if (message) openWhatsapp(message);
  });
  $('#contactEmail').addEventListener('click', () => {
    const message = contactMessage();
    if (message) {
      window.location.href = emailUrl(message);
    }
  });
}

function bindGallery() {
  const modal = $('#lightbox');
  const image = $('#lightboxImg');
  const caption = $('#lightboxCaption');
  let previousFocus;
  function close() {
    modal.hidden = true;
    document.body.style.overflow = '';
    previousFocus?.focus();
  }
  for (const item of $$('#galleryGrid .gallery-item')) {
    function open() {
      previousFocus = document.activeElement;
      const photo = $('img', item);
      image.src = photo.src;
      image.alt = photo.alt;
      caption.textContent = $('figcaption', item).textContent;
      modal.hidden = false;
      document.body.style.overflow = 'hidden';
      $('#lightboxClose').focus();
    }
    item.addEventListener('click', open);
    item.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        open();
      }
    });
  }
  $('#lightboxClose').addEventListener('click', close);
  modal.addEventListener('click', event => { if (event.target === modal) close(); });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !modal.hidden) close();
    if (event.key === 'Tab' && !modal.hidden) {
      event.preventDefault();
      $('#lightboxClose').focus();
    }
  });
}

function init() {
  try {
    localStorage.removeItem('miudinos_bookings');
    localStorage.removeItem('miudinos_vouchers');
  } catch (error) {
    console.warn('No fue posible limpiar la caché de las reservas de la versión anterior.', error);
  }
  renderActivities();
  renderPricing();
  renderVouchers();
  renderActivityPicker();
  renderAgesInputs();
  updateCounter();
  bindNav();
  bindContactForm();
  bindGallery();
  const date = $('#bkDate');
  const max = new Date();
  max.setDate(max.getDate() + 90);
  date.min = toISODate(new Date());
  date.max = toISODate(max);
  date.addEventListener('change', () => {
    $('#err-date').hidden = true;
    renderSlots();
  });
  renderSlots();
  $$('.counter-btn').forEach(button => button.addEventListener('click', () => {
    const next = booking.children + Number(button.dataset.dir);
    if (next < 1 || next > (activity()?.maxChildren ?? 10)) return;
    booking.children = next;
    booking.ages = Array.from({ length: next }, (_, index) => booking.ages[index] ?? null);
    renderAgesInputs();
    updateCounter();
  }));
  $('#btnNext').addEventListener('click', () => {
    if (!validateStep(currentStep)) {
      toast('Revisa los campos marcados.');
      return;
    }
    if (currentStep === 4) sendRequest();
    else goToStep(currentStep + 1);
  });
  $('#btnPrev').addEventListener('click', () => {
    if (currentStep > 1) goToStep(currentStep - 1);
  });
  $('#bookingForm').addEventListener('keydown', event => {
    if (event.key === 'Enter' && event.target.tagName !== 'TEXTAREA') {
      event.preventDefault();
      $('#btnNext').click();
    }
  });
}

document.addEventListener('DOMContentLoaded', init);
