async function menu() {
  const T = $('#title'),
    sv = load();
  skipF = null;
  $('#cap').className = '';
  $('#logo').className = 'on s7 st';
  T.className = 'menu';
  await film.show(
    'biuro',
    9,
    (s, p, e) => ({
      zoom: 1.05 + 0.05 * Math.sin(s * 0.11),
      x: -0.02,
      px: 0.56,
      dx: 0.014 * Math.sin(s * 0.23),
      dy: 0.006 * Math.sin(s * 0.31),
      k: fin(s, 1.2) * lampa(s),
    }),
    1,
  );
  const c = $('#cont');
  c.style.display = sv ? '' : 'none';
  if (sv) c.querySelector('small').textContent = ROOMS[sv.room]?.n || '';
  $('#mE small').textContent = `${ends().length} z ${Object.keys(END).length}`;
  $('#mS small').textContent = muted ? 'wyłączony' : 'włączony';
  (sv ? c : $('#start')).focus({ preventScroll: true });
  $('#mG small').textContent = GL.on ? 'włączone' : 'wyłączone';
}
let muted = false;
const bezZapisu = () => {
  const b = $('#start');
  if (!b) return;
  b.firstChild.textContent = 'Nowe śledztwo';
  b.classList.remove('ask');
};
const karta = (t, h) => {
  const s = $('#mk');
  s.querySelector('h2').textContent = t;
  s.querySelector('.body').innerHTML = h;
  s.classList.add('on');
  snd.paper();
};
$('#mk [data-m]').onclick = () => {
  $('#mk').classList.remove('on');
  snd.click();
};
$('#mE').onclick = () => {
  const e = ends();
  karta(
    'Zakończenia',
    `<div class="note">${Object.entries(END)
      .map(([k, v], i) => `<p class="${e.includes(k) ? '' : 'sm'}">${i + 1}. ${e.includes(k) ? v[0] : 'jeszcze nieodkryte'}</p>`)
      .join('')}</div>`,
  );
};
$('#mH').onclick = () =>
  karta(
    'Jak grać',
    `<div class="note"><div><b>Chodzenie</b><p>Kliknij albo dotknij miejsca, do którego detektyw ma podejść. Możesz też przytrzymać, a będzie szedł za kursorem. Na klawiaturze działają strzałki i WASD.</p></div><div><b>Przedmioty i ludzie</b><p>Kropki pokazują, co można obejrzeć i z kim porozmawiać. Wystarczy w nie kliknąć.</p></div><div><b>Latarka</b><p>Świeci tam, gdzie patrzy detektyw. Podejdź z nią do ciemnych miejsc, a znajdziesz ukryte ślady. Klawisz F włącza ją i wyłącza.</p></div><div><b>Tablica</b><p>Wybierz dwa dowody, które do siebie pasują albo sobie przeczą, i naciśnij „Połącz”. Tak powstają wnioski.</p></div><div><b>Rozmowy</b><p>Dopytuj, a kiedy ktoś kłamie, pokaż mu dowód. Każdy zły dowód skraca papierosa. Kiedy się wypali, rozmowa się kończy.</p></div><div><b>Kamera</b><p>Przeciągnij, żeby się rozejrzeć. Kółko myszy albo dwa palce przybliżają obraz. Gra zapisuje się sama.</p></div></div>`,
  );
$('#mF').onclick = () => {
  snd.click();
  czolowka();
};
$('#mS').onclick = () => {
  muted = snd.mute();
  $('#bS').classList.toggle('off', muted);
  $('#mS small').textContent = muted ? 'wyłączony' : 'włączony';
};
$('#title').addEventListener('click', (e) => {
  if ($('#title').className == 'gate') {
    snd.init();
    czolowka();
  } else if (e.target.id == 'skip') {
    snd.click();
    skipF?.();
  }
});
addEventListener('keydown', (e) => {
  const T = $('#title');
  if (!T) return;
  if ($('#mk').classList.contains('on')) {
    if (e.key == 'Escape') $('#mk [data-m]').click();
    return;
  }
  if (T.className == 'gate' && (e.key == 'Enter' || e.key == ' ') && document.activeElement?.id != 'gG') {
    e.preventDefault();
    T.click();
  } else if (T.className == 'film' && (e.key == 'Escape' || e.key == ' ' || e.key == 'Enter')) {
    e.preventDefault();
    skipF?.();
  } else if (T.className == 'menu' && (e.key == 'ArrowDown' || e.key == 'ArrowUp')) {
    const L = [...document.querySelectorAll('#menu button')].filter((b) => b.style.display != 'none'),
      i = L.indexOf(document.activeElement);
    L[(i + (e.key == 'ArrowDown' ? 1 : -1) + L.length) % L.length].focus();
    e.preventDefault();
  }
});
$('#logo').innerHTML = napis();
