// Przechodzi grę i sprawdza zakończenie: node testy/przejscie.cjs <zakończenie> [szybko] [telefon]
// Z „podstawa” omija cztery miejsca dodatkowe (stara ścieżka).
// Bez „szybko” gra od pierwszej sceny i zapisuje stan przed finałem, z którego korzystają szybkie przejścia.
const { run } = require('./przegladarka.cjs'),
  fs = require('fs'),
  path = require('path');
const want = process.argv[2] || 'swiadek',
  ph = process.argv.includes('telefon'),
  quick = process.argv.includes('szybko'),
  dod = !process.argv.includes('podstawa'),
  T0 = Date.now(),
  ST = path.resolve(__dirname, '../gotowe/stan-przed-finalem' + (process.argv.includes('podstawa') ? '-podstawa' : '') + '.json');
run(
  async (p) => {
    await p.evaluate(() => {
      // pomocnik: klika Dalej, wybory wg planu
      window.PLAN = [];
      window.TR = [];
      window.click = () => {
        const z = document.querySelector('#zoom.on .go');
        if (z) {
          z.click();
          return;
        }
        const pk = document.querySelector('#pick.on');
        if (pk) {
          const h = pk.querySelector('h2').textContent;
          const w = h.startsWith('Dlaczego')
            ? window.BAD
              ? 'akta'
              : 'raport'
            : h.startsWith('Jak')
              ? 'domofon'
              : h.startsWith('Co mnie')
                ? 'spinka'
                : window.EV;
          const c = w && pk.querySelector(`[data-k=${w}]`);
          if (c) c.click();
          else pk.querySelector('[data-c]').click();
          return;
        }
        const e = document.querySelector('#end.on .op');
        if (e && !window.ENDED) {
          e.click();
          return;
        }
        const o = [...document.querySelectorAll('#ch .op')].filter((b) => !b.disabled);
        if (!o.length) return;
        const t = o.map((b) => b.textContent);
        if (o.length == 1) {
          o[0].click();
          return;
        }
        for (const q of window.PLAN) {
          const b = o.find((b) => b.textContent.includes(q));
          if (b) {
            b.click();
            return;
          }
        }
        if (t[0] == 'Dopytaj') {
          const s = document.querySelector('#txt').textContent;
          const m = window.IN.find(([a]) => s.includes(a));
          if (m) {
            window.EV = m[1];
            window.IN = window.IN.filter((x) => x != m);
            o[1].click();
          } else if (!window.IN.length || window.nn++ > 7) {
            o[2].click();
          } else {
            (window.nn % 2 ? o[3] : o[3]).click();
          }
          return;
        }
        const EV = ['Wolski dzwoni', 'Halski wchodzi', 'Gaśnie światło', 'Wolski spada', 'Nadia dzwoni', 'Skan na'];
        for (const q of EV) {
          if (window.evk == null) window.evk = 0;
        }
        const b = o.find((b) => b.textContent.startsWith(EV[window.evk]));
        if (b) {
          window.evk++;
          b.click();
          return;
        }
        o[0].click();
      };
      window.IN = [];
      window.nn = 0;
      setInterval(() => {
        try {
          click();
        } catch (e) {
          console.error('klik ' + e);
        }
      }, 25);
    });
    await p.evaluate((d) => (window.DOD = d), dod);
    await p.click('#start');
    const idle = async () => {
      await p.waitForTimeout(150);
      await p.waitForFunction(() => window.ENDED || (!GAME.busy && !document.querySelector('#title') && !document.querySelector('#dlg.on')), null, { timeout: 60000, polling: 50 });
    };
    await idle();
    const hot = async (id, a = {}) => {
      await idle();
      const r = await p.evaluate(
        ({ id, a }) => {
          Object.assign(window, { nn: 0 }, a);
          window.PLAN = a.PLAN || [];
          const q = GAME.hots.find((h) => h.id == id);
          if (!q) return 'BRAK ' + id + ' w ' + GAME.G.room + ' ma ' + GAME.hots.map((h) => h.id);
          if (q.hid && !q.found) return 'UKRYTY';
          GAME.useHot(q);
        },
        { id, a },
      );
      if (r) throw new Error(r);
      await p.waitForTimeout(250);
      await idle();
    };
    const lit = async (id) => {
      await idle();
      await p.evaluate((id) => {
        const q = GAME.hots.find((h) => h.id == id),
          h = GAME.hero(),
          n = GAME.nav();
        const P = q.at || q.p;
        const N = n.near(P[0] - 1, P[1] - 8, P[2] || 0);
        GAME.setFlash(true);
        h.o.position.set(P[0], P[1], q.p[2] - 12);
        h.fix = 1;
        GAME.look(q.p);
      }, id);
      await p.waitForFunction((id) => GAME.hots.find((h) => h.id == id).found, id, { timeout: 9000 });
      await p.evaluate(() => {
        GAME.hero().fix = 0;
        GAME.setFlash(false);
      });
      await hot(id);
    };
    const join = async (a, b) => {
      await idle();
      await p.evaluate(
        ([a, b]) => {
          document.querySelector('#bB').click();
          for (const k of [a, b]) document.querySelector(`#board [data-k=${k}]`).click();
          document.querySelector('#bJ').click();
        },
        [a, b],
      );
      await p.waitForTimeout(80);
      const auto = await p.evaluate(() => document.querySelector('#board.on') && GAME.G.pend != 'ja');
      if (auto) await p.evaluate(() => document.querySelector('#board [data-c]').click());
      await p.waitForTimeout(150);
      await idle();
      const ok = await p.evaluate(([a, b]) => GAME.DED.some((d) => d.k.includes(a) && d.k.includes(b) && GAME.G.ded.has(d.id)), [a, b]);
      if (!ok) throw new Error('brak wniosku ' + a + '+' + b);
    };
    if (quick) {
      await p.evaluate(
        (s) => {
          localStorage['akta-echo4'] = s;
        },
        fs.readFileSync(ST, 'utf8'),
      );
      await p.evaluate(
        (s) => {
          const g = JSON.parse(s);
          g.clues = new Set(g.clues);
          g.ded = new Set(g.ded);
          GAME.G = g;
          return GAME.go('schody');
        },
        fs.readFileSync(ST, 'utf8'),
      );
      await idle();
    }
    if (!quick) {
      for (const h of ['sek', 'akta', 'foto', 'szu', 'okno', 'kan', 'tv']) await hot(h);
      await join('akta', 'foto');
      await hot('wyj');
      for (const h of ['aut', 'dom', 'pla', 'wit', 'bra']) await hot(h);
      await lit('gra');
      await join('automat', 'domofon');
      await hot('bar');
      for (const h of ['sza', 'men', 'pla1', 'n_lena']) await hot(h);
      await lit('sto');
      await hot('n_bruno', {
        IN: [
          ['było pusto', 'foto'],
          ['nie znałem', 'automat'],
        ],
      });
      await join('rachunek', 'liscik');
      await hot('wyj');
      await hot('bra');
      await p.waitForTimeout(300);
      await hot('bez');
      await hot('kre');
      await lit('por');
      await lit('spi');
      await lit('rek');
      await join('bezpiecznik', 'rekawiczka');
      await hot('win');
      await join('akta', 'bezpiecznik');
      await hot('d14');
      for (const h of ['kap', 'fot', 'mag', 'okn']) await hot(h);
      await lit('kre');
      await hot('n_nadia', {
        IN: [
          ['spałam', 'kapelusz'],
          ['Światło zgasło', 'bezpiecznik'],
        ],
      });
      await lit('kre');
      await hot('n_marek', { PLAN: ['kto zepchnął'] });
      await join('kroki', 'porecz');
      await join('szuflada', 'kapelusz');
      await hot('wyj');
      await hot('wyj');
      await idle();
      await p.evaluate(() => GAME.useHot(GAME.hots.find((h) => h.id == 'sam')));
      await p.click('#map.on [data-k="biuro"]');
      await hot('n_lena');
      await join('sekretarka', 'karta');
      var go = async (r) => {
        await idle();
        await p.evaluate((r) => GAME.go(r), r);
        await p.waitForTimeout(200);
        await idle();
      };
      if (dod) {
        await go('komisariat');
        await hot('kk_dep');
        for (const h of ['kk_dyz', 'kk_tel', 'kk_lis', 'kk_zeg', 'kk_zdj', 'kk_cel', 'kk_law']) await hot(h);
        await hot('n_kania', {
          IN: [
            ['to była awaria', 'bezpiecznik'],
            ['od razu', 'dyzur'],
          ],
        });
        await hot('kk_dep');
        await join('akta', 'dyzur');
        await go('sadowa');
        await hot('n_lena');
        for (const h of ['ss_mia', 'ss_wal', 'ss_lus', 'ss_sto', 'ss_biu', 'ss_row', 'ss_loz', 'ss_rys', 'ss_okn']) await hot(h);
        await lit('ss_not');
        await join('bilety', 'liscik');
        await hot('ss_wyj');
      }
      await go('lab');
      for (const h of ['ter', 'reg', 'fot', 'jub', 'ser', 'tub']) await hot(h);
      await join('spinka', 'fotografia');
      await join('raport', 'automat');
      await join('umowa', 'zgloszenie');
      await join('kapelusz', 'echo');
      await p.evaluate(() => {
        window.IN = [
          ['Przyjechałem', window.DOD ? 'dyzur' : 'domofon'],
          ['zmarł na miejscu', 'zgloszenie'],
        ];
        window.nn = 0;
      });
      await go('biuro');
      await hot('okno');
      await go('lab');
      if (!(await p.evaluate(() => GAME.G.f.halDone))) throw new Error('brak Halskiego');
      await hot('n_halski');
      await go('m14');
      await hot('n_nadia');
      await go('bar');
      await hot('n_bruno');
      await hot('n_wera');
      await go('m14');
      await hot('mag');
      await join('tasma', 'raport');
      await go('lab');
      await hot('biu');
      await join('liscik', 'udzialy');
      if (dod) {
        await go('willa');
        await hot('ww_sej', { PLAN: ['1206'] });
        for (const h of ['ww_por', 'ww_slu', 'ww_toa', 'ww_for', 'ww_tel', 'ww_sto', 'ww_okn', 'ww_sej']) await hot(h);
        await join('dyzur', 'czek');
        await join('rekawiczka', 'prawa');
        await go('cmentarz');
        await hot('n_kania', { PLAN: ['świadka'] });
        for (const h of ['cc_gro', 'cc_lil', 'cc_kap', 'cc_law', 'cc_sas', 'cc_gro']) await hot(h);
        await lit('cc_zni');
        await join('lilie', 'udzialy');
        await join('znicz', 'zgloszenie');
        await join('notes', 'umowa');
        await go('komisariat');
        await hot('n_kania');
        await go('m14');
        await hot('n_nadia');
        await hot('n_marek', { PLAN: ['na liście Wolskiego'] });
      }
      await go('bar');
      await hot('n_wera', {
        IN: [
          ['byłam w domu', dod ? 'prawa' : 'rekawiczka'],
          ['umówiona', dod ? 'bilety' : 'liscik'],
        ],
      });
      if (!(await p.evaluate(() => GAME.G.f.weraWyzn))) throw new Error('Wera się nie przyznała');
      await go('biuro');
      await hot('n_lena');
      await go('schody');
      fs.writeFileSync(ST, await p.evaluate(() => localStorage['akta-echo4']));
    }
    const st = await p.evaluate(() => [GAME.G.clues.size, GAME.G.ded.size]);
    console.log('stan', st, (((Date.now() - T0) / 1000) | 0) + 's');
    const W = {
      wypadek: ['To był wypadek', 'odchodzę'],
      umowa: ['To był wypadek', 'biorę jego'],
      kobieta: ['Nadia Morawska jest'],
      maszyna: ['Zrobił to Marek'],
      nazwisko: ['Halski go'],
      wolski: ['Halski go', 'prokuratorowi'],
      lena: ['Halski go', 'tylko Lenie'],
      swiadek: ['Halski go', 'Zeznawać'],
      zona: ['Zrobiła to Wera'],
      wera: ['Halski go', 'Przemilcz', 'propozycję Wery'],
    }[want];
    if (!W) throw new Error('nie znam zakończenia ' + want);
    await p.evaluate(
      ({ W, want }) => {
        window.PLAN = W;
        window.BAD = want == 'nazwisko';
        const q = GAME.hots.find((h) => h.id == 'kre');
        GAME.useHot(q);
      },
      { W, want },
    );
    await p.waitForFunction(() => window.ENDED && window.ENDED !== true, { timeout: 90000, polling: 100 });
    const e = await p.evaluate(() => window.ENDED);
    if (e != want) throw new Error('wyszło zakończenie ' + e);
  },
  ph ? { width: 390, height: 844 } : { width: 640, height: 400 },
  { touch: ph },
)
  .then(() => console.log('OK', want, (((Date.now() - T0) / 1000) | 0) + 's'))
  .catch((e) => {
    console.log('BŁĄD', want, String(e).slice(0, 500));
    process.exitCode = 1;
  });
