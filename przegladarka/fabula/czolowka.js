// kto mówi kwestie w cudzysłowie
const KW = {
  '„Mam dowody. Będę na górze za dwadzieścia minut.”': 'G',
  '„Niech pan przyjdzie sam.”': 'G',
  '„Spóźnił się pan.”': 'H',
  '„Halo? Niech ktoś zapali światło.”': 'T',
  '„Napisali, że spadł. Proszę sprawdzić, czy na pewno.”': 'K',
};
let skipF = null;
async function czolowka() {
  const T = $('#title'),
    cap = $('#cap'),
    lg = $('#logo');
  T.className = 'film';
  lg.className = '';
  cap.textContent = '';
  film.black();
  snd.cine('start');
  let dead = 0;
  const end = new Promise(
    (r) =>
      (skipF = () => {
        dead = 1;
        r();
      }),
  );
  let gl = null;
  const W_ = (ms) => {
    const g = gl;
    gl = null;
    return Promise.race([Promise.all([new Promise((r) => setTimeout(r, ms * (window.FAST ? 0.02 : 1))), g]), end]);
  };
  GL.start();
  const say = async (t, c = '') => {
    if (dead) return;
    cap.className = '';
    await W_(260);
    if (dead) return;
    cap.textContent = t;
    cap.className = 'on ' + c;
    const w = KW[t] || '-';
    GL.say(w, t);
    if (GL.on) gl = GL.done();
  };
  const hide = () => {
    cap.className = '';
  };
  const S = [
    async () => {
      await film.show('miasto', 14.4, (s, p, e) => ({
        zoom: 1.03 + 0.18 * e,
        x: -0.06 * e,
        y: 0.01 - 0.045 * e,
        px: 0.57 - 0.07 * e,
        dx: -0.02 + 0.05 * e,
        rain: 0.9,
        k: fin(s, 1.6) * fin(14.2 - s, 0.6) * lampa(s),
      }));
      await W_(1500);
      await say('W tym mieście nikt nie musi umierać na dobre.');
      await W_(3600);
      hide();
      await W_(350);
      await say('Tak przynajmniej piszą na plakatach.');
      await W_(2900);
      hide();
      await W_(350);
      await say('Trzeba tylko mieć na to pieniądze.');
      await W_(2800);
      hide();
      await W_(500);
    },
    async () => {
      await film.show('tuby', 18.6, (s, p, e) => ({
        zoom: 1.02 + 0.24 * e,
        x: -0.004 * e,
        y: -0.01 * e,
        px: 0.497,
        dx: 0.024 - 0.05 * e,
        k: fin(s, 1) * fin(18.4 - s, 0.6) * (1 - 0.05 * Math.max(0, Math.sin(s * 1.7))),
      }));
      if (!dead) snd.cine('tuby');
      await W_(1100);
      await say('Firma Pamięć robi kopie zmarłych. Ludzie mówią na nie echa.');
      await W_(4300);
      hide();
      await W_(300);
      await say('Echo ma twarz, głos i wspomnienia tego, kto umarł.');
      await W_(3900);
      hide();
      await W_(300);
      await say('Ale według prawa nie jest człowiekiem. Nikt nie musi go słuchać.');
      await W_(4400);
      hide();
      await W_(500);
    },
    async () => {
      film.black();
      if (!dead) snd.cine('thunder');
      await W_(500);
      await say('17 stycznia, siedem lat temu', 'big');
      await W_(2500);
      hide();
      await W_(400);
    },
    async () => {
      await film.show('budka', 8.6, (s, p, e) => ({
        zoom: 1.04 + 0.24 * e,
        x: 0.045 * e,
        y: -0.05 * e,
        px: 0.55,
        dx: -0.022 + 0.05 * e,
        rain: 1,
        k: fin(s, 0.9) * fin(8.6 - s, 0.5) * lampa(s),
        flash: 0.9 * blysk(s - 6.4 > 0 ? s - 6.4 : 9),
      }));
      if (!dead) snd.cine('dial');
      await W_(1400);
      await say('„Mam dowody. Będę na górze za dwadzieścia minut.”');
      await W_(3100);
      await say('„Niech pan przyjdzie sam.”');
      await W_(1500);
      if (!dead) snd.cine('thunder');
      await W_(1700);
      hide();
    },
    async () => {
      await film.show('klatka', 9.6, (s, p, e) => ({
        zoom: 1.06 + 0.16 * e,
        x: 0.05 * e,
        y: -0.05 * e,
        px: 0.45 + 0.19 * clamp((s - 1) / 3, 0, 1),
        dx: 0.03 - 0.06 * e,
        mx: s > 5.4 ? 1 : s > 5.1 && s < 5.22 ? 0.8 : 0,
        k: fin(s, 0.6) * fin(9.2 - s, 0.25),
      }));
      for (let i = 0; i < 5 && !dead; i++) {
        snd.step('schody');
        await W_(i == 3 ? 250 : 620);
        if (i == 3 && !dead) snd.cine('creak');
      }
      await say('„Spóźnił się pan.”');
      await W_(1700);
      if (!dead) snd.power();
      hide();
      await W_(900);
      await say('„Halo? Niech ktoś zapali światło.”');
      await W_(2200);
      hide();
      await W_(300);
    },
    async () => {
      film.black();
      if (!dead) snd.cine('creak');
      await W_(420);
      if (!dead) snd.thud();
      await W_(1700);
    },
    async () => {
      await film.show('kreda', 13.6, (s, p, e) => ({
        zoom: 1.38 - 0.34 * e,
        y: 0.05 - 0.05 * e,
        px: 0.47,
        dy: 0.02 - 0.04 * e,
        k: 0.9 * fin(s, 0.08) * fin(13.4 - s, 0.5),
        flash: 1.3 * blysk(s) + 0.9 * blysk(s > 4.6 ? s - 4.6 : 9) + 0.9 * blysk(s > 9 ? s - 9 : 9),
      }));
      if (!dead) {
        snd.cine('photo');
        snd.cine('sprawa');
      }
      await W_(700);
      await say('Sprawa numer 114. Upadek ze schodów, awaria światła.', 'type');
      await W_(3500);
      if (!dead) snd.cine('photo');
      await W_(200);
      await say('Nazwisko ofiary ktoś zamalował tuszem.', 'type');
      await W_(3400);
      hide();
      await W_(250);
      if (!dead) snd.cine('photo');
      await say('Świadków nie było. Sprawę zamknięto.', 'type');
      await W_(3400);
      hide();
      await W_(400);
    },
    async () => {
      film.black();
      await W_(200);
      await say('Dziś', 'big');
      await W_(1500);
      hide();
      await W_(300);
    },
    async () => {
      await film.show('biuro', 17.4, (s, p, e) => ({
        zoom: 1.02 + 0.24 * e,
        x: 0.0,
        y: -0.06 * e,
        px: 0.5,
        dx: -0.03 + 0.06 * e,
        k: fin(s, 1.1) * fin(17.2 - s, 0.5) * lampa(s),
      }));
      if (!dead) snd.cine('dzis');
      await W_(1000);
      await say('Jestem prywatnym detektywem. Szukam odpowiedzi, za które ktoś zapłaci.');
      await W_(4300);
      hide();
      await W_(300);
      await say('Przez siedem lat o sprawę 114 nie zapytał nikt.');
      await W_(3300);
      hide();
      if (!dead) snd.ring();
      await W_(1300);
      if (!dead) snd.ring();
      await W_(500);
      await say('„Napisali, że spadł. Proszę sprawdzić, czy na pewno.”');
      await W_(3700);
      hide();
      await W_(400);
    },
    async () => {
      await film.show('twarz', 10.5, (s, p, e) => ({
        zoom: 1.07 - 0.06 * e,
        x: 0,
        px: 0.3,
        dx: 0.02 - 0.03 * e,
        mx: s < 1.5 ? 0 : clamp((s - 1.5) * 5, 0, 1) * (0.9 + 0.1 * Math.sin(s * 23) * Math.sin(s * 7)),
        k: fin(s, 0.8),
        rain: 0,
      }));
      await W_(1350);
      if (!dead) snd.cine('lighter');
      await W_(1100);
      if (dead) return;
      lg.className = 'on';
      for (let i = 0; i < 7 && !dead; i++) {
        await W_(i == 6 ? 520 : 210);
        if (dead) break;
        lg.className = 'on s' + (i + 1);
        i < 6 ? snd.step('schody') : (snd.cine('creak'), setTimeout(() => snd.cine('sting'), 240));
      }
      await W_(4200);
    },
  ];
  await film.ready;
  for (const f of S) {
    if (dead) break;
    await f();
  }
  skipF = null;
  hide();
  GL.stop();
  snd.cine('end');
  await menu();
}
