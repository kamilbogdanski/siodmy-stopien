async function finale() {
  if (!knows('dwoje') || !knows('spotkanie')) {
    const c = await choose(
      [
        ['Zaczynam mimo wszystko', 't'],
        ['Jeszcze nie, wrócę do tablicy', 'n'],
      ],
      '-',
      'Mam jeszcze za mało wniosków i mogą mi nie uwierzyć. Zacząć mimo to?',
    );
    if (c == 'n') return;
  } else if (
    (await choose(
      [
        ['Zaczynam', 't'],
        ['Jeszcze nie', 'n'],
      ],
      '-',
      'Zadzwonię po wszystkich i odtworzę tamtą noc. Potem nie będzie już powrotu do śledztwa.',
    )) == 'n'
  )
    return;
  await fade(1);
  npcs.forEach((n) => n.f.kill());
  npcs = [];
  hots.forEach((q) => q.el.remove());
  hots = [];
  hero.at(2, -6, 0, Math.PI * 0.8);
  hero.fix = 0;
  const put = (id, x, y, z, r) => {
    const f = new Fig(id).at(x, y, z, r);
    f.m.castShadow = true;
    const n = { id, f, look: false };
    npcs.push(n);
    return f;
  };
  focus = { clone: () => new T.Vector3(-8, 18, 16) };
  const H = put('halski', 25, 28, 34, -1.6),
    N = put('nadia', -20, -22, 0, 1.5),
    L = put('lena', 14, -10, 0, 2.4),
    M = put('marek', -23, -12, 0, 1.5),
    jw = G.f.wera0 || G.f.wera1,
    W = jw && put('wera', 29, 30, 34, -1.6),
    dz = knows('dzwignia');
  flash = false;
  snap = 1;
  await fade(0);
  await talk(`-: Przyszli wszyscy. Nadia i Marek stanęli w drzwiach mieszkania, Lena przy poręczy. ${jw ? 'Na piątym otworzyła się winda i wysiedli Halscy. Stanęli obok siebie, ale nie razem.' : 'Halski zszedł z piątego piętra.'}
H: Proszę bardzo, niech pan mówi. Mam godzinę.
T: Wystarczy mi pół. Zacznijmy od początku.`);
  const EV = [
      'Wolski dzwoni z budki do Halskiego',
      'Halski wchodzi do bramy na kartę 01',
      'Gaśnie światło na dwóch piętrach',
      'Wolski spada z siódmego stopnia',
      'Nadia dzwoni z budki do Pamięci',
      'Skan na schodach zamiast karetki',
    ],
    HI = [
      'Najpierw był telefon. Godzina jest na wydruku z automatu.',
      'Halski wszedł, zanim zgasło światło. Domofon to zapisał.',
      'Marek najpierw słyszał zgrzyt dźwigni, a dopiero potem upadek.',
      'Było już ciemno, słychać było głosy, a potem ktoś spadł.',
      'Dwie minuty przed północą Nadia była już w budce.',
      'Zostało to, co zrobili, zamiast wezwać karetkę.',
    ];
  let k = 0,
    er = 0;
  while (k < 6) {
    const rest = EV.slice(k)
      .sort(() => Math.random() - 0.5)
      .slice(0, 4);
    if (!rest.includes(EV[k])) rest[0] = EV[k];
    rest.sort(() => Math.random() - 0.5);
    const a = await choose(
      rest.map((t) => [t, t]),
      '-',
      k ? 'A co było potem?' : 'Po kolei. Co wydarzyło się najpierw?',
    );
    if (a == EV[k]) {
      k++;
      snd.link();
    } else {
      er++;
      snd.bad();
      await talk(`-: Nie, coś mi się tu nie zgadza. ${HI[k]}`);
    }
  }
  G.f.bledy = er;
  await talk(`T: A teraz pokażę wam, jak to wyglądało.`);
  panel(0);
  // odtworzenie
  const V1 = put('tomasz', 9, 29, 33, 1.57);
  hero.o.visible = true;
  H.at(14, 29, 34, -1.57);
  await wait(900);
  await sayS(`T: 23.31, Halski wchodzi do domu. Wolski czeka na niego na piątym piętrze, z raportem w teczce.`);
  H.pose = 'idle';
  await sayS(`T: Rozmawiają. Wolski prosi, żeby Halski sam to zgłosił. Halski pyta, ile ma mu zapłacić.`);
  dark = 1;
  snd.power();
  await wait(900);
  if (dz && W) W.at(-23, 1, 0, -1.57);
  await sayS(
    dz
      ? `T: 23.40, gaśnie światło. Halski stoi wtedy na piątym, więc to nie on. Dźwignię na czwartym opuszcza ktoś w czarnych rękawiczkach.`
      : `T: 23.40, gaśnie światło. Ktoś opuszcza dźwignię na czwartym piętrze. Halski zna ten budynek, bo Pamięć go kupiła.`,
  );
  H.pose = 'push';
  H.at(10, 29, 33.5, -1.57);
  snd.thud();
  panel(0);
  V1.pose = 'fall';
  const p = V1.o.position;
  for (let i = 0; i <= 24; i++) {
    const t = i / 24;
    p.x = lerp(8, -20, t);
    p.z = lerp(33, 17.8, t);
    V1.o.rotation.y = -t * 1.4;
    await wait(26);
  }
  V1.pose = 'lie';
  V1.at(-13.5, 28, 18.4, 1.4);
  snd.thud();
  dark = 0;
  await wait(1200);
  await sayS(`T: Wolski złapał się poręczy od spodu, stąd te rysy. Szarpnął Halskiego za rękaw i urwał mu spinkę. Potem spadł.`);
  await sayS(`-: Patrzyłem na siebie, jak leżę na półpiętrze. Nie wiem, jak to opisać.`);
  if (dz && W) {
    W.at(29, 30, 34, -1.6);
    await sayS(`T: A ta trzecia osoba wsiada do windy. Na klatce jest ciemno, tylko w windzie się świeci. Tak jak na zdjęciu.
W: Ładnie opowiadasz. Zupełnie jakbyś tam był.`);
  }
  return oskarzenie(jw, dz);
}
const sayS = async (s) => talk(s);
