async function brunoTalk() {
  if (!G.f.bruno0) {
    G.f.bruno0 = 1;
    await talk(`-: Barman był wielki jak szafa. Wycierał szklankę, która już dawno była sucha.
B: Herbata, dwie kostki cukru.
T: Jeszcze nic nie zamówiłem.
B: A, no tak. Przepraszam. Z kimś pana pomyliłem.`);
  }
  if (knows('ja') && !has('tasma')) {
    await talk(`T: Już wiem, kim jestem, Bruno.
B: To dobrze. Bo ja od trzech tygodni nie wiem, jak mam do ciebie mówić.
B: Tomek siedział dokładnie tu. Zostawił kopertę i powiedział: jak nie wrócę, daj ją komuś, kto o mnie zapyta.
B: Przez siedem lat nikt nie zapytał. A potem wszedłeś ty, z jego twarzą, i zagadałeś o pogodzie.
T: No to teraz pytam.`);
    await give('tasma');
    await talk(`B: Magnetofon ma Morawska spod czternastki. Ja tego nie słuchałem. To nie było do mnie.
B: I za herbatę nie płacisz. Tomek nie wziął wtedy reszty.`);
    return;
  }
  if (G.f.kod) {
    await talk(
      has('tasma')
        ? `B: Posłuchałeś? Nie mów mi, co tam jest. Wolę nie wiedzieć.`
        : `B: Kod już masz, 1701. Uważaj na siódmy stopień.
-: On też wie o tym stopniu. Musiał tam bywać.`,
    );
    if (G.f.wera1 && !G.f.brunoW) {
      G.f.brunoW = 1;
      await talk(`B: A z tą w kapeluszu to uważaj. Tomek przez nią nie sypiał.
B: Tamtej nocy też na nią czekał. Herbata wystygła, a ja głupi ją podgrzałem.`);
    }
    return;
  }
  const t = await choose(
    [
      ['Zapytaj o sprawę 114', 'a'],
      ['Na razie o nic nie pytaj', 'x'],
    ],
    'B',
    'Pytaj, tylko ja mam słabą pamięć. W tej okolicy tak jest zdrowiej.',
  );
  if (t == 'x') return;
  const r = await interro(
    'bruno',
    'B',
    [
      {
        t: 'Siedemnastego stycznia? Prawie nikogo, było pusto. Lało tak, że ludzie siedzieli w domach.',
        p: `T: Nikt? Przecież masz pod oknem jedyną budkę na tej ulicy.
B: I co z tego? Kto by dzwonił w taką pogodę.
-: Mówił to i zerkał przez okno na budkę. Sprawdzę ten automat.`,
        e: { automat: bruOk },
      },
      {
        t: 'Tego, co spadł, nie znałem. Podobno jakiś urzędnik.',
        p: `T: Kto mówił?
B: Ludzie. Gazety pisały. Nie pamiętam już.
-: Ręka mu zadrżała, kiedy odstawiał szklankę. Znał go.`,
        e: {
          foto: async () => {
            await talk(`-: Położyłem zdjęcie na ladzie. Nawet na nie nie zerknął. Ktoś, kto nie znał ofiary, chociaż by popatrzył.
B: Zabierz to. Ludzie tu piją.`);
          },
          automat: bruOk,
        },
      },
      {
        t: 'O jedenastej zamknąłem bar i poszedłem spać.',
        p: `T: Mieszkasz nad barem?
B: Nad barem, z oknem na ulicę. Ale mówię przecież, że spałem.`,
        e: { automat: bruOk },
      },
      {
        t: 'Pod stolikiem? Dzieciaki coś tam ciągle wydrapują. Nie czytam tego.',
        if: () => G.f.stolik,
        p: `T: „T.W. czeka 22.50”. Dzieciaki zapisują godzinę?
B: Nie wiem. Widocznie te zapisują.`,
        e: { automat: bruOk },
      },
    ],
    () => G.f.kod,
  );
  if (r == 'out')
    await talk(`B: Dobra, wystarczy. Mam klientów.
-: Żadnych klientów nie miał. Muszę wrócić z czymś konkretnym, z czego się nie wykręci.`);
}
async function bruOk() {
  await talk(`T: O 23.10 ktoś dzwonił z budki pod twoim oknem. Rozmawiał minutę i cztery sekundy.
-: Przestał wycierać szklankę.
B: Automat to zapisał. No tak. Mogłem się domyślić.
B: Dobra. Był tu. Wypił herbatę i zapłacił za dwie. Czekał na kogoś, ale ten ktoś nie przyszedł, więc poszedł zadzwonić.`);
  await give('rachunek');
  await talk(`T: Tomek W. Czyli go znałeś.
B: Przychodził tu parę lat. Zawsze na herbatę. Lubiłem go.
B: Kod do bramy to 1701. Ustawili go po wypadku i tak już zostało. Zapytaj Morawską, czwarte piętro. Ona wszystko słyszała.`);
  G.f.kod = 1;
  toast('Kod do bramy: 1701');
}
