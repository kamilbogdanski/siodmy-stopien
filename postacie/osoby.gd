class_name Osoby
extends RefCounted
## Podpisy w rozmowach i opisy ludzi w zakładce „Osoby”.
## Każda postać ma swój folder: model.glb, kolor.webp, faktura.webp, portret.webp i scenę <id>.tscn.

## litera w rozmowie: [imię na ekranie, folder postaci]
const GLOSY := {
	"T": ["Tomasz", "tomasz"], "N": ["Nadia Morawska", "nadia"], "M": ["Marek", "marek"], "L": ["Lena", "lena"],
	"B": ["Bruno", "bruno"], "H": ["Dyrektor Halski", "halski"], "W": ["Wera", "wera"], "P": ["Sierżant Kania", "kania"],
	"K": ["Głos w słuchawce", ""], "G": ["Tomasz Wolski, nagranie", "tomasz"], "-": ["", ""],
}


static func w_aktach() -> Array:
	var l := [{id = "tomasz", nazwa = "Tomasz", opis = "To ja. Czwarte echo Tomasza Wolskiego. Mam trzy tygodnie i pamiętam całe jego życie." if Stan.wiem("ja")
			else "Prywatny detektyw, czyli ja. Mam biuro, płaszcz i kapelusz. Z ostatniego miesiąca pamiętam dziwnie mało."}]
	if Stan.fakt("bruno0"): l.append({id = "bruno", nazwa = "Bruno", opis = "Przez siedem lat przechowywał kasetę i nikomu o niej nie powiedział." if Stan.mam("tasma")
			else "Barman z „Pod Zerem”. Zachowuje się tak, jakby mnie skądś znał."})
	if Stan.fakt("nadia0"): l.append({id = "nadia", nazwa = "Nadia Morawska", opis = "Zadzwoniła po pomoc, a przyjechała Pamięć. Za milczenie pozwolili jej zatrzymać Marka." if Stan.fakt("wyzn")
			else "Mieszka w lokalu 14. Na mój widok upuściła filiżankę."})
	if Stan.fakt("marek0"): l.append({id = "marek", nazwa = "Marek", opis = "Echo męża Nadii. Świetnie pamięta dźwięki. Ktoś zablokował mu część wspomnień z tamtej nocy."})
	if Stan.fakt("lena0") or Stan.fakt("lenaBar"): l.append({id = "lena", nazwa = "Lena", opis = "Córka ofiary. Cztery lata temu zatrudniła się w Pamięci, żeby dostać się do archiwum." if Stan.fakt("lena0")
			else "Dziewczyna z baru, turkusowe włosy. Przyglądała mi się przez cały czas."})
	if Stan.fakt("wera0") or Stan.fakt("wera1"): l.append({id = "wera", nazwa = "Wera", opis = "Zgasiła światło, a potem zjechała windą. Chce, żebym o tym zapomniał. I umie prosić." if Stan.fakt("weraWyzn")
			else "Żona Halskiego. Umówiła się z Wolskim, a potem wystawiła go swojemu mężowi." if Stan.wiem("wera")
			else "Żona Halskiego. Kiedyś była blisko z Wolskim. Pomaga mi, a ja nie wiem dlaczego." if Stan.fakt("wera1")
			else "Czarny kostium, czerwone usta, gruba koperta. Chciała, żebym rzucił tę sprawę."})
	if Stan.fakt("halski") or Stan.wiem("spotkanie"): l.append({id = "halski", nazwa = "Janusz Halski", opis = "Dyrektor Pamięci. Chce, żebym podpisał, że to był wypadek." if Stan.fakt("halski")
			else "Dyrektor Pamięci. Według akt przyjechał po wypadku. Według domofonu był tam wcześniej."})
	if Stan.fakt("kania0"): l.append({id = "kania", nazwa = "Sierżant Kania", opis = "Wpisał do akt awarię, której nie było. Zgodził się zeznawać przeciwko Halskiemu." if Stan.fakt("kaniaSw")
			else "Miał dyżur tamtej nocy. Wpisał do akt to, co kazał mu Halski." if Stan.fakt("kania")
			else "Dyżurny z komisariatu. Kiedy mnie zobaczył, upuścił długopis."})
	return l
