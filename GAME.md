# Usage of Empires – GAME.md

> Tento súbor je **pamäť hry**. Claude ho číta na začiatku každého nového chatu.
> Píšeme jednoduchou rečou. Keď niečo rozhodneme, zapíše sa to sem. Keď niečo zahodíme, presunie sa to do „Odložené".
> Posledná úprava: 2026-10-14

---

## 1. O čom je táto hra (jednou vetou)

Malá postavička na trávnatej ploche, z ktorej postupne vyrastie živý svet. Či z toho bude bojovka, builder, stratégia alebo všetko naraz, **zatiaľ nerozhodujeme** — zistíme to hraním.

Hra je zbierka toho najlepšieho z mojich herných nápadov (Fire in the Hole, civ builder / The Living Civilization, Habit Tycoon, Rush B, Usage of Empires, Digital Aquarium, Industrial Block Party, PM hra, Questwave). Nie všetko sa do nej dostane. Tento súbor je **zásobník**, z ktorého berieme po jednej veci.

---

## 2. Ako pracujeme (pravidlá pre mňa aj pre Clauda)

1. **Jeden krok = jedna vec.** Žiadne veľké prompty. Krok musí byť hotový a otestovaný, kým ideme ďalej.
2. **Po každom kroku:** hra sa dá spustiť, Claude spraví commit a aktualizuje stav v sekcii 7 (Plán krokov).
3. **Nápady počas práce** idú do sekcie 6 (Zásobník), nie do aktuálneho kroku.
4. **Čísla na jednom mieste.** Rýchlosť, veľkosti, farby, časy → súbor `config.js`, aby som ich vedel meniť sám bez programovania.
5. **Kód v malých súboroch** (svet, postava, ovládanie, kamera…), aby sa dal neskôr pridať boj aj stavanie bez prepisovania všetkého.
6. **Herná logika oddelená od kreslenia.** Vďaka tomu môžeme neskôr zmeniť grafiku alebo pridať online bez prestavby (z Rush B).
7. **Keď sa pokazí,** vrátime sa o commit späť, nie opravujeme naslepo.
8. **Nový chat** = Claude si najprv prečíta GAME.md a pokračuje od posledného hotového kroku.

---

## 3. Piliere (čo musí platiť vždy)

Toto sa opakuje skoro vo všetkých mojich hrách, takže je to jadro:

- **Dáva zmysel 1 minúta aj 2 hodiny.** Krátke nahliadnutie musí potešiť, dlhá session musí mať hĺbku. *(civ builder, Fire in the Hole)*
- **Svet žije aj bezo mňa.** Keď hru zavriem, veci bežia ďalej (pomalšie). Po návrate vidím, čo sa stalo. Žiadny trest za neprítomnosť. *(civ builder, FITH, akvárium)*
- **Dá sa na ňu len pozerať.** Ako akvárium — nechám ju bežať popri práci. *(civ builder, Digital Aquarium)*
- **Cozy aj akcia.** Bezpečný, teplý domov + temná, nebezpečná divočina. *(FITH: Happyland vs. Dark & Gritty)*
- **„Ty kokos, na toto mysleli."** Veľa drobných easter eggov a živých detailov. *(FITH, Rush B)*
- **Žiadne pay-to-win.** Nič sa nekupuje za výhodu. Nanajvýš kozmetika. *(všetky hry)*
- **Učí bez textu.** Nová mechanika = jedna nová vec naraz, nie tutoriál s odsekmi. *(Usage of Empires, shapez)*

---

## 4. Vzhľad a pocit (smer, nie rozhodnutie)

- **Pohľad:** ✅ **izometrický 2D**, žiadne 3D. Musí byť vyladený do detailu.
- **Ručne robené:** ✅ každý strom, kameň aj budova sa kreslí pixel po pixeli, žiadne generované obrázky ani hotové balíčky. Dizajn mám pod kontrolou ja.
- **Animácie:** malé a ručné (strom sa pohne o pixel, kryštál sa zaiskrí, motýľ, tiene mrakov).
- **Štýl:** pixel art s hrubými obrysmi alebo bohaté farby ako RollerCoaster Tycoon 2. Cozy miniatúra, ale pre 30-ročného chlapa, nie „girly". *(Habit Tycoon, FITH)*
- **Dva svety farieb:** domov = teplé, svetlé farby; divočina = tmavé, špinavé, s žiariacimi akcentmi.
- **Svetlo:** zlatá hodina, dlhé mäkké tiene. *(The Living Civilization)*
- **Chodníky sa vyšľapú samé** tam, kde postavy chodia najviac. *(The Living Civilization)*
- **Platforma:** web (hrá sa v prehliadači), funguje na PC aj na mobile.

---

## 5. Jadro, ktoré budujeme ako prvé

To, čo potrebuje **akýkoľvek** smer hry (bojovka, builder aj stratégia):

- Trávnatá plocha (mapa)
- Postavička, ktorá sa hýbe
- Ovládanie (klávesnica + dotyk na mobile)
- Kamera (sleduje postavu, zoom)
- Objekty vo svete (strom, kameň) a jednoduchá interakcia s nimi
- Čas (deň / noc)
- Uloženie hry

Až keď toto funguje, vyberáme prvú „vrstvu" zo zásobníka.

---

## 6. Zásobník mechaník (vyber si, keď je jadro hotové)

Legenda: 💡 nápad · 🔨 rozrobené · ✅ v hre · ⏸ odložené
V zátvorke je, z ktorého projektu nápad pochádza.

### A. Zber a remeslá (cozy)
- 💡 Rúbanie dreva, ťažba, rybolov, farmárčenie, zber v lese, varenie *(FITH)*
- 💡 Nástroje v úrovniach: kamenná → železná → oceľová sekera = lepšie suroviny *(FITH)*
- 💡 Majstrovstvo remesla: hardcore hráč dotiahne remeslo do vzácnych vecí (napr. vzácne rastliny) *(FITH)*
- 💡 Večná kvetinka / stromček, ktorý zasadím a ostane tam navždy *(FITH)*
- 💡 Žiadna stamina — voľný flow; v noci len jemná únava *(FITH)*

### B. Stavanie a mesto
- 💡 Voľné ukladanie budov na mriežku so zachytávaním, „späť" do 5 sekúnd *(Habit Tycoon, UoE)*
- 💡 Vlastný domček na prispôsobenie; spánok v posteli dá ráno „rested" buff *(FITH)*
- 💡 Územie sa zväčšuje prácou: vyrúbem les, zasypem jazero, odpálim skalu *(FITH)*
- 💡 Štvrte: podobné budovy pri sebe dajú malý bonus *(FITH)*
- 💡 Budovy a stromy rastú podľa toho, ako sa mi darí (návyky, práca, projekty) *(Habit Tycoon, PM hra)* — možný „režim navyše", nie jadro

### C. Automatizácia a toky
- 💡 Najprv robím ručne, neskôr to robí pomocník alebo pás *(FITH)*
- 💡 Viditeľné toky surovín — vidím, kto čo kam nesie *(UoE, shapez)*
- 💡 Doprava sa vyvíja: nosenie → chodníky → kone → vozy → vlaky → pásy *(FITH)*
- 💡 Mestský sklad + „daň" (koľko % ide do spoločného) *(FITH)*
- 💡 **Vrany:** keď je sklad plný, prebytky rozkradnú, ale prinesú vzácnu cetku *(FITH)* ⭐ obľúbené
- 💡 Továreň v krabici: navrhnem malú továreň 5×5 a uložím ako jeden blok *(FITH)*
- 💡 Zvieratko s nakreslenou trasou zbiera veci *(FITH)*

### D. Obyvatelia, postavy a príbeh
- 💡 Dve úrovne obyvateľov: anonymná masa v číslach + ~30 menovaných postáv s kronikou *(civ builder)*
- 💡 Postavy s vlastnými questami a vtipným lore (kováč, ktorý hovorí o mečoch ako o deťoch; krčmár s tajomstvom; vedkyňa, čo všetko pokazí a tým niečo vynájde; vyjednávajúca vrana) *(FITH)*
- 💡 **Keeper of the Fire** — starý mlčanlivý správca ohňa, ktorý hovorí za osadu a dáva dilemy („Ochránime starý strom?") *(FITH + The Living Civilization)*
- 💡 Prví spoločníci: **Huntress** (hlučná, bláznivá lovkyňa) a pet **Kiwi** *(FITH)*
- 💡 Nepriame ovládanie: neviem ľuďom rozkazovať, len označím miesto / dám prioritu, a oni sa rozhodnú sami *(The Living Civilization, akvárium)*
- 💡 Pomocníci robia remeslo, aj keď som offline *(FITH)*
- 💡 „Kým si bol preč" — denník udalostí po návrate *(The Living Civilization)*

### E. Boj a výpravy
- 💡 Hack & slash: plynulé kombá, šťavnatý pocit (Castle Crashers) *(FITH)*
- 💡 Dungeony treba najprv nájsť v divočine; po 2 výhrach sa odomkne portál z mesta *(FITH)*
- 💡 Smrť: zbrane si nechám, ale batoh s lootom ostane na mieste a musím si prísť *(FITH)*
- 💡 Bezpečná zóna — domov a mesto sú vždy chránené *(FITH)*
- 💡 Bossovia + návrat z výpravy, keď sa ľudia v meste obzrú *(FITH)*

### F. Stratégia a epochy
- 💡 Epochy: Age of Fire → Horses → Wagons → Steam → Belts → … (plán ~45) *(FITH)*
- 💡 Prechod do epochy cez veľkú spoločnú stavbu *(FITH)*
- 💡 **Pálenie:** stará epocha zhorí, oheň v strede sa zväčší, presťahujem sa vyššie. Najprv oslava, potom smútok. Niekto dobrovoľne ostane *(FITH)* ⭐ silný moment
- 💡 Svet ako terasovitý kráter — každá epocha je o poschodie vyššie a väčšia *(FITH)*
- 💡 Spálená pustatina s planetárnym uhlím a archeológiou *(FITH)*
- 💡 Výzva bez nepriateľov: zdroje, spokojnosť ľudí, príroda, rozhodnutia s dlhými následkami *(civ builder)*
- 💡 RTS vrstva: zber, armáda v skupinách, ťahanie trás prstom ako v Mini Metro *(UoE)*
- 💡 Burst: vedome prestreliť limit a potom chvíľu spomaliť — „kedy ísť naplno" ako rozhodnutie *(UoE)*

### G. Svet žije sám
- 💡 Offline progres sa spomaľuje: po dni 50 %, po týždni 25 %, nikdy nie menej *(civ builder)*
- 💡 Mikro-udalosti: stádo diviakov poškodí pás v divočine, vrany odpočívajú na páse a splašia sa, postava pri ohni v AFK si začne opekať *(FITH)*
- 💡 Tajomstvá: symboly „Witness" na skalách, prázdna stolička pri ohni priláka nočných návštevníkov, posvätný starý strom *(The Living Civilization)*
- 💡 Režim akvárium: hra beží na celej obrazovke, len sa pozerám *(akvárium, civ builder)*
- 💡 Neskôr: AI agent ako obyvateľ sveta *(Digital Aquarium)*

### H. Minihry a spoločné veci (neskôr)
- 💡 Krčma: šípky, poker, **auto-battler** (moje Hearthstone Battlegrounds) s petmi a artefaktmi z výprav *(FITH + Rush B)*
- 💡 Mestské súťaže: najväčšia ryba, varenie, drevorubačský duel, preteky vozov *(FITH)*
- 💡 Denná výzva: rovnaká mapa / úloha pre všetkých v ten deň, rebríček ako Wordle *(Rush B, UoE, Questwave)*
- 💡 15-sekundový zostrih najlepšieho momentu na zdieľanie (IG Reels) *(Rush B, Industrial Block Party)*
- 💡 Zbierky: album, múzeum, mounty, pety podľa epoch *(FITH)*
- 💡 Co-op 1–5 hráčov *(FITH)* — až po singleplayer

---

## 7. Plán krokov (aktuálny)

Malé kroky. Každý sa dá otestovať do pár minút.

| # | Krok | Stav |
|---|------|------|
| 0 | Repo, prázdna stránka, deploy na link | 💡 |
| 1 | Trávnatá plocha 40×40 + dub, ložisko (kameň/železo/zlato/kryštál), krík s bobuľami, pole 3×3 — test štýlu | ✅ štýl schválený, ešte doladíme |
| 2 | Samostatná postava (Osadník) s vlastnou hlavou: chodí okolo objektov, sedí pod dubom, zbiera bobule, kontroluje pole, obzerá kryštál, bublinky s ikonkami | 🔨 čaká na feedback |
| 2a | Osadník prerobený do starodávneho štýlu (ľanová tunika, povraz, onuce, brada) | ✅ |
| 2c | Okraje sveta: rieka na dvoch predných stranách (breh, trstina, trblietanie), hustý les na dvoch zadných; 4 druhy stromov: dub, smrek, breza, jabloň | 🔨 čaká na feedback |
| 2d | Breh, voda a les zarovnané presne na mriežku (hĺbka vody po políčkach) | ✅ |
| 3 | Hlavná budova 4×4 podľa AoE2 Town Center: vzadu hrázdený dom na drevených nohách s krížovou šindľovou strechou, komínom, oknami so svetlom, erbmi a schodmi; po bokoch dva otvorené prístrešky; vpredu otvorený dvor so záhradkou, bednami, sudmi, kolesom a popínavkami | 🔨 čaká na feedback |
| 3b | Hlavná budova zväčšená na 6×6 (rovnaká výška), viac vecí na dvore | ✅ |
| 4 | **Dev World**: mapa slúži ako výstavka všetkého. Tlačidlo VECI = katalóg s preletom kamery, MENÁ = menovky nad vecami | 🔨 |
| 4a | Domčeky 2×2: zrubová chalupa, hrázdený domček, kamenná chalupa — každý v otočení A (dvere vľavo, štít vpravo) aj B (dvere vpravo, štít vľavo) | 🔨 čaká na feedback |
| 4b | Farmy 3×3 v štýle AoE: zeleninové pole, zlaté pšeničné pole (pokosené riadky, snopy, vlní sa vo vetre), čerstvo zasiate pole so strašiakom a vranami | 🔨 čaká na feedback |
| 4c | Ohnisko 1×1 (kamene, oheň, lavice z polien, dym) | 🔨 čaká na feedback |
| 5a | Sklad 4×6: stodola na kamennom sokli, dvojkrídlové dvere, senník s kladkou, prístrešok s kameňom, rudou, bednami, sudmi; vozík | 🔨 čaká na feedback |
| 5b | Plot zo samostatných dielikov na hranách políčok (rovný kus + bránka). Kurín 3×3 (6 sliepok, kurín na nožičkách) a ovčín 3×3 (4 ovečky, válov) hneď vedľa. Ľudia cez plot neprejdú, cez bránku áno | 🔨 čaká na feedback |
| 5c | Keeper of the Fire: starý dedko, pleš, dlhá biela brada, červené rúcho, palica so žeravým uhlíkom. Cez deň sa prechádza, v noci sedí pri ohni a obchádza fakle | 🔨 čaká na feedback |
| 5d | Deň a noc: herné hodiny (1 deň = 6 min pri ×1), súmrak, noc, svitanie; tlačidlá NOC/DEŇ a ×1/×5/×20. Fakle (7 ks) cez deň zhasnuté, v noci horia; okná svietia; svätojánske mušky; osadník v noci spí v domčeku, zvieratá spia | 🔨 čaká na feedback |
| 5e | Cestičky: každé políčko trávy počíta kroky → ušliapaná tráva → cestička → udupaná cesta (8/25/60/120 krokov). Ľudia uprednostňujú vychodené cesty, nepoužívané pomaly zarastajú. Ukladá sa v prehliadači | 🔨 beží, treba čas |
| 2b | Druhá postava, ktorú ovládam ja | 💡 ďalší krok |
| 3 | Pohyb (klávesnica) | 💡 |
| 4 | Pohyb na mobile (dotyk / joystick) | 💡 |
| 5 | Kamera sleduje postavu + zoom | 💡 |
| 6 | Pár stromov a kameňov, postava cez ne neprejde | 💡 |
| 7 | Prvá interakcia: zoťať strom → drevo v inventári | 💡 |
| 8 | Deň a noc | 💡 |
| 9 | Uloženie hry | 💡 |
| — | **Rozcestie:** vyberieme prvú vrstvu zo zásobníka (A–H) | |

---

## 8. Otvorené otázky

- ❓ Názov hry
- ❓ Je hlavný hrdina „ja" (vlastná postavička), alebo boh/záhradník, ktorý len usmerňuje? (FITH = postavička, Living Civilization = boh.) Možno oboje: postavička + osada okolo nej.
- ❓ Téma: fantasy pravek → budúcnosť (FITH), alebo niečo iné?

---

## 9. Odložené (zámerne nie v tejto hre)

- Usage limity a AI paródia — patrí do *Usage of Empires*
- CS 1.6 téma, emoji vizuál — patrí do *Rush B* (auto-battler môže prísť ako minihra, ale bez CS)
- Päťročný endgame a server na 1 rok — možno neskôr, nie teraz
- PvP — hra je PvE
- Zarábanie — nerieši sa, kým hra nie je zábavná

---

## 10. Technika

Zámerne krátke. Doplníme pri kroku 0.

- Repo na GitHube (účet OffTheWallhack), deploy na Vercel → každá zmena = nový link na otestovanie
- Engine: ✅ **Phaser 3 + TypeScript** (2D, web, myš + klávesnica + dotyk). Rust ani Godot nie — pomalšie na vibe kódovanie.
- Pixel art sa kreslí v kóde (malé mriežky farieb) → dá sa ladiť pixel po pixeli
- Prvý test štýlu beží ako náhľad (artifact); do repa ide pri kroku 0
- Súbory: `GAME.md` (tento), `CLAUDE.md` (pravidlá pre Clauda), `config.js` (čísla na ladenie)

---

## Changelog
- **2026-10-15** — sklad, ohrady zo samostatných dielikov plotu, zvieratá, Keeper of the Fire, deň a noc s fakľami, vyšliapavané cestičky. Pravidlo: ploty ležia na hranách políčok, nie na políčkach.
- **2026-10-15 (noc)** — nový nočný režim: tmavšia noc, svetelná mapa (každé svetlo je samostatná pixelová škvrna, nie oranžové kruhy), svetlá v oknách domov, žiara z dverí, plamene fakieľ, tábor a palica Keepera. Súmrak je teplý.
- **2026-10-15 (veľký svet)** — mapa 80 × 80, osada ostala v rohu. Terén má výšky (úroveň = 8 px): svah ide po jednej úrovni, od 2 úrovní je to útes (nepriechodný). Rieka z hôr k moru, prírodný kamenný most (oblúk), veľký kopec s chodníkom, skalnou plošinou a útesom, južný kopec, pahorok, lesíky a osamelé stromy. Jaskyňa (vchod do skaly, 2 fakle) je pripravená na neskorší dungeon. Osadník občas zájde k mostu, jaskyni a na kopec. Noc je svetlejšia.
- **2026-10-14** — mapa je odteraz Dev World: každá nová vec (budova, strom, zviera, postava) sa najprv ukáže tu a pribudne do katalógu VECI. Z neho neskôr postavíme hrateľný svet.
- **2026-10-14** — pravidlo mriežky: všetko v svete (voda, breh, les, budovy) leží presne na políčkach. Nič nesmie hranicou prechádzať cez polovicu políčka.
- **2026-10-14** — prvá budova: Hlavná budova (vzor AoE2 Town Center), 4×4 políčka.
- **2026-10-14** — svet ohraničený riekou a lesom, 4 druhy stromov, osadník v dobovom oblečení. Pravidlo: postavy a oblečenie vždy starodávne, nič moderné.
- **2026-10-14** — pridaný Osadník: samostatná postava s výberom činností (váhy a dĺžky v NPC_CFG, dajú sa meniť).
- **2026-10-14** — rozhodnuté: izometrické 2D, ručne robený pixel art, Phaser. Hotový prvý test štýlu (plocha + 4 objekty).
- **2026-10-14** — prvá verzia. Zozbierané mechaniky zo všetkých mojich herných projektov, nastavený spôsob práce po malých krokoch.
- **2026-10-15 (krok 6 – ťažba a UI)** — prvá herná mechanika. Suroviny: drevo, kameň, železo, zlato, jedlo (ukladá sa v localStorage `devworld-game-v1`). Klepni na strom / rudu / krík → „Ťažiť“ (plávajúce tlačidlo pri objekte na desktope, veľké tlačidlo v karte na telefóne). Úloha ide do frontu, voľný osadník ju vezme, vyťaží, odnesie do skladu. Strom po zoťatí nechá peň a dorastie (strom 2 dni, ruda 3, krík 1 deň hry). Traja osadníci: Osadník, Hana, Jano. UI: horná lišta surovín, karta aktuálnej úlohy, spodný dock (Ťažba, Osadníci, Úlohy, Stavať – zamknuté), panely osadníkov a úloh, toasty. Úlohy: 10 dreva, 5 kameňa, 8 bobúľ, 3 železa, 40 dreva, 2 zlata. Na úzkej/dotykovej obrazovke je rozloženie pre telefón.
- **2026-10-15 (krok 7 – hráč a UI na šírku)** — hráš za Keepera of the Fire (prvá postava). Ovládanie ako v Diablo Immortal: PC = WASD/šípky (Shift = beh, E = akcia, pravý klik = choď tam); dotyk = plávajúci joystick v ľavej polovici obrazovky + veľké tlačidlo Akcia a Beh vpravo. Kliknutím/ťuknutím na ktorúkoľvek postavu ju prevezmeš (aj tlačidlo v karte, dá sa aj pustiť). Kamera ju sleduje; ťahanie ju odpojí, STRED ju vráti. Akcia: strom/ruda/krík v dosahu ~2 políčka (označí sa rámik) → hráč sám ťaží a suroviny idú rovno do skladu; pri ohnisku „Priložiť“. Kolízie: voda, les, polia, objekty, ploty, útesy. UI: ozubené koliesko → veľkosť UI 50–140 %, panel úloh a vývojárske tlačidlá sa dajú skryť, celá obrazovka. Na nízkej obrazovke (telefón na šírku) je rozloženie kompaktné (dock hore vpravo, karta hore vľavo); na výšku sa ukáže „Otoč telefón“. Nastavenia v localStorage `devworld-ui`.
- **2026-10-15 (krok 8 – ostré pixely, útoky)** — Ostré pixely (variant A): hra sa kreslí v plnom rozlíšení displeja (aj retina/mobil), priblíženie len po celých krokoch (1 pixel kresby = 1, 2, 3… pixelov displeja), pod 1× sa zmenšuje hladko; kamera stojí presne na pixeli; pinch zoom skáče po krokoch. Čistá kresba (variant C): tráva v plochách s trsmi stebiel, hlina s kamienkami, piesok bez šumu (starú trávu ukáže `#oldgrass` v adrese). Keeper je rýchlejší (chôdza 2,8, beh 4,4 políčka/s). Dva útoky: Úder palicou (Space / veľké tlačidlo, dá sa držať, auto-mierenie na najbližší cieľ do 2 políčok) a Ohnivá guľa (Q / tlačidlo Oheň, odpočet 3 s, letí ~7 políčok, výbuch so svetlom a poškodením okolo). Cvičisko: 3 slamené panáky pri dedine (30 životov, záblesk a zatrasenie pri zásahu, čísla poškodenia, po rozbití sa za 8 s opravia). Ďalej v pláne: nepriatelia (vlci v noci, jaskyňa), život a energia Keepera, levely, prečistenie stromov/ciest/striech, zvuky.
- **2026-10-15 (krok 9 – mesto / hrdina)** — Na mobile rozhoduje orientácia. Na výšku = pohľad na mesto: bez joysticku a útokov, postavy chodia samé, ťuk na postavu ju len vyberie; hore lišta surovín, pod ňou čas a úloha, dole menu (Ťažba, Osadníci, Úlohy, Stavať), karta nad menu. Na šírku = hrdina: prevezme sa Keeper (alebo posledná ovládaná postava), joystick vľavo, útoky vpravo, všetky panely malé na okrajoch (suroviny a čas vľavo hore, menu ako ikony vpravo hore). Hláška „Otoč telefón“ je preč. Na dotyku sa skryli +/− (zoom prstami) a dlhé texty.
- **2026-10-15 (krok 10 – cesty, nosič, drevorubač)** — Smer hry: budovanie mesta. Stavať je odomknuté. **Cesta** (zadarmo): ťaháš prstom po políčkach, ťuk na cestu ju zmaže; je to trasa, po ktorej ide výroba. Nosič s fúrikom chodí iba po ceste, a kade chodí, vyšliape sa hlinená cesta (vytýčené kolíky zmiznú, keď sa vyšliape). **Drevorubač** (2 × 2, 8 dreva): položíš plán (zelený/červený náhľad), nosič Ondro privezie drevo zo skladu po ceste, voľný osadník chatu postaví. Hotový drevorubač seká stromy do 7 políčok od chaty a kladie drevo pred chatu (max 12), nosič ho vozí do skladu. Budova bez cesty do skladu nič nedostane ani nedodá. Nové úlohy: Postav drevorubača, Dovez fúrikom 20 dreva. Cesty a budovy sa ukladajú. Na výšku: menu a pod ním suroviny dole cez celú šírku. Nové ikony: šikmé poleno, 3 kamene, ingot, mince, jahoda.

## Krok 11 – pokoj, čistý svet
- Osadníci sa len tak prechádzajú (rýchlosť ×0.5), pri práci/nosení ×0.8, pri poplachu (env.alarm, zatiaľ nikdy) bežia ×1.9. Hráč s Keeperom je rýchly ako predtým.
- Hlina okolo haly, skladu a domov preč (ostáva len pri kurínoch a vchode do jaskyne).
- Nové ložiská: kameň (4 pri (30,46), 3 pri (54,44)), zlato (3 pri (70,36), 4 pri (69,64)). Zlaté sú žlté, dávajú 2 zlata + 1 kameň; kamenné 4 kamene.
- Návrh (čaká na schválenie): obrazovka Úspechy s kategóriami + menu Dekorácie + zbierka v skrýši pod halou.

## Krok 11b – bez ručných ciest
- Cesty sa už nestavajú (tlačidlo skryté, hnedé bodky preč). Nosič chodí po zemi a cestičky sa vychodia samy (WEAR). Test: chata → drevo → nosič → sklad prebehol bez ciest.
- Karta stromu menšia (bez dlhého textu), tlačidlo Ťažiť nižšie na dotyku.
- Nápad: kurzor mriežky vždy v strede obrazovky (zatiaľ neurobené). Fakle/ploty/dekorácie sa budú dať presúvať, budovy sa stavajú zo surovín.

## Krok 12 – popup menu, režim, hrany, game feel
- Označenie (strom, ruda, krík, budova, postava, políčko) otvorí malé popup menu pri veci (nie spodné okno). Tlačidlo pre stromy/rudu/kríky: „Označiť na výrub/ťažbu/zber pre osadníkov“ (zruší sa „Zrušiť označenie“). Klik na text rozbalí popis.
- Tlačidlo MESTO / HRDINA (pri STRED) prepína režim, pamätá sa. Orientácia ho už nemení.
- Zvýšené bloky: svetlá hrana hore a tmavá čiara dole, aby bol útes vidieť aj zďaleka.
- Game feel (aj pri osadníkoch): úder = strom sa trasie + triesky + listy, pri páde padá strom a lietajú polená; ruda/krík majú vlastné triesky.
- Ložiská (dep…) sa dajú označiť.

## Krok 12b
- Zadné hrany zvýšených blokov majú tmavý obrys (oddelené od pozadia).
- Popup pre strom/rudu/krík/zlato: len jedno tlačidlo (označiť na výrub/ťažbu/zber), bez textu.
- Fakle sa dajú presúvať (Presunúť → ťuk na voľné políčko, pamätá sa). Ložiská, kríky a stromy sa nepresúvajú.
- Poznámky z Gemini (cb4b55fe-attachment.txt) len prečítané, nič z nich nie je implementované – plánujeme spolu.

## Krok 13 – Duch osady, most, úspechy, skrýša, kino
- Duch osady (✦ v hornom paneli, ťuk = rozpis): fakle, ohnisko, vystavené veci, plné police (+5), chaty (+2), most (+5). Bonus = min(30, duch) %: osadníci pracujú rýchlejšie, chodia o polovicu bonusu rýchlejšie.
- Susedské bonusy budov: zatiaľ nie (odložené).
- Most je rozbitý (2 políčka v strede). Oprava za 30 kameňa + 20 dreva (ťuk na most). Až potom sa dá na druhý breh, k ložiskám a do jaskyne.
- Autoloot: suroviny pri ručnej ťažbe priletia k postave. Vibrácie: úder, oheň, pád stromu, stavba, nález, úspech.
- Úlohy → celá obrazovka „Úlohy a úspechy“: úlohy + 11 úspechov (I/II/III) v kategóriách Drevo, Ťažba, Farmárčenie, Budovanie, Zberateľ + Rybolov/Varenie/Dungeon ako „čoskoro“.
- Skrýša pod halou (ťuk na halu → Zísť do skrýše): 4 police × 4 veci (les, kameň, lúka, zlato). Nález 14 % pri ťažbe, „Vystaviť“, plná polica = odmena.
- KINO tlačidlo: celé UI zmizne, kamera sa pomaly prechádza, ťuk = späť.
- Odložené: jaskyňa s nepriateľmi, klany, multiplayer.

## Krok 13b
- Popup tlačidlá sú len ikonky: sekera (strom), krompáč (ruda/zlato), košík (krík), červený krížik (zrušiť označenie), šípky (presunúť fakľu). Text je len ako tooltip.
- Zadné hrany blokov sú svetlé ako predné (tráva svetlozelená, skala svetlosivá), žiadny tmavý tieň.
- Plán (nezačaté): angličtina na konci naraz; skrýša ako skutočná pivnica pod halou s NPC; loadout Keepera s menej slotmi.

## Krok 14 – pivnica pod halou, menší popup, ťahanie fakieľ
- Popup pri strome/rude/kríku: malé okrúhle tlačidlo s ikonkou hneď vedľa veci. Keď vec zmizne z obrazovky (scroll), výber sa zruší.
- Fakľa sa presúva ťahaním prstom (zelená = dá sa, červená = nedá). V režime hrdinu len keď neovládaš postavu.
- Pivnica (skrýša): hala → „Zísť do skrýše“ → samostatná scéna: kamenné steny, drevená podlaha, 4 police (les, kameň vľavo; lúka, zlato vpravo), fakle, schody. Strážca skrýše (NPC): ťuk = reč, „Vystaviť nové“ položí nálezy na police (s animáciou), odmena za plnú policu ostáva. Keeper chodí ťukom po podlahe. „Zoznam vecí“ = stará obrazovka, „Hore do dediny“ = späť.
- Kôpky surovín pri budovách: zatiaľ nie (nie je nutné).
- Ďalej: jaskyňa + loadout (4 sloty: zbraň, telo, prívesok, prsteň). Angličtina na koniec.

## Krok 15 – jaskyňa, výbava, dielňa
- Jaskyňa (po oprave mosta): ťuk na vchod → ikonka schodov → samostatná tmavá scéna 9×9. Svetlo len okolo Keepera. 5 slizov + 2 kamenné chrobáky idú po tebe.
- Ovládanie v jaskyni: ťuk/držanie = choď tam, WASD; Úder (Space) okolo seba, Oheň (Q) mieri sám na najbližšiu príšeru. Srdiečka hore, zásah = blik + vibrácia.
- Korisť z príšer (kameň, železo, niekedy zlato) sama letí ku Keeperovi. Po vyčistení truhla: vzácna vec (70 %) alebo 3 železa + 2 zlata, 50 % nález do skrýše.
- Smrť = späť do dediny, nič sa nestratí. Von: tlačidlo alebo schody vľavo.
- Výbava (tlačidlo VÝBAVA vpravo, aj v jaskyni): 4 sloty zbraň/telo/prívesok/prsteň. Veci: Palica strážcu (štart), Dubová palica (úder +1), Fénixova palica (každá 3. guľa ×3, len z truhly), Kožená vesta (+3 život), Kamenná zbroj (+6, pomalší), Uhlíkový amulet (oheň rýchlejšie), Prsteň vlka (+20 % rýchlosť, platí aj v dedine), Prsteň svetlonosa (ďalej vidíš, väčší magnet, len z truhly).
- Dielňa (v okne Výbava) = míňanie surovín: vesta 12 jedla + 5 dreva, dubová palica 15 dreva + 1 železo, zbroj 25 kameňa + 4 železa, amulet 10 kameňa + 2 zlata, prsteň vlka 2 železa + 3 zlata.
- Úspechy: Dungeon (Do tmy, Lovec slizov, Poklad), Výbava (Remeselník).

## Krok 16 – Keeper na koni, nové budovy (len vzhľad)
- Keeper of the Fire jazdí na starom čiernom koni s červenými látkami (pokrývka so zlatým lemom, hrudná látka, vejúca šerpa, uzda). Kôň má chôdzu (4 snímky), mihá chvostom a uchom. Chodí rýchlejšie (rýchlosť 1,4). V pivnici a jaskyni je Keeper stále pešo.
- 7 nových budôv, zatiaľ bez mechaniky (ťuk = popis a výber políčok):
  - Stajňa 3×2 (slamená strecha, dve stojiská, čierna hlava koňa, seno, válov) pri ohnisku
  - Kováčňa 3×2 (kameň, šindeľ, vysoký komín s dymom, žiariaca výheň, kovadlina)
  - Veterný mlyn 3×3 (kužeľová veža, otáčajúce sa lopatky) pri rieke
  - Strážna veža 2×2 (kameň, drevená ochodza, zástava s plameňom, svetlo na vrchu)
  - Sýpka 2×2 na kamenných hríboch so schodíkmi
  - Krčma U Ohňa 4×4 v tvare L (kamenné prízemie, hrazdené poschodie, štít s krígľom, komín s dymom)
  - Studňa 1×1 so strieškou a vedrom
- Okná svietia v noci, budovy blokujú políčka (osadníci ich obchádzajú). Sú aj v katalógu budov.
- Nápady na ďalšie: pekáreň, rybárska chata, svätyňa ohňa, kameňolom, trhovisko, mólo.

## Krok 17 – dekorácie, nový font okienka
- Okienko pri ťuknutí: nadpis fontom VT323, riadok „Farma 3×3" skrytý. Tiene nových budov bez čiernej čiary.
- Stavať → Dekorácie: 4 skupiny po 3 veci (1×1 políčko), stavajú sa zo surovín na voľnom políčku v strede obrazovky.
  - Zástavy: Vlajka plameňa, Modrá zástava, Prápor s vlajočkami (4–5 dreva)
  - Záhradka: Kvetináč (2 dreva), Záhon kvetov (5), Orezaný krík (3)
  - Pamätníky: Mohyla (6 kameňa), Kamenný stĺp s runou (12 kameňa), Socha Filipa Čaňa (easter egg, kamenný kamarát v košeli a s kravatou; 10 kameňa + 1 zlato)
  - Posedenie a svetlo: Lavička (6 dreva), Stôl so stoličkami (10), Miska ohňa (4 kameňa + 1 železo, v noci svieti)
- Presun: najprv ťukni (vybrať), potom potiahni prstom, aby sa nepresúvala omylom pri posúvaní mapy (zelená = dá sa, červená = nedá). Ťuk = červený krížik, zbúrať vráti polovicu surovín.
- Každá dekorácia dáva +1 Duch osady, najviac +12. Uloženie v prehliadači ('devworld-decor').

## Krok 18 – budovy zo surovín, fázy stavby, výroba
- Stavať → Budovy: Studňa, Stajňa, Sýpka, Kováčňa, Strážna veža, Krčma, Veterný mlyn a nový Lom (3×3, stupňovitý kameň so žeriavom). Na začiatku žiadna nestojí, všetko sa stavia.
- Cena sa platí hneď zo skladu (sklad zatiaľ bez limitu). Ťukneš miesto (zelený/červený duch budovy), ťukneš ešte raz alebo Postaviť.
- Voľný osadník príde a stavia. Budova rastie po fázach (základy → 3 fázy s lešením → hotová); stav sa riadi tým, ako ďaleko je osadník v práci. Po dokončení sa zapnú okná, dym a lopatky mlyna.
- Zbúrať: vyber budovu → „Zbúrať · vrátiš všetky suroviny" (aj zo stavby, aj čo čaká na výrobu).
- Výroba: Mlyn +1 jedlo za 40 s, Lom +1 kameň za 30 s. Nosič Ondro vozí hotové veci do skladu, cestičky sa vychodia samy. Osadníci a Keeper chodia budovy pozerať.
- Beží aj keď nehráš: po návrate sa dopočíta (najviac 8 hodín) a ukáže „Kým si bol preč, dedina vyrobila…". Neskôr to prevezme server.
- Duch osady: Budovy (podľa typu, najviac +16). Uloženie 'devworld-bld'.
- Pozor: staré pevné budovy (stajňa, mlyn…) zmizli z mapy, treba ich postaviť.

## Krok 19 – tiene, zámok presunu, viac obyvateľov, mesto
- Tiene budov bez čierneho obrysu (hlavná budova, domčeky, sklad); sklad dostal vlastný tieň. Obrys sa už nikdy nekreslí okolo polopriehľadného tieňa.
- Zámok: fakľu aj dekoráciu najprv vyberieš, ťukneš na zámok (odomkne sa na 10 s, potom sa sama zamkne) a až potom ju potiahneš. Omylom pri posúvaní mapy sa už nehýbu.
- Obyvatelia: 14 osadníkov (bolo 3). V každom z 6 domov býva 2 až 4, každý má meno a vlastný vzhľad (6 farebných variantov). Spia vo svojom dome.
- Spoločný oheň: ráno 6:00 až 9:00 sa stretávajú pri ohni (stoja a rozprávajú), večer 18:00 až 21:30 tam sedia, potom idú spať. Oheň = táborák pri domoch (10,31).
- Mesto: pri prvom spustení sa postaví usporiadané mesto okolo ohňa (krčma, studňa, stajňa, sýpka, kováčňa, veža, mlyn) s medzerami medzi budovami. Ďalšie stavaj cez Stavať → Budovy.

## Krok 20 – kôň zo všetkých strán, nové rozloženie mesta
- Keeper na koni sa otáča po 45° (8 smerov): šikmo k divákovi, šikmo preč, bokom vľavo/vpravo, hore, dole. Nové kresby koňa a jazdca v pohľade 3/4 (dole a hore), bok ostal. Ľavé smery sa zrkadlia.
- Nové rozloženie: ohnisko je v strede námestia (21,27). Domčeky sú v oblúku okolo neho, krčma a stajňa na juhu, studňa pri námestí, kováčňa a sýpka na východe, mlyn a veža pri rieke. Polia sú pri ohrade na severovýchode (zeleninové, pšenica, čerstvo zasiate).
- Fakle sú nanovo okolo námestia. Staré uloženie fakieľ, cestičiek a budov sa pre nové rozloženie vymazalo (nové kľúče 'devworld-torches2', 'devworld-wear-v3', 'devworld-bld2').

## Krok 21 – test na mobile, jednoduché ovládanie palcom
Hru som prešiel s dotykom na telefóne (na výšku aj na šírku): ťukanie, posun, dva prsty, stavba, dekorácie, jaskyňa, skrýša, prevzatie postavy.
- Režim Ťažba je preč. Ťukneš na strom, rudu alebo krík a pri ňom je ikonka (sekera, krompáč, košík). Ťukneš na ňu a osadník ide ťažiť.
- Ťuk na budovu = jej menu (popis, výroba). Ťuk na postavu = jej karta. V režime hrdina sa postava už neprevezme omylom, je na to tlačidlo „Ovládať túto postavu" (a „Vrátiť sa ku Keeperovi").
- Stavať = jedno okno: budovy (aj drevorubač) a pod nimi dekorácie. Čo nemáš z čoho postaviť, je šedé.
- Zbúrať treba potvrdiť druhým ťuknutím do 3 s (tlačidlo zčervená).
- Otvorené okno (Osadníci, Stavať) sa zavrie ťuknutím do mapy.
- Opravy: dva prsty na ľavej polovici už nespustia chôdzu, ale zoom. Malé veci (lavička, fakľa) majú pri ťuknutí prednosť pred veľkou budovou za nimi. Malé menu pri veci sa už neprekrýva s vecou (inak potiahnutie prstom spravilo ťuk). Akcia je šedá, keď nie je čo robiť. Tlačidlá vpravo hore sa v režime hrdina už nezrežú (VÝBAVA).
- Stavba: od začiatku vidno základy (hlina, kamene, kolíky). Budova sa nedá postaviť na políčko, kde práve stojí postava.
- Cvičisko s panákmi sa presunulo z dediny na lúku na západe.

## Krok 21.1 – hlavná budova a presun kapusty
- Hlavná budova viac ako Town Center z AoE2: namiesto drevených nôh má kamenný sokel z tesaných kvádrov s klenutými okienkami a drevený veniec. Schody k dverám sú kamenné a kreslia sa v správnom poradí (predtým z nich bola hnedá škvrna).
- Kapusty a výhonky sa presunuli spolu so zeleninovým poľom (33,9). Predtým zostali na starom mieste pred hlavnou budovou.
- Ukážkové veci (dub, smrek, breza, jabloň, ruda, krík) sú preč z námestia, mimo domov. Cvičisko s panákmi je na lúke pri poliach (východ).

## Krok 22 – poistka (nevidno ju, chráni hru)
- Kód má sekcie s jasnými nadpismi: SVETY A ULOŽENIE · SVET (LAYOUT) · BUDOVY · KRESBY · POSTAVY · HRA · POPULÁCIA A JEDLO · UI · ŠTART. Na začiatku súboru je obsah. Pri úprave sa číta len jedna sekcia (šetrí usage).
- Všetky súradnice mesta sú v sekcii SVET (LAYOUT), aj plán budov Dev World (SEED_PLAN). Kapusta je viazaná na pole, aby sa už nestalo, že ostane na starom mieste.
- Uloženie má číslo verzie (SAVE_VER). Keď sa zmení formát, starý save sa prevedie a nezmaže.
- Regresný test (regress.py): spustí úvod, Dev World aj Novú hru, postaví chalupu, pretočí večery a skontroluje chyby. Spúšťa sa po každom kroku.

## Krok 23 – úvodná obrazovka a Nová hra
- Úvodná obrazovka „Keeper of the Fire": Nová hra (alebo Pokračovať), Dev World, Nastavenia.
- Nastavenia: Slabý počítač (kreslí v menšom rozlíšení, napr. pre starý iMac) a Zmazať Novú hru (treba ťuknúť 2×).
- Nová hra = samostatný svet s vlastným uložením (kľúče 'nw-…'). Začiatok: hlavná budova, sklad, ohnisko, 2 fakle, 3 osadníci + Keeper + nosič. Štart: 40 dreva, 10 kameňa, 12 jedla. Domy, polia, ohrady ani budovy tam nie sú, všetko sa stavia.
- Tlačidlo MENU vpravo hore uloží hru a vráti sa na úvod.
- Nové budovy (aj v Dev World): Chalupa 2×2 (20 dreva, 3 postele) a Pole 3×3 (10 dreva, rodí jedlo).

## Krok 24 – jedlo a rast osadníkov
- Každý večer o 20:00 zje každý osadník 1 jedlo.
- Keď je jedla dosť a v chalupe je voľná posteľ, po 2 dňoch príde nový osadník (s menom, býva v chalupe).
- Keď jedlo chýba: ľudia sú hladní a chodia pomalšie (jedlo v lište zčervená). Nikto neodchádza ani neumiera.
- V lište hore pribudlo 👤 ľudia / postele.
- Nápad na neskôr: prepustený osadník sa po rokoch v hre vráti zmenený, s príbehmi a vecami, a pýta si vlastný domček.

## Krok 24.1 – ložiská pri osade
- Blízko osady (v oboch svetoch) sú nové ložiská: 4× kameň (+4 kameňa), 2× železo (+2 železa, +1 kameň) a 4 kríky s bobuľami (jedlo). Staré vzdialené ložiská za riekou ostali.
- Zoznam je v sekcii SVET ako NEAR_RES, ľahko sa pridá ďalšie.

## Krok 25 – večera pri ohni, ranný Red Bull, loading
- Večer (od 16:30): každý osadník ide do skladu po jedlo (ikonka mäsa), odnesie ho k ohňu a opeká ho (čupí pri ohni). Potom si sadne na lavičku alebo k ohňu, je a kecá. Spať ide až po 22:00.
- Pri ohni sú 4 lavičky (na voľných miestach okolo ohniska).
- Ráno za svitania (od 5:30) prídu k ohňu, sadnú si a pijú ranný Red Bull (modro-strieborná plechovka, je free ❤). Logo nie je nakreslené, je to všeobecná plechovka.
- Na večeru a jedlo chodia trochu rýchlejšie.
- Loading pri vstupe do sveta: 0 až 100 % za ~3 s, potom skočí na 142 % so zatrasením a hláškou „OVER USAGE! Developer vypil všetok Red Bull". Počítadlo sa rozbehne, až keď je svet naozaj načítaný.

## Krok 25.1 – ľadový mrazák
- Pri ohni stojí mrazák: drevená truhlica obalená ľadom, s cencúľmi. Osadníci si večer berú jedlo odtiaľto, nie zo vzdialeného skladu.
- Keeper of the Fire ovláda aj druhý element, ľad. Cez deň (keď ho neovládaš ty) chodí k mrazáku a mrazí jedlo: nad hlavou má vločku a z truhlice letia modré ľadové iskry. Občas sa z mrazáka zaiskrí aj sám od seba.

## Krok 26 – Usage of Empires
- Hra sa volá Usage of Empires (názov v prehliadači, na úvode aj pri loadingu). Keeper of the Fire ostáva menom postavy.
- Úvodná obrazovka má Robertovo logo (štít s ohňom, sekerou a fakľou, stuha „Start a new world!"). Logo sa jemne vznáša. Je vložené priamo v hre (zmenšené na 420 px, priehľadné pozadie).

## Krok 27 – osadníci pracujú sami (Nová hra)
- Cez deň (9:00 – 16:30) si voľní osadníci sami vyberú prácu podľa toho, čoho je v osade najmenej: Zberač (bobule, jablone), Drevorubač (stromy), Kameník (kameň). Idú k najbližšiemu stromu/ložisku/kríku, vyťažia a odnesú do skladu.
- Ručné označovanie (sekera, krompáč, košík) stále funguje a má prednosť.
- Ráno pri ohni, večera a spánok ostávajú, roly ich neprerušia. V Dev World sa automatika nezapína (výstavka).
- Sklad nemá limit.
- Oprava: v Stavať sa Chalupa a Drevorubač pliesli (obe mali rovnaký kľúč). Oprava aj chýbajúceho obrázka Drevorubača v Novej hre.

## Krok 28 – veky (ako Empire Earth)
- 3 veky: Pravek → Doba kamenná → Doba železná. Ďalšie veky (až po futuristický svet) prídu vo veľkých updatoch.
- Pravek: Chalupa, Studňa. Doba kamenná: Pole, Sýpka, Stajňa, Veterný mlyn, Krčma. Doba železná: Lom, Kováčňa, Strážna veža. Zamknuté budovy sú v Stavať šedé so zámkom.
- Do Doby kamennej: 6 osadníkov, 2 chalupy, 80 dreva, 40 jedla. Do Doby železnej: 10 osadníkov, 2 polia, 150 dreva, 100 kameňa, 80 jedla.
- Tlačidlo veku hore pri hodinách otvorí panel Veky (čo chýba, zelené = splnené). Postup = veľký nápis „NOVÝ VEK", fanfára a zatrasenie.
- Dev World je rovno v Dobe železnej (všetko odomknuté).

## Krok 29 – zvuky
- Všetky zvuky sú generované v hre (žiadne súbory): sekanie, ťukanie krompáča, šuchot kríkov, dostavaná budova, nový osadník, fanfára veku.
- Atmosféra: praskanie ohňa (keď si pri ňom), cez deň vtáky, v noci cvrčky.
- Tlačidlo ZVUK / TICHO vpravo hore (pamätá si to).

## Krok 30 – hladký štýl (redesign variant 1)
- Úvod → Nastavenia → „Hladký štýl (menej pixelov, farby ako v AoE)". Zapína sa pri vstupe do sveta.
- Čo robí: kresby sa pri priblížení vyhladia (nie ostré pixely), čierne obrysy sú nahradené mäkkými polopriehľadnými, farby sú teplejšie a trochu vyblednuté (ako AoE2), okraje obrazovky jemne stmavnú.
- Pri zapnutom „Slabý počítač" sa farebný filter vypne (šetrí výkon), vyhladenie ostane.
- Ak to nebude stačiť: ďalej variant 2 (maľovaný terén) + 3 (UI v štýle AoE), potom prípadne 4 (detailnejšie budovy).

## Krok 31 – AoE štýl: maľovaný terén a UI ako v AoE2
- Prepínač v Nastaveniach sa volá „AoE štýl" a zapína všetko naraz: hladké kresby (Krok 30) + maľovaný terén + UI.
- Maľovaný terén: zem sa jemne rozmaže (prechody tráva/hlina/voda splývajú, hrany políčok nevidno), cez ňu sú veľké svetlejšie, tmavšie a hnedasté škvrny, ťahy štetcom a drobné stebielka. Robí sa raz pri štarte (žiadna záťaž počas hry).
- UI ako AoE2: tmavé drevo s zlatým lemom, pätkové písmo Cinzel, zlaté nadpisy s tieňom, suroviny vľavo hore, tlačidlá ako vyrezávané drevo.
- Bez prepínača ostáva pôvodný pixelový vzhľad.

## Krok 32 – revízia hry (pohľad seniora) a mierka
Opravy:
- Bubliny nad hlavou (noty, mäso, Red Bull…) už nelietajú zdola. Pri dlhých bublinách sa výskok počítal zo zostávajúceho času, takže štartovala stovky pixelov pod postavou. Teraz len krátko vyskočí pri objavení.
- Výkon v noci: svetlá (76 lámp a okien) sa kreslili každý snímok v plnom rozlíšení, v noci hra padala ~5× (príčina sekania na starom iMacu). Teraz sa svetelná vrstva kreslí v nižšom rozlíšení a len každý 3. snímok, ak sa nehýbe kamera. V teste noc 3 → 10 fps (deň 16).
- Herný čas sa ukladá (deň a hodina), predtým sa po každom načítaní vrátil na Deň 1, 9:30.
- Autosave každých 20 s a pri zavretí / prepnutí aplikácie.
- Automatická práca dáva prednosť jedlu, keď ho je málo (predtým ľudia len sekali drevo a jedlo dochádzalo).
- Na mobile sa hodiny nelámu do 3 riadkov, sú v jednom riadku nad tlačidlami.
Mierka (1. kolo, osadník ≈ 18 px ≈ 1,75 m):
- Komíny domov sú pri hrebeni strechy a trčia len kúsok nad ňu (predtým stáli vzadu a vyzerali vyššie ako dom). Drevený komín menší.
- Kováčňa: komín z ~31 px na ~15 px. Krčma a hlavná budova: komíny nižšie, dym presunutý.
- Studňa: z výšky dvojposchodového domu (42 px) na výšku človeka (~21 px), menší múrik a strieška.
- Lavička: sedadlo vo výške kolien, operadlo nižšie.
- Mrazák: nízka truhlica (predtým vyšší ako človek).

## Krok 33 – menšie a realistickejšie postavy
- Všetky postavy (osadníci, Keeper na koni, nosič, drevorubači) sú na 75 % veľkosti. Budovy pôsobia väčšie, ako v AoE. Tiene a bubliny sú prispôsobené.
- Oblečenie má realistickejšie, zemité farby (menej sýte, tmavšie), pokožka ostala.

## Krok 34 – grafické nastavenia (smer AoE2) a ostré tiene postáv
- Nové: ⚙ → Grafika (zapína sa hneď, pamätá si to):
  - Zrno (šum ako na filme) – zap.
  - Ostré textúry (doostrenie) – zap.
  - Teplé svetlo – vyp.
  - 256 farieb (AoE2 z roku 1999: obmedzená paleta + rozptyl bodiek) – vyp.
  - Farba podľa dennej doby (ráno do zlata, obed neutrálne, večer do oranžova) – zap.
  - Tiene mrakov (pomaly prechádzajú cez mapu) – zap.
  - Ranná hmla a prach (5:00–9:30) – zap.
  - Žiara svetiel v noci (bloom, len v noci) – vyp.
  - Stmavené okraje – vyp.
- Všetky filtre obrazovky sú v jednom shaderi na grafickej karte (lacné aj na slabom PC). Pri „Slabý počítač" sa hmla a žiara vypnú.
- Postavy majú ostrý tieň v tvare siluety, ktorý padá vľavo dole (ako v AoE2). V noci sa skryje.
- Vzorka cieľového štýlu: aoe_vzorka.html (drevený sklad, malé postavy, jazdci, ostré tiene, zrnitá tráva). Prekresľovanie samotných kresieb do tohto štýlu ide v ďalších krokoch.

## Krok 34.1 – loading a nastavenia
- Loading je viditeľný hneď po otvorení stránky (zakryje „zaseknutú" čiernu obrazovku pri načítavaní). Je jednoduchší: názov, percentá, pás. Kým sa svet načítava, ide pomaly do 70 %, potom rýchlo dobehne na 100 % a zmizne. Easter egg 142 % je preč.
- Žiara svetiel sa zapína len v noci (cez deň obraz nemení).
- Nastavenia na mobile: menší panel nad spodnými tlačidlami, s krížikom na zavretie.

## Krok 35 – prekreslenie 1/4: postavy a kôň (štýl AoE2)
- Všetci osadníci, drevorubači, nosič a Keeper na koni sú nakreslení nanovo: hladké tvary namiesto pixelov, 4× väčšie rozlíšenie, zmenšené na hru (ako predrenderované sprity v AoE2).
- Osadník: realistické proporcie (hlava ~1/7 výšky), tunika s prechodom farby (svetlo sprava ako v AoE), opasok, záhyby, ruky, nohy s onucami a topánkami, vlasy, brada / bez brady, oči (žmurkanie). Pózy: státie, chôdza (4 snímky, kývajú sa ruky), sedenie, kľačanie pri práci (2 snímky).
- Keeper na koni: čierny kôň s hrivou, chvostom a nohami v kĺboch (chôdza v 4 snímkach), červený čaprak so zlatým lemom, Keeper v červenom rúchu s bielymi vlasmi a bradou, palica so žeravým koncom. Pohľady: bok, šikmo k nám, šikmo od nás.
- Jemný tmavý okraj okolo postáv (čitateľné aj malé, bez čiernych pixelových obrysov).
- Tiene: cez deň len ostrý tieň siluety vľavo dole, starý okrúhly tieň pod nohami sa ukazuje len v noci (žiadne dvojité tiene).
- Ďalej: 2/4 stromy a zem, 3/4 hlavná budova a domy, 4/4 ostatné budovy a dekorácie.

## Krok 35.1 – späť na pixely
- Postavy a kôň sú znova pixelové (pôvodné kresby). Realistický „HD" štýl z Kroku 35 je schovaný (nie je v ponuke), dá sa neskôr dokončiť ako samostatný grafický mód.
- Nové v ⚙ → Grafika: „Postavy 2× jemnejšie pixely (po reštarte)" – každý pixel postavy sa rozdelí na 4 a šikmé hrany sa zjemnia (Scale2x). Základ pre 2× mód aj pre ďalšie časti hry (budovy, stromy, zem).
- Ostré tiene siluety vľavo dole ostávajú aj pri pixelových postavách.

## Krok 36 – AI sprity (AoE2 vzhľad): hlavná budova, chalúpka, sklad
- Nová sekcia SPRITY (pred BUDOVY): SPR_B64 (3 pixelizované PNG ako base64), sprLoad() (načíta pred štartom hry), sprPack() (priestor + ostrý tieň slnko hore vpravo, 1 tieň na budovu), hutSpr().
- Hlavná budova (6×6) = World.hallSpr(): sprite, 3 fakle, 2 ohne, 5 okien, 2 komíny s dymom. Stará makeTownCenter zostala ako záloha (použije sa, ak sprite chýba).
- Sklad (4×6) = sprite sklad s kopami; chalupa (BLD_ART.hut) = sprite, okná cez deň tmavé, v noci svietia.
- Postup výroby sprite: vystrihnutie z bieleho pozadia, zmenšenie, spoločná paleta 40 farieb, 1 px obrys (skripty /tmp/claude-0/spr/pipe.py, nie sú súčasť hry).
- Ďalšie na rad: úrovne naplnenia skladu (drevo/krabice/vrecia ako samostatné kopy), stromy, farma s plotom.

## Krok 36.1 – bez dvojitého obrysu, zjednotené farby
- Z nových spritov zmizol môj extra 1 px čierny obrys (AI kresba má vlastný).
- Staré kresby (Pix): obrys je teraz tmavší odtieň susednej farby, nie čierny; farby o ~20 % menej sýte a o chlp tmavšie (PALFIX), aby ladili so sprity.
- Trávu (maľovaný terén) zatiaľ nemením, je stále výrazne zelená.

## Krok 37 – zem ako v AoE2
- Tráva prefarbená do olivovej (menej sýta, teplejšia), náhodné fľaky blata a tmavého machu.
- Štrkové cesty medzi hlavnou budovou, skladom, ohniskom, domčekmi a farmami (GRAVEL v sekcii SVET, len vzhľad, neblokujú chodenie).
- Maľované ťahy trávy (hladký štýl) v olivových tónoch.
- Ďalej: rozloženie bližšie k nádvoriu (krok 2), jesenný les z obrázkov (krok 3).

## Krok 38 – stromy z AI obrázkov
- 18 nových spritov (spoločná paleta 48 farieb): 4 duby, 6 ihličnanov, 4 jesenné stromy, 3 suché stromy, peň.
- Každý strom v lese si podľa polohy vyberie variant (TREE_V, treeVar): dub → duby, smrek → ihličnany, breza → jesenné; ~4 % sú suché stromy. Jabloň zostáva stará (má jablká).
- Vietor: variant B má korunu posunutú o 1 px. Po vyrúbaní ostane nový peň.

## Krok 39 – budovy z AI obrázkov (2. dávka)
- Nové sprity: krčma, kováčňa (slamená), studňa, stajňa, sýpka, strážna veža, mlyn + lopatky, zrub drevorubača. Zosvetlené (gama) a o chlp teplejšie, aby ladili s hlavnou budovou; paleta 48 farieb.
- bldSpr(kind) + BLD_SPR (svetlá, dym, os lopatiek v pixeloch spritu); bldTex použije sprite, ak existuje, inak starú kresbu. Lopatky mlyna = sprite otáčaný v 4 snímkach.
- Domčeky v Dev World: zrubový štýl = zrub drevorubača, hrazdený a kamenný = chalúpka (otočenie B zrkadlovo).
- Zostáva po starom: lom, pole, kurín, chata drevorubača v Novej hre, jablone, kríky, ploty, postavy.

## Krok 39.1 – čisté výrezy a lepšie tiene
- Biele fľaky preč: väčšie biele plochy vnútri obrysu (medzi stĺpmi, pod prístreškom, pri balkóne) sú teraz priehľadné; drobné svetlé pixely stmavené. Prerobené všetky budovy (hlavná budova, chalúpka, sklad aj 2. dávka).
- Tieň budov: silnejší (alfa .4), dlhší smerom vľavo dole (slnko vpravo hore), jemne zmäkčený + tmavá kontaktná plocha pod celým pôdorysom, aby budova „sedela“ na zemi.

## Krok 40 – tmavšia zem, balvany, podrast
- Tráva ešte tmavšia a menej sýta (podľa trávovej dlaždice z Gemini).
- Ložiská kameňa/železa/zlata = balvan zo spritu (fitSpr drží staré body ukotvenia), vyťažené = kôpka kameňov.
- Podrast: ~340 kríkov, papradí, suchej trávy, kameňov a polien rozhádzaných po tráve (hustejšie pri lese), len vzhľad.

## Krok 41 – postavy z AI obrázkov
- Nový režim postáv CHAR_MODE 'spr' (predvolený, keď sú sprity): osadník (3/4 spredu a zozadu, 3 snímky chôdze, sekanie sekerou, sedenie), osadníčka (beard: false → žena), Keeper na koni (kôň zo spritu + horná časť Keepera).
- Plátno 32×96 / 92×160 s rovnakým zlomkom ukotvenia ako staré postavy, HD 2 → nič iné v hre sa nemenilo.
- Farba oblečenia podľa palety osadníka (jemný nádych tuniky), aby sa dali rozlíšiť.
- Zostáva po starom: Keeper v jaskyni, lavičky, ohnisko, mrazák, fakle, ploty.

## Krok 42 – postavy kreslené ručne v jednotnom štýle
- AI postavy zrušené (boli malé, nečitateľné, kôň cúval). Nová drawChar2 (32×48, HD 2): realistické proporcie, malá okrúhla hlava, 3 tóny na materiál, svetlo sprava zhora, tlmené farby, výberový obrys. Muž s bradou/fúzmi, žena so šatkou, sukňou a zásterou. Chôdza 4 snímky, práca so sekerou (2 snímky), sedenie.
- CHAR_SC .75 → .85 (lepšie vidno). Osadníci chodia rýchlejšie (voľno .5 → .72, práca .9 → 1.15).
- Keeper na koni: pôvodná kresba, o chlp menšia a tlmenejšia (muteRider).
- Drevo všetkých starých kresieb (lavičky, ohnisko, fakle, ploty, vozíky…) prefarbené na zvetrané šedohnedé ako na spritoch (WOOD_FIX v palFix).
- Starý vzhľad postáv sa dá zapnúť cez dw-gfx {oldpx:true}.

## Krok 42.1 – postavy v pixeloch sveta
- Postavy boli jemnejšie ako zvyšok sveta (2 pixely postavy na 1 pixel sveta). Teraz lowChar: detailná kresba 32×48 sa zmenší na 16×24 (priemer 2×2), HD 1 a CHAR_SC 1 → 1 pixel postavy = 1 pixel budovy/stromu, rovnaké „rozpixlovanie“ ako sprity.
- Keeper na koni rovnako v 1× mierke, zmenšený s vyhladením a tlmený.

## Krok 43 – jednotné rozlíšenie všetkých spritov
- Meranie ostrosti (priemerný rozdiel susedných pixelov): 1. dávka budov ~18–20, 2. dávka ~11–15 (pôsobila „rozmazane“, ako nižšie rozlíšenie), stromy ~10–14.
- Všetky sprity (budovy, stromy, podrast, balvany) prešli rovnakým spracovaním: doostrenie na spoločný cieľ (budovy ~17,5, stromy ~15), zjednotený jas budov a JEDNA spoločná paleta 64 farieb (skript /tmp/claude-0/spr/norm.py).

## Krok 44 – drobnosti z AI obrázkov
- Nové sprity (prešli jednotným spracovaním norm.py): kurín, válov so senom, lavička z polena, ohnisko s kruhom kameňov, truhla s ľadom (mrazák), lom so žeriavom (budova Lom), fakľa (kôš bez plameňa – plameň pridáva hra len v noci, TORCH_FY), fúrik s drevom (nosič), ložisko zlata (oreGold, nd.tex pri dorastaní).
- Ohnisko: maľovaný oheň + jemne menší animovaný plameň navrchu.
- Nepoužité: plot a bránka (nie sú v uhle 2:1, nesedeli by na hrany políčok), jaskyňa a most (sú súčasťou terénu, treba ich robiť spolu s terénom).

## Krok 45 – tmavá voda ako v AoE2
- Voda prefarbená z jasnej tyrkysovej na tmavú modrozelenú (5 hĺbok), pena pri brehu sivozelená, trblietanie slabšie.
- Piesok, okraj sveta (trávnatý lem, hlina, kamene) stlmené do zemitých tónov.

## Krok 46 – útulná osada, polia a drobnosti z AI, Keeper v pixeloch
- Rozloženie Dev World: domčeky v kruhu okolo dláždeného nádvoria s ohňom (22,24) a studňou; krčma, sýpka, kováčňa južne, stajňa západne, veža a mlyn (pri rieke) východne. CAMPFIRE pre Novú hru ostáva (21,27).
- Prechod uložených hier: budovy zo starého seedu (SEED_OLD) sa pri prvom načítaní presunú na nové miesta (seed3), vlastné stavby hráča ostanú. Fakle nové pozície (devworld-torches3). Domov obyvateľov = políčko pred ich domom.
- Na miestach budov osady nevyrastú osamelé stromy (RESERVED).
- Nové sprity: jabloň s jablkami (TREE_V.apple), krík s bobuľami / bez bobúľ, pšeničné pole (aj budova Pole, bez tieňa – flat), zasiate pole so strašiakom, zeleninové pole, kopa sena, drevo, debny s vrecami, sudy (DEV_PROPS – 8 drobností po osade).
- Keeper na koni: realistická kresba zmenšená 4× na pixely sveta (pixDown) – rovnaký štýl ako budovy.
- Ovce, sliepky, cvičné figuríny stlmené (muteC). Jasnozelené okraje vyvýšených políčok (aj pri moste) stmavené.
- Nepoužité: druhá studňa (máme), mólo (zatiaľ nie je kam dať).

## Krok 47 – kino režim ako film
- Namiesto jedného kolísania tam a späť sa striedajú náhodné zábery (nikdy 2× rovnaký typ po sebe): prelet medzi dvoma miestami (11–16 s), sledovanie náhodnej postavy (9–15 s), detail budovy s jemným pohybom (7–10 s), celok osady z diaľky (10–14 s).
- Pohyb je plynulý: kamera sa v kine nezaokrúhľuje na celé pixely (cam.roundPixels = false), pohyb s plynulým rozbehom a dobehom.
- Priblíženie sa mení len pri strihu (stmievačka), počas záberu ostáva celé číslo → pixely sú ostré. Blízky ďalší záber = plynulý presun bez strihu.

## Krok 48 – upratané UI
- Pravý stĺpec: z 9 tlačidiel (MENU, ZVUK, ⚙, STRED, MESTO, KINO, VÝBAVA, +, −) ostali 3 na mobile: ☰ Menu, ◎ kamera späť, Mesto/Hrdina (+ a − len na počítači).
- Nový panel Menu (☰): rýchle dlaždice Kino, Výbava, Zvuk, Deň/Noc, Celá obrazovka, Hlavné menu; potom Zobrazenie (veľkosť ovládania, panel úloh, vývojárske tlačidlá) a zbaliteľná sekcia „Grafika a efekty“. Kino/Výbava/Celá obrazovka panel zatvoria.
- Horný štítok: čas, rýchlosť, Duch, Vek v jednom riadku (NOC prešla do Menu).
- Spodný panel (mesto) nižší, ikona a počet vedľa textu.
- Hrdina na výšku: suroviny v jednom pruhu hore, úlohy pod časom, ovládanie a Osadníci/Úlohy/Stavať v jednom stĺpci vpravo (nič sa neprekrýva).
- Menu na širokej obrazovke = panel vpravo (380 px), na mobile cez celú šírku hore.

## Krok 49 – jedno slnko, pokojná zem
- Slnko pre celú hru: zľava hore (tak ho nakreslila väčšina budov z Gemini). Všetky sprity osvetlené sprava (hlavná budova, stromy, kurín, seno, debny, ložiská, polia, ohnisko, mrazák, fakle…) sú zrkadlovo otočené (norm.py meria jas ľavej a pravej strany). Svetlá hlavnej budovy zrkadlené.
- Tiene všetkého smerujú doprava dole: budovy (sprPack), postavy (uhol -52), stromy, balvany, kríky, drobnosti – vrhaný tieň zo siluety (castSh/shTex) namiesto starých okrúhlych fľakov. Náhodné zrkadlenie drobností a podrastu zrušené.
- Budovy zjednotené: rovnaký kontrast a sýtosť (medián všetkých).
- Zem: preč tmavé machové a blatové fľaky (pliesli sa s tieňmi), menej veľkých škvŕn, slabšie tiene mrakov. Štrk už len ako námestie okolo ohniska (PLAZA). Blato pred vchodmi (hlavná budova, sklad, ohrady, stajňa, kováčňa, mlyn, sýpka, krčma, lom). Cestičky medzi domami si ľudia vyšliapu sami.

## Krok 50 – rovnaká ostrosť, zem bez pruhov
- Ostrosť sa meria nezávisle od kontrastu (|laplace| / rozptyl jasu). Predtým budovy 1,13 (chalúpka – rozmazaná) až 2,48 (zrub – ostrý). Teraz všetko na medián skupiny (budovy ~1,55, rozptyl 1,48–1,65): rozmazané sa doostria, príliš ostré sa jemne rozmažú. Stromy a drobnosti tiež každá skupina na svoj medián (norm.py).
- Zrušené tiene oblakov (staré podlhovasté pixelové aj nové mäkké) – aj pre staré uloženia. Ťahy štetcom na tráve menšie a okrúhlejšie.

## Krok 50.1 – kratšie tiene
- Tiene budov a stromov boli príliš dlhé a ploché (vyzerali ako pruhy na zemi). Teraz sú asi o polovicu kratšie, mäkšie a slabšie.

## Krok 50.2 – preč všetky pruhy na zemi
- Zrušené úplne: tiene oblakov (oboje) a ranná hmla (podlhovasté fľaky), aj zo starých uložení a z nastavení. Veľké škvrny v tráve ešte slabšie.

## Krok 50.3 – bez vrhaných tieňov
- Tmavé pásy pod budovami boli vrhané tiene budov. Zrušené: budovy majú len mäkký tmavší fľak priamo pod pôdorysom, stromy a kamene len malý tieň pri päte.

## Krok 51 – farebné zjednotenie (cozy/melancholické)
- Tráva prerobená: menej sýta, tmavšia, teplá olivovo-hnedá (už nie rozprávková zelená). Ťahy štetcom a stebielka v rovnakých tónoch.
- Osadníci teplejší (viac červenej a žltej, menej modrej).
- Pod budovami a okolo nich (~0,6 políčka) štrk alebo blato podľa typu: hlavná budova, lom, mlyn, veža, studňa = štrk; stajňa, sýpka = blato; sklad, domčeky, kováčňa, krčma, chalupy = mix. Štrk celkovo teplejší a tmavší, aby ladil s budovami.
- Poučenie: //-komentár v strede jednoriadkového kódu zakomentoval zvyšok riadku (hra nenaštartovala) – opravené, pravidlo platí.

## Krok 52 – okraj lesa a brehu
- Okraj lesa sa rozpadá: na okraji lesa redšie stromy (45 %→90 % hlbšie), pred lesom viac osamelých stromov (až 3,5 políčka von, čím bližšie, tým hustejšie).
- Zem pod lesom plynulo tmavne podľa spojitej vzdialenosti (forestD na úrovni pixelu), nie po políčkach.
- Breh: tráva zarastá do piesku nepravidelne, zubatý okraj po políčkach zmizol. Rozhranie voda/piesok zatiaľ po políčkach.

## Krok 53 – verzie a zmeny na úvode a loadingu
- Dole na loading obrazovke aj na úvodnej obrazovke je zbalený zoznam „Verzie a zmeny“ (najnovšia hore, ku každej verzii max. 4 body).
- Kým je zoznam otvorený, loading nezmizne (svet čaká, kým ho zatvoríš).
- Zoznam sa generuje z GAME.md skriptom clog.py pri každom kroku.

## Krok 54 – rieka, jaskyňa, skaly (AI sprity)
- Nové sprity: vchod do jaskyne s drevenými podperami (na mieste starého), skalné bralá pri okraji lesa (7 ks), 34 machových kameňov na brehu, trstina, mólo s loďkou pri rieke pod mlynom.
- Skaly, plošina pri jaskyni a most stlmené do tmavosivej, bez jasnozeleného machu.
- Nepoužité zatiaľ: kamenný most z listu (most má mechaniku opravy, prerobím ho zvlášť).

## Krok 54.1 – jaskyňa späť
- Sprite jaskyne z AI odstránený (nesedel do útesu), ostal pôvodný vchod v skale.

## Krok 55 – breh, kopce, zlato
- Rozhranie voda/piesok nepravidelné (šum v pixeloch), už nie čisté zuby po políčkach.
- Svahy kopcov: tlmenejšia hlina a tráva na hrane, svetlé lemy na zadných hranách vyvýšených políčok stmavené (už nesvietia ako čiary).
- Ložiská zlata menej žiarivé (sýtosť a jas dole).

## Krok 56 – bojové techniky Keepera (podľa videa)
- Rozbor videa (arthurmunozanimation, 3 triedy): ťažká kosa = otočka 360° + dopad na zem; ľadové kopije = skok zhora s dopadom + výpad; bojovník = úhyb kotúľom a rozrážanie zeme. Z toho 5 pohybov Keepera, rovnaké v Dev World (figuríny) aj v jaskyni (príšery).
- Úder ťuk = 3-kombo: Sek, Sek, KOSA (otočka 360°, zasiahne všetko okolo, väčšie dmg). Okno komba 0,8 s.
- Úder podrž (0,4 s, tlačidlo bliká, Keeper sa rozžiari) a pusti = DRVIVÝ ÚDER: dopad palicou pred seba, praskliny, otras obrazovky, veľké dmg, príšery odhodí a omráči.
- Oheň ťuk = ohnivá guľa (ako doteraz). Oheň podrž a pusti = OHNIVÝ DOPAD: Keeper vyskočí a dopadne na najbližšieho nepriateľa (do 5 políčok), kruh ohňa, otras, dmg okolo. CD 4 s.
- ÚHYB (nové tlačidlo namiesto Beh; Shift ťuk; v jaskyni Shift): rýchly úskok v smere pohybu, tieňové kópie za ním, chvíľu nezraniteľný. CD 0,9 s.
- Beh: joystick na doraz (>86 %) alebo Shift podržaný. Nad tlačidlami sa na chvíľu ukáže názov pohybu (Sek / Kosa / Drvivý úder / Ohnivý dopad / Úhyb).
- Príšery v jaskyni majú odhodenie (knockback) podľa sily úderu; po drvivom údere a dopade sú 1,2 s / 0,8 s omráčené.
- Čísla v MOVES (sekcia BOJ) – ľahko sa ladia. Pripravené pre dungeon: nepriatelia s telegrafovaným útokom, na ktorý sa dá reagovať úhybom.

## Krok 57 – dungeon s poschodiami a Strážca hlbín
- Jaskyňa = dungeon s poschodiami. Po vyčistení poschodia sa objavia schody hlbšie (vpravo); životy sa prenášajú. Hore vľavo / tlačidlo Von = návrat do dediny. Ukladá sa najhlbšie poschodie (WORLD.deep), na obrazovke „Poschodie N · najhlbšie X“.
- Poschodia 1–4: 1 slizy+chrobáky, 2 + kostlivci, 3 + šaman a truhla, 4 viac kostlivcov a šamanov. Poschodie 5 = BOSS (+ truhla). Potom cyklus pokračuje ťažšie (+50 % životov, viac príšer, šaman strieľa 3 strely).
- Kostlivec s mečom: priblíži sa, NAPRIAHNE sa (červený výsek 0,55 s), potom výpad. Dá sa uhnúť alebo prerušiť drvivým úderom (omráči).
- Šaman: drží odstup, kúzli (fialový kruh), strieľa strely. Na neho ohnivý dopad.
- STRÁŽCA HLBÍN (70 životov, pruh hore): opakuje 3 naučiteľné útoky, každý s výkrikom a varovaním:
  · DUPOT! – červená elipsa okolo neho 1 s → dopad (uteč z elipsy / úhyb).
  · NÁPOR! – červená čiara k hráčovi 0,85 s → rozbeh; keď narazí do steny, je 1,8 s OMRÁČENÝ (modrý) a berie dvojnásobné poškodenie.
  · KRUH DUŠÍ! – kruh svetiel → 10 striel do všetkých strán (prekĺzni medzerou / úhyb).
  · Pod 50 % životov vyvolá 2 kostlivcov („Vstaňte!“).
- Odmeny: kostlivci železo, šamani zlato, boss 6 železa + 5 zlata, truhla po bossovi vždy nález do skrýše + suroviny + výbava. Úspech „bosses“.
- Varovania útokov sú nad tmou, vidno ich vždy.

## Krok 58 – obnova mosta, prístav a krajšia rieka
- Most je prvá veľká stavba na obnovu, v 3 etapách (ťukni na most → tlačidlo etapy). Každú etapu postaví voľný osadník:
  1. Lešenie – 20 dreva: drevené lešenie s kladkou okolo prepadnutého stredu.
  2. Kamenný oblúk – 30 kameňa, 10 dreva: most je priechodný (ložiská a jaskyňa za riekou), na koncoch svietia lampáše.
  3. Prístav – 25 dreva, 15 kameňa, 4 železa: mólo, žeriav, bedne a sudy, lampáš, priviazaná loďka a rybárska loďka, ktorá sa plaví po rieke. Rybár prinesie každé ráno 4 ryby (jedlo).
- Nový obrázok mosta (dva kamenné oblúky) v 3 podobách: ruina so zrúteným stredom a troskami vo vode, lešenie, opravený most s novými kameňmi v strede.
- Rieka a more: breh je plynulá krivka namiesto schodíkov po políčkach, hĺbka plynule tmavne, pri brehu svetlá pena a mokrý piesok, vo vode jemné prúdy. Mriežka, výšky a chodenie ostali po políčkach.
- Starý save s opraveným mostom pokračuje od etapy Prístav. Nový úspech „Prístavník“, prístav dáva body do skrýše.

## Krok 59 – menu, klikanie a tlačidlá ako v AoE2
- Hlavné menu: tlačidlá Nová hra, Dev World a Nastavenia sú vycentrované a majú väčšie písmo.
- Ťuknutie na obyčajný terén (tráva, cestička, piesok, voda, kopec) už neotvára žiadne okno.
- Budovy majú malý panel priamo nad budovou ako v AoE2: názov a štvorcové tlačidlá (Zbúrať, Skrýša, Vstúpiť, Etapa mosta, Info). Popis sa ukáže až po ťuknutí na Info.
- Veľké balvany sa dajú označiť a vyťažiť. Je to veľké ložisko kameňa so 6 ťažbami a po čase dorastie.
- Sklad má pôdorys 6 × 4 v smere budovy, takže obrázok, mriežka a tieň už sedia na sebe (v Novej hre aj v Dev World).
- Tráva je tmavšia a tlmenejšia, s veľkými škvrnami, aby lepšie sedela k melancholickej nálade sveta.

## Krok 60 – zvuková krajina
- Celý zvuk je prerobený. Stále je všetko generované v hre (žiadne súbory). Zvuk je priestorový: každé miesto počuť z tej strany, kde je na obrazovke (stereo), zblízka jasne, z diaľky tlmene a s ozvenou.
  · Priblížené: hneď počuješ to jedno miesto a jeho rytmus – kováčňa klepe kladivom, mlyn vŕzga a šuštia mu krídla, pri studni rinčí reťaz a špľachne vedro, v stajni fŕka kôň, ovce bečia, sliepky kotkodákajú, v krčme štrngajú poháre a večer sa tam smejú, na veži pleská zástava, pri rieke šumí voda a špľachne ryba, v lese sa občas ozve vták. Oheň hučí potichu a praskne len občas.
  · Stred: celá dedina naraz, každé miesto tichšie.
  · Oddialené: tichý vzduch a jemná vrava dediny z diaľky, žiadny hukot.
- Príroda: vtáky len občas (štebot, trilkovanie, drozd, vrana, ráno kukučka). V noci sova, cvrčky v dávkach a žaby pri vode. Pri mori čajky. Vietor prichádza v nárazoch a rozhýbe aj lístie a mlyn.
- Plánovač púšťa zvuky po jednom s prestávkami, najviac dva naraz, ten istý zdroj sa neopakuje hneď. Nikdy nejde všetko naraz.
- Zvon na hlavnej budove o 7:00, 12:00 a 18:00. Ráno zakikiríka kohút. V noci občas zabreše pes.
- Jaskyňa a pivnica majú vlastnú atmosféru: dutý vietor, hlbina, kvapkanie, občas hrmot. Boj má zvuky: švih, otočka, zásah, drvivý úder, ohnivá guľa, ohnivý dopad, úhyb, zranenie, smrť príšery, rev bossa, strely, truhla, schody.
- V menu je posuvník Hlasitosť (pamätá sa). Zvuk sa stlmí, keď hra nie je na obrazovke.
- Hudba (3 skladby na výber) príde v ďalšom kroku.

## Krok 61 – profesie osadníkov a nové menu Osadníci
- Každý osadník má profesiu: Voľný, Drevorubač, Kameník, Zberač alebo Baník. Profesia platí natrvalo (uloží sa), osadník ju cez pracovný deň (8:30–17:00) sám robí: drevorubač rúbe najbližšie stromy, kameník láme kameň (aj veľké balvany), zberač zbiera bobule a jablká, baník ťaží železo a zlato (za mostom až po oprave).
- Voľní: v Novej hre pomáhajú tam, kde čoho je najmenej; v Dev World žijú bežný deň.
- Menu Osadníci (prerobené): hore prehľad profesií s počtom a tlačidlami − / + (ako rozdelenie robotníkov v AoE2), pod tým zoznam ľudí – ťuknutím na meno skočíš na osadníka, ťuknutím na profesiu ju zmeníš (5 tlačidiel). Stáli obyvatelia (Keeper, nosič, drevorubač z chaty) sú zvlášť.
- Karta osadníka ukazuje jeho profesiu.
- Plán budov (dohodnuté): budovy ako v AoE2 = odkladisko + jednorazové vylepšenia natrvalo. Sklad zvýši kapacitu surovín (suroviny nebudú neobmedzené). Sýpka sa spojí s mlynom. Studňa bude dekorácia. Strážna veža bude chrániť pred zriedkavými útokmi príšer z jaskyne a dungeonov.

## Krok 62 – kapacita skladu, odkladiská a premenovanie osadníkov
- Suroviny už nie sú neobmedzené. Zmestí sa: hlavná budova 60 + sklad (I: 100, II: 250, III: 500) z každej suroviny. Jedlo navyše +60 za každý mlyn. Pod číslom suroviny je tenký pruh, ako je sklad plný; plný sklad je červený a hra raz za čas upozorní.
- Sklad sa dá rozšíriť v jeho paneli (Rozšíriť): II za 40 dreva a 20 kameňa, III za 80 dreva, 60 kameňa a 5 železa.
- Odkladiská ako v AoE2: osadník nesie suroviny na najbližšie miesto – sklad a hlavná budova berú všetko, mlyn jedlo, lom kameň a rudu, chata drevorubača drevo. Kam budovu postavíš, rozhoduje o tom, ako rýchlo sa pracuje.
- Sýpka je spojená s mlynom (mlyn má sýpku, sýpka sa už nestavia; staré sýpky fungujú ako mlyn).
- Panel budovy má riadok, na čo je dobrá (napr. „odkladisko jedla · +60 miesta na jedlo“).
- Osadníka sa dá premenovať: Osadníci → ťukni na jeho profesiu → napíš meno → Premenovať. Meno sa uloží.

## Krok 63 – vylepšenia v budovách (ako v AoE2)
- Budovy majú vylepšenia: kúpiš raz v paneli budovy a platia natrvalo (uloží sa). Hotové vylepšenie má zelenú fajku. Info v paneli vypíše, čo ktoré robí.
  · Hlavná budova: Fúrik (50 dreva, 40 jedla) – z každej cesty +1 surovina. Tkáčstvo (60 jedla, 40 dreva) – osadníci chodia o 15 % rýchlejšie.
  · Chata drevorubača: Lepšia sekera (40 dreva, 20 kameňa) – stromy o 25 % rýchlejšie. Píla (90 dreva, 40 kameňa, 3 železa) – z každého stromu +1 drevo.
  · Lom: Kamenárstvo (50 dreva, 30 kameňa) – kameň o 25 % rýchlejšie. Šachta (80 dreva, 80 kameňa, 2 železa) – z rudy +1 železo/zlato, v kameni častejšie železo.
  · Mlyn: Konský záprah (60 dreva, 50 jedla) – polia a mlyn o 30 % rýchlejšie. Striedanie plodín (100 dreva, 80 jedla, 2 železa) – zberači +2 jedla z cesty.
  · Kováčňa: Kovaný meč (4 železa, 20 dreva) – Keeper +1 poškodenie v jaskyni. Krúžková zbroj (6 železa, 20 kameňa) – Keeper +4 životy.
  · Stajňa: Ťažné kone (60 jedla, 40 dreva) – nosič Ondro o 40 % rýchlejší.
- Panel budovy: najprv hlavná akcia, potom vylepšenia, Info a Zbúrať na konci.

## Krok 64 – nájazdy, obchodná loď a nekonečná hra
- Hra nemá koniec ani víťazstvo. Svet ostáva navždy (uložený), bossovia sú stále silnejší.
- Nájazdy: po oprave mosta raz za 4–7 dní v noci (21:30–23:30) vyliezu z jaskyne príšery (sliz, chrobák, kostlivec) a idú k skladu. Keď tam dôjdu, ukradnú kus jedla, dreva a zlata. Zastaviť ich môžu strážne veže (strieľajú šípy do 9 políčok) a Keeper (údery, ohnivá guľa). Kostlivec občas nechá železo. S každým dňom je ich viac a sú silnejšie. Úspech „Obranca dediny“.
- Obchodná loď: po dokončení prístavu pripláva každý tretí deň (8:00–18:00). Ťukni na prístav: predať drevo, kameň alebo jedlo za zlato, kúpiť železo alebo jedlo. Každý obchod najviac 3× za návštevu. Keď loď nie je, panel ukáže, kedy príde. Úspech „Kupec“.
- Nekoneční bossovia: každé 5. poschodie je boss a každý ďalší je oveľa silnejší (životy ×1,9 za cyklus, viac poškodenia, rýchlejší, iná farba): Strážca hlbín, Pán kostí, Kráľ mŕtvych, Prastarý z hlbín, Hladný tieň, Ten, čo nespí… a potom II, III… Neskôr sú prakticky nezabiteľní – rekord je, kam sa dostaneš.
- Míľniky osady (v Úlohách): oprav most, prístav, Doba kamenná, Doba železná, poraz bossa na 10. poschodí, Div sveta. Pod nimi rekordy: najhlbšie poschodie, porazení bossovia, najsilnejší porazený, odrazené nájazdy. Karta úloh hore ukazuje ďalší míľnik.
- Div sveta „Plameň predkov“ (3×3, 300 dreva, 250 kameňa, 60 zlata, 20 železa, stavia sa dlho): obrovský obelisk s večným ohňom. Odomkne sa v Dobe železnej po porážke bossa na 10. poschodí. Je to najväčšia stavba, hra po nej pokračuje.

## Krok 65 – UI v štýle AoE2
- Horná lišta ako v AoE2: kamenný pás na celú šírku so surovinami (ikona, číslo, pod ním tenký pruh naplnenia skladu) a vedľa deň a čas, rýchlosť, vek a duch osady. Na mobile na výšku dva riadky, na šírku jeden.
- Pod lištou úzky riadok „▸ ďalší míľnik“ s počtom úloh – ťuknutím otvoríš Úlohy a úspechy. Veľká karta úloh je preč.
- Spodný panel ako v AoE2: drevený pás na celú šírku so štyrmi tlačidlami Osadníci, Stavať, Úlohy a Menu (ikony s popisom, zlatý rám keď je otvorené). Suroviny už nie sú dole.
- Pravý stĺpec má len dve tlačidlá: kamera späť (terč) a prepínač Hrdina/Mesto s ikonou. Všetky tlačidlá v hre majú rovnaký vyrezávaný drevený štýl so zlatým lemom.
- Panely (Osadníci, Stavať, Menu, hlásenia) majú rovnaký drevený rám a pixelové písmo nadpisov. Režim hrdinu: spodný panel sa zmení na stĺpec ikon vpravo, aby nezavadzal joysticku.
- V jaskyni sa horná lišta skryje; miestnosť je na mobile v strede obrazovky (predtým bola v rohu).

## Krok 66 – nahrávky lesa, rieky, zvona a rána
- Do hry pribudli štyri nahrávky (zmenšené, aby hra ostala jeden súbor): les, rieka, kostolný zvon a ranný motív.
- Les a rieka hrajú ako plynulé slučky bez švu, veľmi potichu v pozadí. Prelínajú sa pomaly (1–2 s), takže pri prechádzaní kamerou nič necvaká ani sa neprepína. Rieku počuť, len keď si pri nej; les, keď si pri lese. Z výšky ostane len jemný vánok a slabý náznak lesa.
- Zvon na hlavnej budove (7:00, 12:00, 18:00) je teraz skutočný kostolný zvon. Ráno o 6:00 zaznie krátky ranný motív.
- Jaskyňa má stále vlastnú atmosféru, ktorá sa načíta len v nej.
- Horná lišta na mobile: druhý riadok (deň a čas vľavo, rýchlosť, vek a duch vpravo) je zarovnaný na celú šírku.

## Krok 67 – ďalšie nahrávky, pokojnejšia kamera, auto aim
- Nové nahrávky (zmenšené slučky bez švu): oheň, vrava ľudí, temná atmosféra dungeonu a hudba bossa.
  · Oheň je oveľa tichší a počuť ho len pri ohnisku (starý syntetický oheň a praskanie sú preč).
  · Vrava ľudí: pri krčme, pri hlavnej budove cez deň a večer pri ohni; z výšky jemne celé mesto naraz.
  · Dungeon: temná atmosféra hrá len v jaskyni (v pivnici veľmi potichu), v dedine sa nenačíta.
  · Hudba bossa hrá len kým boss žije, potom pomaly stíchne.
- Obrazovka sa pri útokoch už skoro netrasie (otrasy znížené na zlomok, pri vlastných útokoch len jemný náznak).
- Nočná tma má okraj navyše, takže pri rýchlom behu alebo pohybe kamery už na bokoch nevidno deň.
- Auto aim: Keeper sa pri údere a drvivom údere sám otočí k najbližšiemu nepriateľovi (príšery z nájazdu majú prednosť pred panákmi). Keď je cieľ do ~4,5 políčka, Keeper k nemu urobí rýchly výpad a hneď udrie. Funguje v dedine aj v jaskyni (tam výpad sleduje pohybujúcu sa príšeru). Úder má o niečo väčší dosah.

## Krok 68 – čistejšie okná, len jedno naraz
- Naraz je otvorené len jedno okno: keď otvoríš Osadníkov, Stavať, Menu alebo ťukneš na budovu, ostatné sa samé zavrú. Ťuknutie na mapu zavrie otvorené okno (aj Menu).
- Pri stavaní sa okno budovy aj zoznam Stavať zavrú a ostane len úzka lišta „ťukni, kam postaviť“ hore pod míľnikom (predtým sa na mobile roztiahla cez celú obrazovku).
- Okná, panely a tlačidlá sú plné (nepriesvitné), mapa už cez ne nepresvitá. Menu a lišta stavania majú rovnaké drevené tlačidlá ako zvyšok hry a sú vždy nad bočným stĺpcom.
- Chata drevorubača v Novej hre má správny obrázok (predtým sa namiesto nej ukázal čierny štvorec).
- Nastavenie „Panel úloh v rohu“ sa volá „Riadok s míľnikom hore“.

## Krok 69 – oprava „zaseknutej“ mapy a jasnejšie chýbajúce suroviny
- Oprava: niekedy si hra myslela, že na obrazovke ostal ležať prst (napr. po ťuknutí na tlačidlo v okne). Potom ťahanie jedným prstom mapu nepresúvalo, ale približovalo a oddiaľovalo. Hra teraz sama počíta skutočné prsty na obrazovke a „zabudnutý“ dotyk zahodí – jeden prst vždy posúva mapu, dva prsty približujú.
- Keď na niečo nemáš suroviny (etapa mosta, budova, vylepšenie, sklad, obchod), hláška presne napíše, čo chýba, napr. „Chýba ešte: 12 kameňa (cena: 30 kameňa · 10 dreva)“.
- Pripomienka cien mosta: Lešenie 20 dreva · Kamenný oblúk 30 kameňa + 10 dreva · Prístav 25 dreva + 15 kameňa + 4 železa.

## Krok 70 – hlásenia vľavo hore, na šírku bez spodnej lišty, krajšie ovládanie
- Hlásenia (úspechy, noví osadníci, nájazdy…) sú malé a kompaktné vľavo hore pod míľnikom, najviac 4 naraz, a ostanú dlhšie (6,5 s), aby sa dali prečítať. Prídu a odídu plynulo zboku.
- Na mobile na šírku: spodný panel zmizne a jeho štyri tlačidlá (Osadníci, Stavať, Úlohy, Menu) sú malé ikony vpravo v hornej lište – ako menu v AoE2. Dole je voľno pre mapu, joystick a útoky. Okná (Osadníci, Stavať…) sa na šírku otvárajú vpravo, mapa ostane vidieť.
- Ovládanie hrdinu v štýle hry: okrúhle drevené tlačidlá so zlatým lemom (Úder väčší so zlatým, Oheň s ohnivým lemom), bez klávesových skratiek na mobile. Joystick je bronzový kruh s tmavým podkladom.
- Opravené prepočty výšky lišty pri zmenšenom UI (riadok s míľnikom sa už neschová pod lištu). Počty na tlačidlách dole sú v malom odznaku, neprekrývajú text.

## Krok 71 – úvod pre nového hráča + hra na GitHub Pages
- Nová hra začína krátkym návodom (7 krokov) v drevenom okienku dole: Osadníci → pridaj drevorubača → Stavať → postav chatu drevorubača pri lese → ťukni na hlavnú budovu (vylepšenia) → riadok s míľnikom. Každý krok čaká, kým to naozaj urobíš, a tlačidlo, na ktoré treba ťuknúť, zlato bliká. Dá sa kedykoľvek preskočiť; v Menu je tlačidlo Návod na zopakovanie.
- Hra žije aj mimo Claude na GitHub Pages: https://offthewallhack.github.io/usage-of-empires/ (repozitár OffTheWallhack/usage-of-empires). Každý nový krok sa nahrá aj tam.

## Krok 72 – hra pre hráčov: deň ×1, vyššie ceny, plynulejší mobil, ikona na plochu
- Nová hra beží vždy normálnou rýchlosťou ×1. Tlačidlá rýchlosti a preskočenia noci sú len v Dev World (na testovanie).
- Keďže sa v hre nedá zomrieť, postup je dlhší: v Novej hre stojí všetko oveľa viac.
  · Budovy ×3 (napr. chata 60 dreva, krčma 90 dreva + 50 kameňa, píla 225 dreva + 100 kameňa + 8 železa), div ×1,5 (450 dreva, 375 kameňa, 90 zlata, 30 železa).
  · Vylepšenia ×2,5, sklady ×2 (Sklad II 80 dreva + 40 kameňa, Sklad III 160 dreva + 120 kameňa + 10 železa), veky ×2, dekorácie ×2.
  · Most ×3: Lešenie 60 dreva · Kamenný oblúk 90 kameňa + 30 dreva · Prístav 75 dreva + 45 kameňa + 12 železa.
  · Chata drevorubača na začiatku potrebuje 24 dreva.
  · Dev World má staré (lacné) ceny.
- Mobil: hra sa kreslí najviac v dvojnásobnom rozlíšení (predtým až trojnásobnom) – menej záťaže, plynulejší chod a menej zahrievania, obraz stále ostrý.
- Ikona na plochu: keď si stránku na GitHub Pages uložíš na plochu telefónu (Safari: Zdieľať → Pridať na plochu, Chrome: ⋮ → Pridať na plochu / Inštalovať), má ikonu s logom hry a názov „Empires“. Na Androide sa otvára na celú obrazovku ako aplikácia.

## Krok 73 – oprava okna staveniska + chodníky pod všetkými
- Oprava: okno rozostavanej budovy (napr. chata drevorubača – staveniško) sa už nenaťahuje cez pol obrazovky. Je malé a stojí nad stavbou so šípkou, ako okná ostatných budov. Rovnako všetky ostatné jednoduché okná (osadník, staveniská…).
- Hláška pri položení chaty drevorubača ukazuje správnu cenu (24 dreva).
- Chodníky sa vychodia pod všetkými – osadníci, drevorubači, nosič aj Hrdina. Nosič s fúrikom ušliape len o trochu viac (2×, predtým 3×), takže chodník nevznikne len za fúrikom.
- Cestička rastie pomaly a postupne (4 štádiá: 6 / 18 / 45 / 100 krokov) a keď tadiaľ nikto nechodí, pomaly zarastie.
- Ľudia si radšej vyberajú už trochu ušliapanú trávu (aj skôr, než je vidno prvé štádium), takže sa chôdza zbieha do pár prirodzených chodníkov tam, kade naozaj často chodia.
- Nové farby: tmavšia hnedá hlina, v strede vychodeného chodníka ešte tmavšia, sem-tam kamienok, okraj je suchá olivová tráva (predtým svetlá oranžová hlina a jasne zelený lem).

## Krok 74 – menej pamäte a záťaže (proti zasekávaniu na mobile)
- Hľadanie príčiny: samotná logika hry (osadníci, cesty, úlohy) zaberie len okolo 1 ms za snímku, takže zasekávanie robí najmä pamäť a grafika. Hra mala v pamäti ~70 MB zvukov a ~80 MB obrázkov mapy, čo je na telefóne veľa.
- Zvuky: nahrávky sa načítajú po jednej s pauzou (predtým všetky naraz po prvom ťuknutí). Ukladajú sa mono a v nižšej kvalite (zvuky okolia sú aj tak tlmené). Hudba bossa ostáva stereo. Spolu ~14 MB namiesto ~70 MB.
- Temná atmosféra dungeonu a hudba bossa sa načítajú až pri prvom vstupe pod zem.
- Slučky, ktoré práve nie je počuť (vietor, rieka, cvrčky, jaskyňa…), sa po chvíli ticha úplne odpoja a telefón ich nepočíta. Keď majú znova hrať, samy sa pripoja.
- Cestičky: predtým sa pri každej zmene posielal do grafiky obrázok celej mapy (13 MB). Teraz je mapa cestičiek rozdelená na malé dlaždice a posiela sa len tá, ktorá sa zmenila, najviac 2× za sekundu.
- Trblietanie vody je len vo výreze s riekou, nie cez celú mapu. Mriežka sa vytvorí až keď ju zapneš.
- Grafika mapy zaberá ~52 MB namiesto ~83 MB.
- Poistka: ak telefón hre vezme grafiku (obraz by zamrzol) a do 4 s ju nevráti, hra sa sama uloží a znova načíta.
- Návod: „Ukážem ti v pár krokoch“ (predtým nesprávne „v 5 krokoch“, krokov je 7).
- Kontrola celej hry: nájazd, obchodná loď, vylepšenia, návod, profesie, dungeon s bossom a truhlou – bez chýb.

## Krok 75 – oprava zamŕzania, záloha sveta, hra bez internetu, hudba, nový most
- **Oprava zamŕzania:** hra po pár sekundách zamrzla kvôli chybe z Kroku 73. Hľadanie cesty pri chodníkoch počítalo s desatinnými číslami, ktoré sa pri ukladaní nepatrne zaokrúhľovali. Osadník potom skúšal tú istú cestu stále dookola (až 1,9 milióna krokov namiesto pár tisíc). Teraz sa počíta len s celými číslami. Test: 16 herných dní bez jediného zaseknutia.
- **Záloha sveta** (Menu → Záloha sveta):
  · „Uložiť zálohu“ vytvorí súbor (napr. `usage-of-empires-svet-den5-2026-10-20.json`). Na telefóne sa otvorí ponuka zdieľania – dá sa uložiť do Súborov alebo poslať kamarátovi. Na počítači sa stiahne.
  · „Nahrať zálohu“ – vyberieš súbor, hra ukáže, z ktorého dňa je, a po ťuknutí na „Naozaj nahrať“ ním nahradí terajší svet.
  · Záloha z Novej hry sa dá nahrať aj do Dev World a naopak.
- **Hra z plochy aj bez internetu** (GitHub Pages): po prvom otvorení sa hra uloží do telefónu. Potom sa otvorí aj bez internetu. Keď internet je, vždy sa načíta najnovšia verzia.
- **Hudba, ktorá prekvapí** (ako v Minecrafte): prvá pesnička príde po 3–6 minútach hrania, ďalšie zriedka, raz za 10–20 minút. Cez deň hrá dedinská pesnička, v noci jedna z dvoch nočných. Po porazení bossa zahrá víťazná pieseň. V jaskyni dedinská hudba jemne stíchne. V Menu je tlačidlo Hudba / Bez hudby. Hudba sa sťahuje až keď má hrať, takže nespomaľuje načítanie. V Claude artefakte hrať nemusí, na GitHub stránke áno.
- **Nový most z Gemini** (hotová verzia, od opravy oblúka ďalej): kamenný most s tromi oblúkmi, schodmi na oboch brehoch, zábradlím a brečtanom. Rozpadnutý most a most s lešením zatiaľ zostávajú staré, kým nepošleš nové.
- **Vyváženie začiatku:** voľní osadníci v Novej hre teraz zbierajú, kým nie je sklad skoro plný (predtým prestali pri ~100 dreve a ~50 kameni, čo pri nových cenách nestačilo). Simulácia so 4 osadníkmi bez zásahu hráča: ~16 dreva a ~15 kameňa za herný deň (6 minút). Lešenie na moste je tak reálne okolo 2. dňa, kamenný oblúk okolo 5. dňa, s chatou drevorubača a viac ľuďmi skôr.

## Krok 76 – hra pripravená na betu + všetky štádiá nového mosta
- **Most:** rozpadnutý most a most s lešením sú teraz z tej istej grafiky ako nový hotový most z Gemini. Pri rozpadnutom chýba stred s oblúkom a v rieke ležia kamene. Pri lešení je cez dieru drevená lávka na stĺpoch so zábradlím. Všetky tri štádiá na seba sedia.
- **Čo je nové:** po aktualizácii hry sa hráčovi, ktorý už hral, raz ukáže okno so zmenami z posledných verzií. Nový hráč ho nevidí, začína návodom. V Menu je tlačidlo „Čo je nové“ na zopakovanie.
- **Nahlásiť chybu** (Menu): pripraví text s verziou hry, svetom, dňom v hre, telefónom, rozlíšením, plynulosťou a poslednými chybami, ktoré hra zachytila. Na telefóne sa otvorí ponuka zdieľania (správa, mail, IG…), inde sa text skopíruje alebo ukáže na skopírovanie.
- **Hlavné menu → „Hra na mobile · beta“:** krátky návod, ako hru pridať na plochu (iPhone aj Android), že ide aj bez internetu, ako si zálohovať svet a ako nahlásiť chybu.
- README na GitHube prepísané pre hráčov (ako hrať na mobile, beta, záloha, chyby).

## Krok 77 – oprava horného a spodného panelu na malých telefónoch
- Spodný panel na výšku: číselný odznak (počet osadníkov, úloh) sa už nezobrazuje v strede tlačidla cez názov („Osadníci“, „Úlohy“), ale v jeho pravom hornom rohu.
- Horná lišta na šírku (do šírky 820 px, napr. iPhone SE a menšie Androidy): písmo a tlačidlá sú o niečo menšie a bunka s počtom ľudí je širšia, takže „4/4“ ani „15/15“ sa už neodrezávajú. Skúšané na 667×375 a 740×360 v Novej hre aj v Dev World (aj s trojcifernými surovinami).
- Prejdené rozlíšenia: 667×375, 740×360, 844×390, 932×430 na šírku a 360×640, 375×667, 390×844, 430×932 na výšku. Inde sa nič neorezáva.

## Krok 78 – Rozcestie pod Prastarým stromom (prvý minisvet mimo dediny)
- **Východ z dediny:** na západnom okraji lesa je nová lesná cesta s drevenou bránou a lampášom. Vedie od dediny na rozcestie. Hrdina (Keeper) prejde bránou pešo a hra ho prenesie na rozcestie. Späť sa vráti tou istou cestou a postaví sa za bránu v dedine.
- **Prastarý strom:** obrovský starý strom s dutinou, v ktorej slabo svieti. Jeho koruna vyčnieva nad lesom nad bránou, takže ho vidno aj z dediny. Neskôr z neho môže byť nehybná postava, ktorá pamätá históriu dediny.
- **Rozcestie:** malá čistina v lese s rozcestníkom v strede, štyri cesty, jazierko a lístie padajúce z koruny. Zodpovedá dennému aj nočnému času: v noci je tma a lampy pri ceste domov svietia.
- **Tri cesty sú zatiaľ zatarasené:** spadnutý kmeň, balvany a ohrada. Keď sa k nim hrdina priblíži, hra povie, že sa tadiaľ zatiaľ nedá. Na rozcestníku sú obrázky (hora, vlna, veža), ktoré neskôr môžu ukazovať na ďalšie minisvety. Otvorená je len cesta domov, označená domčekom.
- **Ovládanie:** ako v jaskyni (ťuknutie alebo držanie prsta, šípky, WASD). Hore je tlačidlo „Späť do dediny“.
- Svet sa tým začína deliť na malé časti: dedina, jaskyňa a rozcestie. Do uloženia hry sa pridalo len počítadlo návštev a poznámka, že hrdina strom už videl.
- **Rovnaký vzhľad ako dedina:** les na okraji rozcestia je z tých istých stromov (dub, smrek, jeseň) ako vo svete dediny. Kamene, kmene, debny, sudy, kríky, papraď, trstina a fakle sú tiež pôvodné obrázky z dediny. Tráva má rovnakú farbu. Cesty sú prirodzene zarastené a zátarasy sú z vecí, ktoré poznáš z dediny. Čistina je väčšia (13×13 políčok), aby bolo medzi stromami miesto.
- **Vlastná grafika len pre tri veci:** Prastarý strom, brána a rozcestník sú kreslené kódom v palete dediny. Sú pripravené ako PNG na prípadné prekreslenie cez Gemini.
- Skúšané: vstup a návrat v Novej hre aj v Dev World, deň aj noc, na výšku aj na šírku, regresné testy a dungeon prešli bez chýb.

- **Prastarý strom z Gemini** – tvoj render som vystrihol a previedol do rovnakého pixelového štýlu ako ostatné sprity (rovnaká paleta, ostrosť). Stojí na rázcestí a jeho korunu vidno aj nad bránou v dedine.
- **Tunel (vľavo hore)** – tvoj obrázok tunela je tiež v pixelovom štýle a stojí na ľavej hornej ceste. Cesta je zatiaľ zatarasená kmeňmi, takže sa tadiaľ nedá ísť.
- **Jaskyňa (vpravo hore)** – tvoj obrázok jaskyne je v pixelovom štýle na pravej hornej ceste rázcestia (oproti tunelu). Cesta k nej je zatiaľ zavalená balvanmi.
- **Zmena mapy rázcestia** – cesta do dediny teraz vedie vľavo dole (obyčajná poľná cesta). Vpravo dole je jazero (neskôr oceán) so skleneným tunelom do mesta pod vodou. Tunel je rozbitý a plný vody, treba k nemu neskôr sací stroj. Ukazovateľ na rázcestí je prehodený podľa toho.
- **Rázcestie je väčšie a vzdušnejšie** – mapa 16×16 (pôvodne 13×13), strom je ďalej od rohu, jaskyňa a tunel sú zasunuté hlbšie do steny, jazero je ďalej od rázcestníka. Viac kríkov a tráv.
- **Vodný tunel nakreslený od nuly** – vlastný pixel-art (sklenená trubica s kamennými oblúkmi, riasy vo vnútri, jeden oblúk a kus skla rozbité, odpadnuté kamene a pena). Ide z brehu do jazera.
- **Vodný tunel kontrastnejší** – tmavý obrys, ostrejšie tiene a svetlé odlesky na skle, hrubšia textúra kameňa, sýtejšie riasy, aby ladil s ostatnými spritmi.
- **Oprava: joystick na rázcestí** – na dotykovom zariadení hra brala dotyk ako „choď k miestu dotyku“, preto hrdina vždy šiel späť k ceste domov (palec je dole vľavo). Teraz je tam rovnaký joystick ako v dedine. Myš funguje ďalej klikom.
- **Zoom sa pamätá medzi obrazovkami** – rázcestie už nie je "oddialené na celú mapu"; použije rovnaký zoom, aký máš v dedine (ten istý, pri ktorom sú sprity rovnako veľké). Zoom sa dá meniť aj na rázcestí (štípnutie, koliesko, +/−) a po návrate do dediny ostane taký istý.
- **Zosúladenie rázcestia** – všetky dovezené sprity (strom, jaskyňa, tunel, vodný tunel) prešli jedným spoločným sfarbením podľa palety dediny (rovnaký jas, nižšia sýtosť). Strom je zrkadlovo, aby mal svetlo sprava zhora ako ostatné sprity. Jaskyňa má nerovný spodný okraj (nie rovný rez). Pod jaskyňou, tunelom a vodným tunelom sú tiene, cesty sú dotiahnuté až k ústiam s vyšliapaným miestom, kmene ležia krížom cez cestu, kopa balvanov pred jaskyňou je väčšia, rázcestník je o štvrtinu väčší a jazero o niečo tmavšie.
- **Rázcestník ukazuje k východom** – štyri tabule sú nakreslené v izometrii a každá smeruje presne k svojej ceste: hore vľavo tunel (hora), hore vpravo jaskyňa (oblúk), dole vpravo voda (vlnky), dole vľavo domov (zlatá, domček).
- **Rázcestník vymazaný** – zakrýval strom. V strede je namiesto neho malé ohnisko pútnikov s lavičkou a kmeňom; oheň horí a v noci svieti do okolia. Pri ňom hra napíše, že tri cesty sú zatarasené a zatiaľ vedie len cesta domov.

## Krok 79 – Ladenie na počítači (myš, okná, písmo) + väčšia skrýša

- **Zoom, joystick a rázcestie** – rázcestie používa rovnaký zoom ako dedina (pamätá sa medzi obrazovkami), má dotykový joystick; ohnisko pútnikov namiesto rázcestníka.
- **Počítač (myš + široká obrazovka):** okná „Čo je nové“, „Skrýša“ a ďalšie celoobrazovkové panely sú teraz okno v strede s väčším písmom (nie na celú obrazovku). Vľavo hore je **zoznam úloh v štýle questov** (míľnik + 4 otvorené úlohy s počtom), namiesto celoširokého pásika. Tlačidlá hrdinu (Úhyb · Oheň · Akcia · Úder) sú dole v strede ako **hotbar** s klávesmi (Shift · Q · E · Space). Myš pri okraji obrazovky posúva mapu (ako v AoE). V režime hrdinu **ľavý klik na voľnú zem = choď tam** (pravý klik funguje ako doteraz), aj keď nad políčkom trčí strecha budovy.
- **Verzia hry** („Nová hra · Krok 79 · mapa 80 × 80“) už nie je vľavo hore, je dole v Menu.
- **Čísla** – pixelové písmo malo nečitateľné číslice (7 ako 1, 9 ako 8, 6 ako 8). Číslice sú teraz z vlastného malého pixelového písma s jasnými tvarmi; písmená ostali. Terminálové písmo (VT323) je všade o 10 % väčšie.
- **Grafika a efekty** – v nastaveniach ostali len 4 voľby: Ostré textúry, Zrno, Stmavené okraje, Žiara svetiel v noci. Východzie je **iba Ostré textúry** (zrno robilo vlnu cez obraz a brzdilo grafiku); staré uloženia sa prepnú na nové východzie.
- **Deň : noc = 5 : 1** – cez deň (5–20 h) bežia hodiny 3× pomalšie, noc ostala ako bola. Jeden herný deň trvá cca 13,5 minúty (predtým 6).
- **Drevorubači** – les je priechodný (osadníci chodia medzi stromy, len hlboký les na okraji sveta nie), takže sa dostanú k ďalším stromom; hľadajú ďalej a berú len stromy s voľným susedným políčkom. Nasekané drevo nesú **pred chatu drevorubača** (odtiaľ ho fúrik vezie do skladu); keď je pred chatou plno (12), idú do skladu/haly.
- **Kríky a tráva** – podrast (kríky, papraď, trsy) je prifarbený k tráve, už nevyzerá ako sivé kamene.
- **Skrýša pod halou je väčšia a honosnejšia** – 9×9 (predtým 6×6), kamenná dlažba, veľký karmínový koberec so zlatým lemom, piliere, zástavy, luster so sviečkami, 4 fakle, truhlice, sudy a debny. **Schody vľavo dole vedú von** – stačí k nim prísť (tlačidlo Hore ostáva). Chodí sa klikom, klávesmi WASD/šípkami aj joystickom.
- Nepodarilo sa mi zopakovať: osadníci sa po zmene profesie v noci „objavia pri ohnisku“ – v teste ostali v posteliach. Ak sa to stane znova, napíš, o koľkej (hodina v hre) a či spali.
- **Úsporný režim pre slabý počítač** – prepínač je na úvodnej obrazovke aj v Menu (obnoví stránku). Hra sa kreslí v nižšom rozlíšení (1×), bez celoobrazovkového shadera (ostré textúry, zrno, farba dňa), bez vinety, bez padajúceho lístia, svetlá v noci sa prekresľujú zriedkavejšie a prehliadač dostane pokyn použiť výkonnú grafiku. V Menu pri verzii hry je vidno aktuálne fps.

## Krok 80 – väčšie ovládanie na počítači a čitateľné ceny stavieb
- Na počítači (okno širšie ako 900 px) je ovládanie predvolene o 50 % väčšie: horná lišta so surovinami, ikonky, tlačidlá aj okná. Kto mal staré predvolené nastavenie 100 %, dostane 150 % raz; potom si to vie zmeniť v Menu → Nastavenia (posuvník ide teraz do 200 %).
- Cena stavby je pri budove čitateľná: tlačidlo v okne budovy sa rozšírilo a cena je väčším písmom (napr. „Kamenný oblúk – 30 kameňa · 10 dreva“). Platí aj na mobile.
- Na počítači sa pri otvorenej karte budovy už pod zoznamom úloh neukazuje duplicitný pás s úlohou.
- Posuvník „Veľkosť ovládania“ ide teraz 50–200 %. Prejdené: 1440×800 a 1280×720, režim Hrdina aj Mesto, obnova mosta (etapa 1 aj 2), mobil na šírku sa nezmenil.
- **Hudba (bardcore)** – 5 nových pesničiek v `music/` (prekódované na 112 kb/s, spolu 19 MB, hra ich sťahuje z GitHub Pages, nie sú v HTML). Každá začne potichu a pomaly zosilnie, dohrá do konca: *Dancing in the Moonlight* pri otvorení hry (po prvom ťuknutí, 20 s nábeh); *Paranoid*, *Thunderstruck* a *Killing in the Name* v dungeone (náhodne, 8 s nábeh, ďalšia o 1–2,5 min, pri bossovi stíchne a hrá bossova hudba, po odchode z jaskyne doznie); *Nothing Else Matters* občas v noci (v nočnom výbere s pôvodnými nočnými, 25 s nábeh). Tlačidlo Hudba/Bez hudby a hlasitosť platia aj na ne.
- **Smrť v dungeone** – po smrti hra zamrzla (jaskyňa sa zastavila uprostred snímku a dedina sa už neobnovila). Opravené: po páde sa jaskyňa vypne čisto a dedina beží ďalej.
- **Ovládanie myšou ako v AoE / Dote** – v režime Hrdina na počítači: ľavý aj pravý klik na zem = choď tam; **držanie pravého tlačidla** = hrdina ide za kurzorom, kým ho držíš.
- **Úvodné menu v štýle Hearthstone Battlegrounds** – tmavá krčma so svetlom sviečok, veľká drevená tabuľa so zlatým lemom, vľavo logo a karta hráča (Keeper of the Fire: deň, vek osady, Duch osady, úlohy – z uloženej hry), vpravo veľké zlaté tlačidlo Hrať/Pokračovať, Dev World a tri okrúhle ikony (Nastavenia, Pomoc, Verzie). Na mobile je to v jednom stĺpci.
- **Menu – oprava vzhľadu (mobil)** – menu bolo príliš vysoké a pôsobilo ako formulár. Teraz: menšie logo, karta hráča je tmavá lišta so 4 okienkami (Deň, Vek, Duch, Úlohy), kompaktné tlačidlá, všetko sa zmestí na jednu obrazovku bez rolovania. Nastavenia, Pomoc a Verzie sa otvárajú ako **okno nad menu** so zatváracím tlačidlom (už nerozťahujú stránku), prepínače namiesto zaškrtávacích políčok; pod menu už nie je čierny pás.

## Krok 81 – skoro finálna beta: myš ako v AoE, pracovníci v budovách, nové budovy
- **Ovládanie myšou na počítači (ako AoE)** – ľavý klik = vybrať osadníka, ťahaním sa vyberie viac (zelený rámik); pravý klik s vybratými = rozkaz (strom/ruda/krík = ťaž, hala/jaskyňa = vojsť, zem = ísť, budova = pracovať tam). Bez vybratého otvorí pravý klik menu ako v starom Windowse (strom: Zoťať strom, budova: jej akcie vrátane Zbúrať, osadník: povolanie…). Stredné tlačidlo = posun mapy, Esc = zrušiť. Rozkazy myšou majú prednosť pred prácou a postojom v budove.
- **Dekorácie na počítači** – po výbere sa ozdoba drží na kurzore (zelená = sem sa dá, červená = nie), položíš ju kliknutím; pravý klik/Esc zruší, Shift = viac kusov.
- **Menej UI** – postup do ďalšej doby je teraz v karte hlavnej budovy („Ďalšia doba“ s cenou a tým, čo chýba); hore ostal len malý žltý otáznik s počtom úloh (ťuk = zoznam). Nad miestom ďalšieho cieľa (most, prístav, hala, jaskyňa) poskakuje malý žltý ?.
- **Pracovníci v budovách** – každá výrobná budova má 1–2 miesta. Voľní osadníci sa sami priradia (najviac 60 % ľudí) a cez deň (8:30–17:00) pracujú pri vchode budovy. Bez pracovníka vyrába budova len 60 %. V karte budovy „Pracovník +“ / „Uvoľniť“, alebo vyber osadníka a pravý klik na budovu. Zmena povolania pracovníka z budovy uvoľní.
- **8 nových budov (placeholdery – farebné boxy s písmenami, grafika neskôr)** – Rybárska chata, Pekáreň, Pílnica, Trhovisko (Doba kamenná); Kasárne, Železná baňa, Svätyňa, Knižnica (Doba železná). Každá má cenu, výrobu alebo bonus a 1–2 vylepšenia (11 nových vylepšení).
- **Viac kam míňať suroviny** – sklad ide až na úroveň V (800 a 1200 miesta), nové vylepšenia (aj „Počítanie zásob“ v hale), 10 nových dekorácií (placeholdery 1×1), strop ducha od dekorácií 30 a od budov 40.

## Krok 82 – ekonomika bez slepých uličiek, nové reťazce, Údolie, objednávky a udalosti
- **Kontrola logiky dediny** – opravené: voľní osadníci predtým nikdy neťažili železo ani zlato (teraz si vyberú, čo chýba, a ak sa nedá, skúsia inú surovinu); železa bolo pred mostom málo (+2 náleziská, 30 % šanca zo bohatého kameňa); zlato bolo len za mostom, ale Trhovisko ho stálo (Pivovar teraz mení jedlo na zlato); offline dobiehanie produkcie prepísané podľa nových reťazcov; ceny výbavy ×2 v Novej hre; zlý text pri povolaní.
- **Nové suroviny** (4): dosky, náradie, látka, kryštál. Reťazce: Pílnica (2 drevo → 1 doska), Kováčska dielňa (železo + doska → náradie), Tkáčovňa (2 jedlo → látka), Pivovar (4 jedlo → zlato). Kryštál je z Údolia.
- **11 nových budov** (placeholdery): Rybárska chata, Pekáreň, Pílnica, Trhovisko, Tkáčovňa, Pivovar (Doba kamenná); Kasárne, Železná baňa, Svätyňa, Knižnica, Observatórium (Doba železná).
- **15+ nových technológií**, nové obchody, úlohy q9–q12, odznaky (objednávky, dosky, náradie, látka, kryštál, údolie).
- **Výroba sa zastaví, keď chýba vstup** – budova ukáže „čaká na surovinu“, nič sa nestráca.
- **Údolie** – nový svet (wireframe 22×22: kryštalická lúka, ľanové polia, zrúcaniny, jazero). Odomyká sa na rázcestí v Dobe železnej: 40 dosiek, 4 náradie, 100 dreva. Kryštály, ľan a truhlice sa po čase obnovia.
- **Objednávky** (Hala → Objednávky, od Doby kamennej): vždy 4 otvorené, obchodníci chcú tovar za zlato (niekedy kryštál), množstvo je vždy menšie ako sklad. Hra sa tak dá hrať aj po dohraní.
- **Udalosti** – čítajú sa zo súboru `events.json` na GitHub Pages (raz za 2 týždne pridám nový záznam: názov, text, od–do, cieľ, odmena), hráči nemusia nič aktualizovať.
- Testované: regresia OK, dungeon OK, panel Objednávky (PC aj mobil), pás nových surovín.

## Krok 83 – označenie, zvitok doby, Duch dediny (zatiaľ len lokálne, nepublikované)
- **Označenie** – žltý rámik bol pri strome, kameni, kríku, fakli a dekorácii o políčko vedľa (doprava a dole). Predmety stoja nohami v rohu políčka, rámik bol v strede. Rámik je teraz pod predmetom, aj pri príkaze „choď ťažiť“.
- **Úlohy (míľniky)** – pod názvom je malý text, kde kliknúť: „Oprava mosta má tri fázy. Klikni na starý most…“, „Prístav je posledná, tretia fáza…“, pri dobách „ťukni na hlavnú budovu, keď sa nad ňou objaví zvitok“.
- **Zvitok novej doby** – keď je splnený počet osadníkov a budov (suroviny ešte nemusia byť), osadníci „nájdu zvitok“: nad hlavnou budovou sa objaví malý zvitok a prvý klik na budovu otvorí veľký zvitok (mini cinematic: lúče, veľká rímska číslica I/II/III, každá doba má svoju farbu – zelená, zlatá, modrá; zoznam čo chýba; tlačidlo „Postúpiť do doby“). Po postupe druhá obrazovka „Nová doba“ s číslicou a novými budovami. Zvitok sa dá otvoriť aj z karty hlavnej budovy („Zvitok doby“).
- **Odznaky** – medaily s rímskymi číslicami (bronz I, striebro II, zlato III), farebný ľavý pásik podľa stupňa; rovnaký štýl ako zvitok doby.
- **Duch dediny** – každý večer po jedle (cca 20:00, ak nikto nehladuje) sa pri ohni zjaví zelený fluorescenčný duch: lieta okolo ohňa, svieti do tmy nazeleno, ľudia sa naňho pozerajú s „?“. Prihovorí sa (titulky dole): zdravím, ďakujem že uchovávate svetlo (a zdobíte dedinu), udeľujem požehnanie (zajtra práca o 10 % rýchlejšie), a keď je nájdený zvitok, pripomenie, že môžete postúpiť do ďalšej doby a všetko sa dozviete v hlavnej budove. Potom sa rozplynie v iskrách. Kamera sa k ohňu sama presunie (nie v režime Hrdina). Hudba: Robova pesnička `music/halloween.mp3` (114 BPM) ide od začiatku, keď sa duch pomaly vynára (4 s); pri odchode skočí na drop (88,4 s), duch 4 s rýchlo krúži a stúpa, potom vystrelí hore a zmizne v iskrách; prvá osmička dropu (16,8 s) dohrá a stíchne. Tvar ducha podľa Robovho náčrtu (vysoký, zaoblený vrch, bodkové oči, rovné ústa, vlnitý spodok). Hala už nežiari, ostal len malý zvitok nad ňou.
- Pripravené: scénka s prdom pri ohni (ľudia sa obzerajú, strih na Keepera, drop s hudbou, boj v jaskyni, kôň, blesk, prd, kamera odzoomuje, smiech, všetci utekajú) – bude ďalší krok.
- **Nové chaty a farmár** – Baníkova, Kamenárska a Zberačova chata plus Pole: po dostavaní príde nový osadník s touto prácou (ako pri drevorubačovi).
- **Nový layout ovládania** – spodná lišta (Osadníci, Stavať, Úlohy, Menu) je vždy dole, aj v režime hrdina; hrdina len otvorí joystick a údery nad lištou. Na šírku je lišta malá v strede dole a horná lišta užšia v strede (mimo zaoblených rohov). Na výšku horná lišta rovnaká.
- **Úlohy vľavo hore** – malý zoznam (ďalší cieľ + 3 úlohy, drobné písmo), ťuk otvorí všetky úlohy; vpravo dole ostáva tlačidlo Úlohy. Preč je kruh s bodkou (stred kamery).
- **Drobnosti UI** – veľkosť ovládania na mobile predvolene 120 % (na šírku 100 %), tlačidlá vpravo väčšie, suroviny bez prázdneho miesta, šírky panelov pri zväčšení opravené (pivnica), tenká čiara dole zakrytá.
- Stav: nepublikované ani nepushnuté (hráč testuje Krok 82).

## Krok 84 – základné suroviny hneď od začiatku
- **Odomykanie budov** – Pole, Zberačova chata, Kamenárska a Baníkova chata, Lom, Pila, Tkáč, Rybárska chata, Mlyn, Studňa a Sýpka sa dajú stavať už v Praveku. Obmedzuje ich len cena (napr. Lom chce železo a dosky, ktoré sa musia najprv vyťažiť a vyrobiť).
- **Doba kamenná** odomyká Krčmu, Trh, Pekáreň, Pivovar, Stajňu, Kováčňu a Železnú baňu; **Doba železná** Strážnu vežu, Kasárne, Knižnicu, Svätyňu, Observatórium a Div sveta.
- Pri hlade pri večeri hra radí postaviť Pole alebo Zberačovu chatu.

## Krok 85 – nové pixelové písmo
- **BoldPixels** (YukiPixels, CC BY-SA 4.0) nahradilo rozmazané digitálne písmo (VT323 a „UoE Digits“). Je vložené priamo v hre (4 KB, slovenské znaky), nič sa nesťahuje.
- Veľkosti sú len 16 px (malé) a 32 px (nadpisy), prepočítané podľa zväčšenia ovládania, aby bol text ostrý pri každom nastavení. Rovnaké písmo majú aj nápisy v pivnici a čísla škody.
- Meno autora je v Menu dole (podmienka licencie). Písmo je uložené aj na Google Drive (priečinok Fonty).


## Krok 86 – angličtina
- **Jazyk SK / EN** – v Menu (a na úvodnej obrazovke) je tlačidlo „English“ / „Slovenčina“. Hra sa po prepnutí načíta znova, svet ostáva.
- Prvýkrát sa jazyk vyberie podľa prehliadača (slovenčina a čeština = SK, ostatné = EN). Voľba sa pamätá.
- Preklad beží za behu: slovník asi 1 800 textov + vzory pre vety s číslami a menami. Slovenčina ostáva pôvodná, kód hry sa nemenil.
- Udalosti v events.json môžu mať aj `title_en` a `text_en`. Pri premenovaní vecí (Excel s názvami) treba doplniť aj anglický názov do slovníka (i18n/en.json).

## Krok 87 – výber postavy
- **4 postavy** namiesto jedného Keepera: **Starec / The Elder** (červené rúcho, ohnivá palica, čierny kôň), **Rytier / The Knight** (brnenie, meč a štít, biely bojový kôň), **Lovec / The Hunter** (zelený plášť, luk, sivý vlk) a **Barbar / The Barbarian** (rohatá prilba, sekera, hnedý medveď).
- Výber sa ukáže pri začatí Novej hry. Neskôr ho zmeníš v Menu → Postava (hra sa načíta znova, svet ostáva). Hra ostáva rovnaká, líši sa vzhľad a dopravný miláčik.
- Meno Keepera sa v textoch mení na meno vybranej postavy (aj v skloňovaní, napr. „Ovládaš Starca“).
- Postava je nakreslená dvakrát: na zvieraťati (dedina, rázcestie, údolie) aj pešo (pivnica, jaskyňa).

## Krok 88 – finále Ducha dediny
- **Scénka po rozlúčke ducha:** duch sa rozplynie, ľudia pri ohni sa obzerajú s „?“. Strih na hrdinu zblízka (kdekoľvek je), na drop pesničky idú rýchle zábery na celú obrazovku (boj v jaskyni, cval na zvierati, tvár hrdinu), blesk – a hrdina si prdne: zelený oblak ako duch. Kamera odzoomuje, všetci sa smejú („ha“) a utekajú od smradu, hrdina sa tvári nevinne. Počas finále je ovládanie skryté (ako v kine); zvuky: prd, smiech, vibrácie na drop.
- Hudba: pri rozlúčke skočí 2 takty pred drop (nábeh), drop sedí na strih do záberov; prvá osmička dohrá a stíchne.
- **Kamera vždy k duchu:** keď príde duch, kamera sa presunie k ohňu aj v režime Hrdina a aj v Kino režime (hra ti hrdinu nevezme, len ho kamera chvíľu nesleduje). Po scénke sa vráti k hrdinovi. V pivnici a jaskyni dedina stojí, duch počká, kým sa vrátiš.
- **Tajné tlačidlo 👻** vedľa Dev Worldu na úvodnej obrazovke: Dev World, kde scénka s duchom príde sama – 5 s po štarte a potom vždy 25 s po skončení (adresa `#w=dev&duch`).

## Krok 89 – finále Ducha dediny prerobené
- **Strih riadi hudba:** pesnička sa po rozlúčke zasekne ako páska, kamera pomaly nabieha na hrdinu (2 takty), na drop idú zábery presne na doby a po 4 taktoch prd.
- **Zábery sú nové a hýbu sa:** švih a rozprsknutie slizu, kostra sa rozsype, boss, cval so súmrakom, tvár hrdinu, titulok s menom hrdinu. Všetko ostré pixely.
- **Prd:** zelený oblak v tvare ducha, hudba na 1 takt stíchne a naskočí späť presne na takt. Smiech, kamera sa odťahuje a všetci utekajú.
- Drop nastavený presne (88,15 s). Ak hudba nehrá alebo sa zasekne, scénka ide ďalej podľa hodín hry.

## Krok 90 – popup, joystick v jaskyni, nový vstup do dungeonu
- **Popup okno pri budove:** stála šírka (pri posune sa už nezužuje, len sa posunie, aby ostalo na obrazovke), pri bežnom priblížení je menšie a príjemné.
- Popup sa pri priblížení ešte zmenší, pri oddialení ostáva malé a nerastie.
- **Jaskyňa na mobile:** plávajúci joystick (ťukni kdekoľvek, palec sa stane joystickom), už ťa nič netiahne späť k východu. Myš ostáva: klik = choď tam.
- **Honosný vstup do dungeonu:** kamenný portál s oblúkom, lebkou, zástavami, schodmi a dvoma ohnivými pilierami; vnútro oblúka je výrez z jaskyne (JPEG).

## Krok 91 – ×5 a ×20 v Novej hre, cieľové úlohy, oprava pádu pri nájazde
- **×5 a ×20 aj v Novej hre:** tlačidlo rýchlosti času (×1 → ×5 → ×20) hore vedľa dňa, na testovanie.
- **Cieľové úlohy „čo robiť ďalej“:** 21 míľnikov od prvého drevorubača po Div sveta s návodom, cenou a tým, čo chýba, plus 15 nových úloh. Nový cieľ hra oznámi.
- **Oprava: hra zamrzla, keď príšera z nájazdu došla k skladu.** Nová poistka: chyba v scéne už hru nezastaví. Otáznik ukazuje aj na sklad.
- **Výroba šetrí suroviny:** pílnica, kováčňa, tkáčovňa… sama oddychujú, keď je v sklade dosť tovaru, a majú tlačidlo Pozastaviť výrobu.

## Krok 92 – Duch dediny príde iba raz, titulky, rýchlosť sa odomyká prdom
- **Duch príde len raz**, prvú noc novej hry. Počas scénky beží čas vždy ×1 a osadníci ostanú pri ohni.
- **Titulky vo finále:** temné hlášky, „Ready?“, prečo duch prišiel, čo si zjedol, prd a „Fúúj! Smrdí to!“.
- **Smrad smrti 💨 odomkne ×5 a ×20:** v Novej hre je tlačidlo rýchlosti skryté, kým scénka s prdom neskončí. Staré uloženia sú odomknuté.

## Krok 93 – okno budovy pred stavaním, kompaktná horná lišta
- **Okno budovy:** ťuk na budovu v Stavať otvorí detail: obrázok, popis, čo robí, cena s „máš / treba“ a čo chýba. Stavať až tam.
- **Postup stavania:** Stavať v okne → vyber miesto na mape → potvrď. Zamknuté budovy sa dajú tiež prečítať (s dôvodom zámku).
- **Horná lišta:** dosky, náradie, látka a kryštály majú vlastný kompaktný riadok v lište (už neplávajú cez hru) a veľké čísla sa zmenšia.

## Krok 94 – nové okno budov, tlačidlo doby, drobné opravy
- **Okno budov:** všetky budovy majú jedno prehľadné okno dole: popis, akcie, vylepšenia s cenami (máš / treba), zbúrať až nakoniec. Mapa sa posunie nad okno.
- **Doby:** hlavná budova ukazuje ďalšiu dobu s riadkami podmienok a lištami. Zvitok má rovnaké riadky. Hore je tlačidlo doby, svieti keď je zvitok pripravený.
- **Telefón:** keď odídeš z hry, pozastaví sa; po návrate sa zobudí (dlhšie preč: Pokračovať). Stavanie len veľkým tlačidlom, dvojklik nezoomuje ani nezbúra.
- **Hra:** píla nezje všetko drevo (rezerva), hudba je tichšia a hrá od hlavnej budovy, 46 úloh a ikony pri úspechoch, horná lišta v jednom riadku.

## Krok 95 – Hlavná cesta: 5 kapitol
- **Hlavná cesta:** ciele sú zoradené do 5 kapitol (Prvá iskra, Dedina ožíva, Cez rozbitý most, Kov a hradby, Plameň predkov). Karta úloh ukazuje kapitolu a cieľ s ★.
- **Kapitola hotová:** príde karta s odmenou (suroviny) a čo je ďalej. Odznak Pútnik za kapitoly. Nové ciele: prvý boss (5. poschodie) a Strážna veža.
- **Voľné ciele:** objednávky, bossovia, poschodia, ďalšie budovy a Duch osady sú v Úlohách zvlášť. Nevedú hráča, ale dajú sa plniť kedykoľvek.
- **Pripomienka:** keď sa 5 minút nič nepohne na Hlavnej ceste, hra potichu pripomenie aktuálny cieľ.

## Krok 96 – nové osady: osadníci sa sami rozrastajú
- **Prieskumník:** keď má dedina dobu kamennú a 7 ľudí, jeden sa vyberie ďaleko a nájde rovnú lúku pri surovinách. Zabodne vlajku, ty ťukneš a rozhodneš: Založiť (60 dreva, 30 jedla), Neskôr, Zahodiť.
- **Osada rastie sama:** po založení vznikne Skladisko a presťahujú sa 2 ľudia. Každých 10 h reálneho času (aj keď nehráš) pribudne budova: chalupy, dielňa podľa okolia (ruda, kameň, kríky, ryby, les), studňa, pole. Až 8 stavieb, 3 osady.
- **Ľudia medzi osadami:** obyvatelia pracujú v okolí a nosia tovar do dediny, dedinčania chodia na návštevy. Kade chodia, vyšliape sa cesta. V chalupách osady sa rodia noví ľudia.
- **Voľný cieľ „Založ novú osadu“, odznak Zakladateľ.** Ťuk na Skladisko ukáže osadu, počet stavieb, ľudí a kedy pribudne ďalšia budova.

## Krok 97 – dungeon: zóny, výklenky, oltáre, skratka
- **Zóny po 5 poschodiach:** Slizové jaskyne, Kostnica (viac kostlivcov), Žeravé hlbiny (rýchlejšie príšery), Ľadová priepasť (pomalšie, tvrdšie), Prázdnota (šamani). Každá má vlastnú farbu siene aj príšer.
- **Tvary poschodí:** sieň, sieň s výklenkom, sieň s komorou, rozvetvená. Vo výklenku býva svietiaci Oltár predkov (+4 životy, raz), v komore občas truhla navyše. Bossovia majú čistú arénu.
- **Skratka:** po porazení bossa sa pri vchode do jaskyne objaví tlačidlo Skratka – začneš od ďalšej zóny (6., 11., 16. poschodie…).
- **Trofeje:** každý prvý porazený boss zdvihne Ducha osady o 3 ✦ (do 15). Odznak Požehnaný za oltáre. Správy v jaskyni už neprekrývajú tlačidlo Von.

## Krok 98 – Krypta predkov: tajný dungeon pod Divom sveta
- **Vstup:** keď dostaviaš Plameň predkov, pod ním sa otvoria schody. Ťuk na Div sveta → Krypta predkov (a po bossovi Skratka od 6. poschodia).
- **Plameň a ohniská:** nesieš plameň, ktorý pomaly dohára (lišta vpravo hore). Kým horí, duchovia ti neublížia a dostávajú dvojnásobok. Dotyk ohniska ho zapáli a plameň doplní. Schody sa otvoria, až keď horia všetky ohniská a komora je prázdna.
- **Nepriatelia:** duchovia (rýchli, priesvitní, púšťajú kryštály), kamenní strážcovia (pomalí, tvrdí), na 5. poschodí Prastarý strážca (ďalej Kráľ predkov, Zabudnutý). Modro-zlatý vzhľad.
- **Odmeny:** z truhly po bossovi Amulet predkov (život +2, plameň horí dlhšie) a Palica strážcu krypty (úder +1, modrá guľa proti duchom). Ciele a odznaky Nosič plameňa, Duchobijca.

## Krok 99 – mená osád, dláždené cesty
- **Mená osád:** v okne hlavnej budovy je sekcia Osady – každú osadu premenuješ (meno sa ukáže v Skladisku aj v správach).
- **Dláždené cesty:** keď ľudia prejdú po políčku 260-krát, vydláždia ho kameňom. Dlažba nezarastá a chodí sa po nej rýchlejšie – medzi dedinou a osadami tak časom vzniknú veľké cesty.

## Krok 102 – cesty, most, výber poschodia, smrť a návod
- **Cesty a most:** cesta je ušliapaná hlina so sem-tam kamienkom, bez dier. Hrdina a osadníci na moste už nelevitujú a joystick ťa po ňom vedie.
- **Výber poschodia:** pri vstupe do jaskyne (aj do Krypty predkov) vyskočí okno s poschodiami 1, 10, 20, 30, 40, 50, 100, 500, 1000. Odomknuté sú tie, ku ktorým si sa už prebojoval bossmi (skratka), ostatné sú zamknuté. Poschodia 100+ sú zatiaľ „koniec". Na 50. poschodí (v krypte na 15.) nie sú schody dole, ale okno „Koniec – počkaj na update". Ďalších bossov budeme pridávať postupne.
- **Smrť v jaskyni:** keď padneš, vyskočí okno „Padol si“ s tlačidlami Skúsiť znova (to isté poschodie) a Do dediny, plus tip. Nič nestratíš.
- **Oprava zamrznutia:** po smrti sa jaskyňa pri ďalšom vstupe nehýbala (zostal príznak „odišiel“), preto hra vyzerala zamrznutá. Opravené. Čas medzi snímkami je navyše chránený proti pokazenej hodnote a chýbajúci obrázok už nikdy nenakreslí zelený štvorec.
- **Návod k jaskyni:** písomný návod (ovládanie, ako prežiť, ako ísť čo najhlbšie). Ukáže sa pri prvom vstupe a potom cez tlačidlo „Ako prežiť v jaskyni“ v okne s poschodiami.

## Krok 103 – nosenie dreva, medzisklad a práca okolo chát
- **Drevorubač nosí sám:** keď je pred chatou plno a nosič nestíha, drevorubač odnesie drevo do skladu sám. Sklad pred chatou je väčší: 30 a rastie s úrovňou skladu.
- **Medzisklad:** nová budova, kam ľudia a nosiči odkladajú suroviny bližšie k lesu či lomu. Zásoby sú spoločné a každý medzisklad zväčší sklad o 60.
- **Viac nosičov:** na každé štyri drevorubačské chaty a výrobné budovy pribudne ďalší nosič (najviac 4). Nosič ide k najbližšej a najplnšej budove.
- **Práca okolo chát:** osadník zo zberačovej, baníkovej a kamenárovej chaty teraz robí okolo svojej chaty. Drevorubač ide aj ďalej do lesa, keď pri chate nie je strom.

## Krok 104 – rozloženie obrazovky
- **Hlásenia vpravo:** hlásenia o nových osadníkoch a splnených úlohách už neprekrývajú úlohy. Na výšku sú vpravo nad spodnou lištou, na šírku vpravo hore.
- **Mesto a Hrdina v spodnej lište:** prepínač režimu je teraz piate tlačidlo medzi Úlohami a Menu, nie samostatné tlačidlo v rohu.
- **Ďalej od rohov:** horný pruh a hlásenia sú ďalej od zaoblených rohov telefónu. Na šírku sa horný pruh zmestí na obrazovku, takže je vidieť drevo aj tlačidlo ducha.

## Krok 105 – Ohnivé ruiny predkov
- **Nový vzhľad:** Krypta pod Plameňom predkov je teraz ohnivé ruiny: pálený kameň, žeravé praskliny v podlahe a lávové mláky, ktorým sa treba vyhnúť.
- **Bez ohnísk:** plameň a ohniská sú preč. Poschodie je čisté, keď porazíš všetkých nepriateľov, a otvoria sa schody.
- **Noví nepriatelia:** ohniví škriatkovia, žeraví strážcovia a ohniví mágovia. Modrá palica škriatkom berie dvojnásobok.
- **Večný ohnivý golem:** boss na každom 5. poschodí. Dupe a nechá po sebe lávu, rozosiela ohnivý kruh, v nápore sa rúti vpred a pri polovici života zavolá škriatkov. Obraz je v Kryptu bližšie.

## Krok 106 – oprava ohnivých ruín a odchod z jaskyne
- Druhé poschodie Ohnivých ruín predkov ostáva v ruinách (schody predtým posielali do obyčajnej jaskyne).
- Odchod z jaskyne už nie je automatický: na zemi je svietiaca značka východu. Treba sa na ňu postaviť (po tom, čo si od nej odišiel) a potvrdiť „Odísť" / „Zostať".
- Tlačidlo „Von z jaskyne" hore tiež pýta potvrdenie.

## Krok 107 – Banka
- Nová budova Banka (placeholder s písmenami BN, 3×3, vek 1): hlavný trezor na zlato bez limitu.
- Kým banka nestojí, zlato je obmedzené skladom ako ostatné suroviny; po dostavaní sa limit zlata zruší (v lište je namiesto limitu ∞).
- Karta budovy ukazuje, koľko zlata je v trezore. Nákupy vecí do hry a zlato na profile prídu neskôr.

## Krok 108 – Rozšírenie mapy (regióny)
- Svet je teraz jedna veľká mapa zložená z regiónov rovnakej veľkosti (80×80). Dedina je v strede, nové regióny sa pripájajú vpravo hore, vpravo dole a vľavo dole. Vľavo hore ostáva rozcestie a vstup.
- Regióny sa kupujú v Banke za zlato (akcia Rozšíriť mapu): 100, 250 a 500 zlata. Každý región sa vygeneruje procedurálne a vždy rovnako, takže po načítaní hry vyzerá rovnako.
- Každý región má vlastnú krajinu: kopce, rybník, lesné škvrny, vlastnú čistinu s surovinami (kameň, železo, zlato, kríky) a bobule.
- Susedné regióny spája brod cez rieku (vpravo dole, vľavo dole) alebo lesná cesta (vpravo hore), takže sa dá chodiť tam aj späť.
- Po kúpe sa nová osada založí sama: osadník ide hľadať miesto v novom regióne a osada vznikne zadarmo.
- Pod kapotou: globálna mriežka s posunom, per-regiónové vrstvy zeme, ciest a opotrebenia, uloženie 'devworld-wear-v4' s migráciou zo starého.

## Krok 109 – Pracovné zóny, upratané menu, opravy na telefóne
- Menu Stavať je rozdelené do kategórií: Suroviny, Jedlo a farma, Remeslá, Osada, Obrana a pamätníky. Karty majú rovnakú výšku, cena je v ikonách. Na šírku sú karty kompaktné, takže sa vojde viac riadkov.
- Pracovné zóny: drevorubač, zberač, kamenár, baník a lom majú okolo seba okruh (5 až 7 políčok). Ukáže sa pri kladení budovy a po ťuknutí na hotovú budovu.
- V zóne drevorubača sa postupne sadia nové stromy (mladý strom najprv rastie, potom sa dá rúbať). Zberač tam sadí kvety a kríky s bobuľami. Kamenár a lom dopĺňajú kamenné ložiská, baník železnú rudu. Zasadené veci sa ukladajú do WORLD.planted.
- Tutoriál: keď je otvorené okno, text návodu je v jeho hornej časti; pri kladení budovy sa návod presunie hore a nezakrýva tlačidlá Postaviť a Zrušiť.
- Značka pri strome, ktorú vidíš keď hrdina stojí pri strome alebo ložisku, je teraz presne pod ním, nie o políčko vedľa.
- Hlásenia (feed) sú na mobile vpravo hore, aj na výšku a aj v jaskyni.

## Krok 110 – Poistka proti čiernej jaskyni
- Hlásenie z bety: po vstupe do jaskyne bolo vidno len ovládanie a zvyšok čierny. Keď sa jaskyňa nepostaví (napr. telefónu dôjde pamäť na obrázky), tlačidlá sa ukážu skôr než miestnosť, takže hráč ostal pred prázdnou obrazovkou.
- Vstup do jaskyne je poistený: chyba pri stavbe scény sa zachytí, jaskyňa sa skúsi postaviť znova. Keď ani to nepomôže, hra sa uloží, načíta nanovo a vráti hráča na to isté poschodie. Keď ani to nie (do 3 min), hráč ostane v dedine so správou.
- Strážca počas pobytu v jaskyni kontroluje miestnosť, hrdinu a kameru, prvých 6 s aj skutočné pixely okolo hrdinu (kontrola pixelov sa zapne, len keď sa pri štarte overí, že v tom zariadení funguje). Zaseknuté stmievanie na schodoch sa dotiahne samo.
- Prázdny obrázok miestnosti (telefón kreslí prázdno a nič nehlási) sa teraz odhalí hneď a urobí sa znova. Obrázky do jaskyne sa dorábajú po jednom, takže opakovaný pokus doplní len tie, ktoré chýbajú.
- Rovnaká poistka: skrýša, rozcestie a údolie.
- Oprava: vstup bez údajov zopakoval údaje z minulého vstupu (po Krypte sa otvorila znova Krypta, po skratke zase hlboké poschodie).
- Chyba sa zapíše do Nahlásiť chybu aj cez nanovo načítanie.

## Krok 111 – Osady rastú rýchlo, socha Emy
- Hlásenie z bety: nová osada píše, že osadníci postavia budovy, ale nič sa nedeje. Dôvod: rast bol jedna stavba za 10 hodín a nebolo ho vidieť.
- Prvá chalupa (a sklad) stojí hneď po založení osady. Potom pribudne jedna stavba každých 25 minút (`TOWN_STEP_MS`), aj keď hráč nehrá (dobehne sa pri načítaní hry). Plán osady má 8 stavieb, pri 25 minútach je osada hotová za asi 3,5 hodiny.
- Texty to hovoria jasne: správa po založení, karta osady s odpočtom „ďalšia stavba o X min", skaut aj depo.
- Nová dekorácia Socha Emy Kozinovej (Pamätníky, 10 kameňa + 1 zlato): kamenná postava s kyticou a papierom, ladí k soche Filipa.
- Anglické preklady nových textov doplnené.

## Krok 112 – Druhá socha Emy (kop)
- Socha Emy Kozinovej má druhú verziu podľa fotky: výkop s vysokou nohou, dlhé vlasy, tetovanie na ruke, čierny overal a ortéza na kolene (len postava, bez vodopádu).
- Vybraná socha má v malom paneli tlačidlo so šípkami „Prepnúť sochu“. Prepne medzi verziami zadarmo a na tom istom mieste, uloží sa. Druhá verzia nie je v ponuke Stavať, je len prepnutím (`alt` v `DECOR_GROUPS`, `hide: 1`).
- Dekorácie môžu mať vlastnú šírku obrázka (`W`, predvolene 44 px); kop má 60 px, lebo noha a vlasy by sa nezmestili.
- Nový kód: `swapDecor(i)` v scéne, tlačidlo `#cAlt`, ikona `ICON.swap`.

## Krok 113 – Nové budovy osád (1. séria z Gemini)
- Z prvého hárku od Gemini (10 budov) sú v hre vlastné sprity namiesto farebných kociek: skladisko osady, baníkova, kamenárska a zberačova chata, rybárska chata, pílnica, medzisklad, pekáreň, tkáčovňa, trhovisko.
- Postup: hárok rozrezaný podľa mriežky 4×3, biele pozadie vyhodené aj z dier medzi stĺpmi a pod strechami, dym z pekárne zmazaný (hra si dym kreslí sama), zmenšené na 68–108 px šírky, spoločná paleta (56 farieb z nových aj starých spritov), 1 px obrys. Zdrojový hárok je len u autora, skripty nie sú súčasť hry.
- Zakotvenie: stred pôdorysu = stred obrázka, predný roh pôdorysu = spodok obrázka (rovnako ako ostatné budovy). Rekvizity vpredu preto trošku presahujú pôdorys.
- Pekáreň má žiaru z pece, okno a komín s dymom (`BLD_SPR.bakery`). Ostatné budovy zatiaľ bez svetiel.
- Farebné kocky (`ph`) ostali v kóde ako záloha, keby sa sprite nenačítal. Ešte ich majú: kasárne, železná baňa, svätyňa, knižnica, observatórium, pivovar, banka (2. hárok).

## Krok 114 – Nové budovy osád (2. séria z Gemini)
- Z druhého hárku (7 budov) sú v hre vlastné sprity: pivovar, kasárne, železná baňa, svätyňa, knižnica, observatórium, banka. Tým sú všetky budovy osád už nakreslené, farebné kocky (`ph`) ostali len ako záloha v kóde.
- Rovnaký postup ako v Kroku 113 (rez hárku, biele pozadie preč, zmenšenie na 54–124 px šírky, spoločná paleta, 1 px obrys). Dym z pivovaru a z železnej bane z originálu zmazaný, hra si kreslí vlastný (`BLD_SPR.brewery.smoke`, `ironmine.fire/smoke`).
- Žiara a dym pri železnej bani sú umiestnené odhadom z náhľadu, treba ich pozrieť v noci v hre.

## Krok 115 – Rieka sa pekne končí
- Problém (od Emy): rieka v domovskej dolinke začínala náhle na okraji mapy a prielivy medzi regiónmi bežali až do prázdna.
- Riešenie: domovská rieka sa smerom k prameňu (sever, y 5–20) plynule zužuje na nulu (`riverWT`, `tpr`), prielivy medzi regiónmi (`sea2`) sa zužujú na zadných koncoch (severný koniec pri východe, západný koniec pri juhu).
- Dôležité: mení sa IBA voda → piesok. Piesočný okraj a les ostali pôvodné, takže sa nezmenili stromy ani rudy (náhodné čísla sa spotrebúvajú podľa typu políčka) a žiadna postavená budova ani uložená hra sa nerozbila. `waterB/waterD(..., raw)` dáva pôvodný tvar, hrebeň piesku sa počíta z neho.
- Zámerne nerobené: predĺženie rieky s mostami alebo plytčina – obe by menili trávu na vodu, čo by mohlo zničiť dediny a stavby hráčov.
- Na prameni ostal suchý piesočnatý breh (nechcené, ale bezpečné). Ak sa to nebude páčiť, dá sa raz upraviť pri generovaní nového sveta.

## Krok 116 – Rieka z jazierka (oprava Kroku 115)
- Robert: rieku v domovskej doline vrátiť presne ako bola (zúženie z Kroku 115 zrušené, domovská dolina je znova 1:1 pôvodná, vrátane stromov a rúd). Okolie sa má doriešiť tak, aby to bolo reálne.
- Riešenie: rieka pokračuje na sever do regiónu Sever (`RIVER_N`, `carveRiverN` v `unlockRegion`) a tečie z jazierka, ktoré tam už bolo (stred ≈ 52, −21). Rieka sa vykopáva až po vygenerovaní regiónu, takže osada, kopce, ložiská a jazierko ostávajú na tých istých miestach. Mení sa len terén na ceste rieky (143 políčok, `RIVN`).
- Zúženie na zadných koncoch prielivov (`sea2`, východ a juh) z Kroku 115 ostalo (voda → piesok, nič sa nepostavilo).
- Migrácia (`fixRiverN`): ak hráč postavil v severnom regióne niečo do koryta novej rieky, stavba alebo dekorácia sa zbúra, vrátia sa všetky suroviny a ukáže sa ospravedlnenie ("Muselo sa to takto spraviť"). Testované: zbúrala sa budova aj socha, bez chýb.
- Nájdená a opravená chyba v kreslení: v ďalších regiónoch (Sever, Východ, Juh) sa jazierka kreslili ako piesok, lebo plynulý breh `wetV` poznal len domovskú rieku. `wetV` teraz pozná aj jazierka (`pondV`) a rieku z jazierka a v ďalších regiónoch sa farba vody riadi typom políčka.

## Krok 117 – Menej pamäte na mobile
- Meranie (všetky 4 regióny): textúry dediny 210 MB, JS halda 307 MB. Z toho 114 MB boli trblietky vody: 3 obrázky 2560 × 936 na každý región, pritom v nich bolo len pár tisíc bodiek.
- Jaskyňa sama pamäť neuniká (po 4 vstupoch +1 MB), problém bola veľkosť dediny, ktorá v pamäti ostáva aj počas jaskyne.
- Riešenie: trblietky sa kreslia cez Phaser Blitter (jedna malá textúra 8 × 2 px so štyrmi tvarmi bodiek, `shineDotsTex`; `makeShine` vracia zoznam bodiek). Tri snímky = tri blittery, prepína sa viditeľnosť.
- Výsledok: textúry 210 → 94 MB, JS halda 307 → 190 MB. Obraz je rovnaký (porovnané pixel po pixeli, rozdiel len v pohybujúcich sa postavách).
- Ďalšia veľká vec je zem regiónov (13 MB na región). Tá ostala, lebo jej znovu vytvorenie po návrate z jaskyne by trvalo niekoľko sekúnd.
- Overené aj: osada v regióne Sever (Krok 116) – založenie, 8 stavieb, všetky na tráve, žiadna v koryte; cesta k jazierku aj na východnú stranu rieky existuje.

## Krok 118 – Svetlo v železnej bani
- Kontrola v noci: žiara železnej bane bola na skalách vpravo dole (bod 82, 74 v sprite 108 × 91), dym stúpal zo skál, lebo baňa nemá komín.
- Oprava: žiara je vo vchode (50, 60), dym zrušený. Pekáreň (pec, okno, komín) a pivovar (komín) sedia správne.

## Krok 119 – Zima a adventný kalendár
- **Kedy:** podľa skutočného dátumu v telefóne. Sneh 1. 12. – 28. 2. Stromček a darčeky 1. 12. – 6. 1. (Traja králi). Darček je na každý deň 1.–24. 12.; zmeškané dni počkajú do 6. 1.
- **Náhľad pre testerov:** `?zima` (zima + 1. deň adventu), `?advent=N` (konkrétny deň), `?zima=0` (vypnúť). Pamätá sa v sessionStorage. Náhľad má vlastné darčeky (`WORLD.advP`), skutočné decembrové (`WORLD.adv2026`) nezoberie.
- **Sneh na zemi** (`winterPix` na konci `makeGround`): tráva, les a piesok prekryté snehom, pôvodná textúra jemne presvitá, tmavé steblá ostanú. Pri brehu ľad (hĺbka 1, čiastočne 2). Svahy a útesy ostanú hnedé. Funguje aj v hladkom režime a v ďalších regiónoch.
- **Sneh na veciach** (`winterTex` obalí `addCanvas` / `addImage`): stromy, skaly, ozdoby a budovy dostanú biely horný okraj (`snowCap`), budovy navyše zasnežené strechy (horných 36 % každého stĺpca, `ROOFY`). Mení sa priamo plátno textúry, pamäť sa nezvýši (všetky regióny: 94 MB ako v Kroku 117). V jaskyni a pivnici sa nič nezasnežuje.
- **Sneženie:** CSS vrstva nad hrou (dve vrstvy vločiek, posun cez `transform`, skoro bez výkonu). Sneží asi 42 % dvojhodinových úsekov a vždy prvú hodinu zimy, v noci slabšie. V jaskyni skryté.
- **Stromček** (`makeXmas`): pri ohni, na voľnom políčku 2–4,6 od ohňa, ktoré nič neblokuje. Svetielka a hviezda v noci svietia (svetlá + jadrá), pod ním 1–6 darčekov podľa neotvorených dní. Ťuk na stromček alebo darček otvorí **Adventný kalendár** (24 okienok, 24. je dvojité).
- **Darčeky:** suroviny a zlato, 6. 12. Mikulášova čižma, 24. 12. Štedrý deň. Šesť zimných ozdôb zadarmo (skupina „Zima“ v Stavať, objaví sa až po odomknutí): snehuliak (3.), zimný lampáš so svetlom (8.), perníková chalúpka (12.), ozdobený stromček (16.), sane s darčekmi (20.), vianočná hviezda (24.). Ozdoby ostanú aj po zime.
- Hra otvorená cez polnoc: nový darček sa objaví bez reštartu (kontrola každé 3 s).
- Testy: dátumy (november, 1. 12., 24. 12., 31. 12., 6. 1., 7. 1., 28. 2., 1. 3. + náhľady), jaskyňa a krypta v zime, hladký režim, všetky regióny, otvorenie všetkých 24 darčekov, postavenie všetkých ozdôb, leto bez zmeny.

## Krok 120 – Kronika dediny
- **Čo to je:** dedina si sama zapisuje svoj príbeh. Menu → **Kronika**. Hore čísla (dni, obyvatelia, budovy, odrazené nájazdy, objednávky, vystavené veci), pod nimi zápisy od najnovšieho: „Deň 12 – Prístav je hotový…“.
- **Čo sa zapisuje** (`CHRON_AT`, `CHRON_T`): chata drevorubača, most, prístav, výprava do údolia, nové osady, kapitoly Hlavnej cesty, odrazené nájazdy (1, 5, 10, 25, 50, 100), bossovia, objednávky, Plameň predkov, krypta, golem, nová doba, počet obyvateľov (8, 10, 12, 15, 20…), nový región, prvá obchodná loď, Duch dediny, prvý sneh, posledný adventný darček, zlatý úspech, Zlatý jeleň.
- **Ako:** všetko ide cez `gotAdd` (počítadlá `GOT` prekročia hranicu → zápis `chronGot`), ostatné majú vlastný háčik (`chron('age', …)`, `chron('region', …)` atď.). Zápis je `[deň, kľúč, číslo]` v `WORLD.chron` (najviac 160, vypadávajú najstaršie bežné, začiatky ostanú). Text sa skladá až pri zobrazení, preto sa prekladá do angličtiny.
- **Staré svety:** pri prvom načítaní (`chronBackfill`) sa dopíše všetko, čo už platí, bez dňa → v zozname „Skôr“.
- **Karta na zdieľanie** (1080 × 1350): skutočný záber dediny (`renderer.snapshot`), názov, deň a doba, šesť čísel, posledné tri zápisy. Kreslí sa do canvasu, nič sa nenahráva. Tlačidlá „Uložiť obrázok“ a (na telefóne) „Zdieľať“.
- Testy: nový aj starý svet, dopĺňanie, karta v slovenčine aj v angličtine, jaskyňa/krypta bez zmeny.

## Krok 121 – Zlatý jeleň
- **Čo to je:** vzácny hosť lesa. Občas sa pri východe (5:30–8:30) alebo západe slnka (17:00–20:00) zjaví na lúke pri okraji lesa v dohľade dediny, žiari a trblieta sa, ide po lúke, občas sa pasie. Žije asi 110 sekúnd a potom zmizne v zlatom svetle.
- **Pravidlá zjavenia** (`deerTick`): najskôr 3. deň; v každom okne sa hodí kockou; prvýkrát 50 %, potom 9 % + 3 % za každé okno bez jeleňa (najviac 40 %); medzi dvoma jeleňmi aspoň 8 minút. Priemer vychádza asi na jedno zjavenie za pol hodiny hrania.
- **Nájdenie:** po zjavení svieti tlačidlo „✦ Zlatý jeleň“ dole, ktoré posunie kameru k nemu. Treba naňho ťuknúť (väčšia plocha ako obrázok).
- **Odmena:** 1. stretnutie 25 zlata, potom 15, 18, 20, 25 a ďalej 25. Prvýkrát aj **Socha Zlatého jeleňa** (Stavať → Ozdoby → Vzácne, zadarmo, neobmedzene veľa). Úspech „Priateľ lesa“ (1, 5, 15), skrytý, kým hráč jeleňa nestretne. Zápis do Kroniky.
- **Test pre testerov:** `?jelen` (jeleň sa zjaví o 5 sekúnd, bez odmeny).
- Jeleň nemá vlastné veľké textúry (4 snímky 32 × 40 + žiara 96 × 96), pamäť sa nemení.
- Teaser v „Čo je nové“ je zámerne nejasný („V lese sa občas mihne niečo zlaté“).

## Krok 122 – Vitaj späť
- **Čo to je:** keď sa vrátiš po dlhšej dobe (od 30 minút, `BACK_MIN`), ukáže sa okno „Vitaj späť!“: ako dlho si bol preč, čo dedina medzitým vyrobila (suroviny s ikonami), upozornenie, ak je sklad plný (a viac už nepribudne), upozornenie, že dedina pracuje najviac 8 hodín, a ak čakajú adventné darčeky, tlačidlo „Otvoriť adventný kalendár“.
- **Ako:** výrobu počíta ako doteraz `World.catchUp()` (strop 8 h, `BLD_T0` = čas posledného uloženia stavieb). Nové: ukáže sa len to, čo sa naozaj zmestilo do skladu (rozdiel `STOCK` pred a po `addStock`). Pri 20 s – 30 min preč zostáva malý oznam (toast) ako predtým.
- **Kedy sa spustí:** pri novom načítaní hry aj pri návrate do karty/appky (`gameBack` → `gameResume` → `catchUp`). Pri návrate po 30 min a viac sa preskočí medzikrok „Hra je pozastavená“, okno Vitaj späť je rovno ono.
- **Bez bonusu:** okno je len prehľad, žiadna extra odmena (ekonomika sa nemení).
- **Test pre testerov:** `?vitaj` (po 2,5 s ukáže ukážkové okno, nič nepridá).
- Funkcie: `backShow`, `fmtAway`; HTML `#backScr`.

## Krok 123 – Tajomný pútnik
- **Čo to je:** cez deň (8:00–17:00) k dedine občas zavíta zahalený pútnik s batohom a lampášom. Príde po ceste od okraja dediny k ohňu (spawn 11–17 políčok od ohňa, cesta cez `findPath`, 4–40 krokov), postojí ~5 minút a odíde späť. Dole svieti tlačidlo „Pútnik v dedine“ (posunie kameru k nemu); keď čaká pri ohni, ťuknutím naňho (alebo cez tlačidlo) sa otvorí okno s ponukami.
- **Pravidlá zjavenia** (`pilgTick`): najskôr 4. deň; raz za herný deň cez deň sa hodí kockou; prvýkrát 60 %, potom 20 % + 6 % za každý deň bez návštevy (najviac 50 %); medzi návštevami aspoň 10 minút reálneho času. Nezjaví sa v jaskyni, počas nájazdu/filmu/ducha ani keď je pri dedine jeleň. Nezjaví sa, ak hráč nemá na žiadnu ponuku (`pilgOffers`).
- **Ponuky** (`PILG_POOL`, 13 výmen, napr. 40 dreva → 8 dosiek, 30 kameňa → 5 železa, 60 jedla → 8 zlata, 12 zlata → 5 látky, 8 zlata → 3 náradia, kryštálové výmeny len ak hráč kryštály už má): vždy dve rôzne, aspoň jedna dostupná; nič, čo by sa nezmestilo do skladu. Jedna výmena na návštevu; po nej pútnik do 25 s odíde. Výmena nepočíta do `GOT` surovín (nemení úlohy typu „nazbieraj“), počíta sa len `GOT.pilg`.
- **Úspech** „Dobrý obchod“ (skrytý, 1/5/15 výmen), zápisy v Kronike pri 1., 5., 10. a 25. obchode (`CHRON_AT.pilg`).
- **Test pre testerov:** `?putnik` (pútnik príde za 5 sekúnd, výmena sa len naoko, nič sa nezmení).
- Pútnik má 4 snímky 32 × 40 (`pilgPix`), lampáš svieti cez `deerGlow` s teplým tónom, pamäť sa nemení.
- Teaser v „Čo je nové“ je zámerne nejasný („Hosť pri ohni“).

## Krok 124 – Biela líška a Nočná sova
- **Čo to je:** dve nové vzácne zvieratá, všetky tri (aj Zlatý jeleň) sa striedajú tak, že naraz je pri dedine najviac jedno. Dole svieti tlačidlo s menom zvieraťa (`#rarePing`), ktoré posunie kameru k nemu; treba naňho ťuknúť. Jeden spoločný kód: `rareTick/rareSpawn/rareUpdate/rareMeet/rareLeave/rareGone/rareShow`, údaje v tabuľke `RARE`.
- **Biela líška:** len v zime (`SEASON.winter`, 1. 12. – 28. 2.), cez deň 7:00–18:00, najskôr 3. deň. Kľuše po lúke pri okraji lesa, o 55 s uteká preč; po ťuknutí dá látku (4, potom 3) a rýchlo uteká preč. Prvýkrát aj **Socha bielej líšky**. Šanca: prvýkrát 55 %, potom 12 % + 5 % za každý deň bez nej (najviac 40 %).
- **Nočná sova:** len v noci (21:00 – 4:00), najskôr 4. deň. Sedí na pníku na voľnej lúke (pred ňou nesmie stáť strom), žmurká, svieti mesačným svetlom, ostane 90 s; po ťuknutí dá kryštály (2, potom 1, 1, 2, 1) a odletí. Prvýkrát aj **Socha nočnej sovy**. Šanca: 50 %, potom 10 % + 4 % za deň (najviac 35 %).
- **Spoločné pravidlá:** medzi dvoma návštevami zvierat aspoň 8 minút (`WORLD.rareLast`); nič sa nezjaví v jaskyni, počas nájazdu, filmu, ducha ani keď je pri dedine jeleň alebo pútnik.
- **Úspechy** (skryté, v skupine Divočina): „Biela stopa“ (líška 1/3/8), „Múdre oko“ (sova 1/3/8), „Strážca divočiny“ (spolu všetky tri zvieratá 3/10/25, `GOT.rare`). Kronika zapíše 1. a 5. stretnutie s líškou a so sovou.
- **Test pre testerov:** `?liska` a `?sova` (zviera sa zjaví za 5 sekúnd, bez odmeny; líška aj mimo zimy).
- Nové textúry: líška 4 snímky 32 × 40, sova 4 snímky 32 × 40 (spolu s pníkom), žiara sa používa existujúca `deerGlow` v inej farbe. Sochy kreslia tie isté funkcie (`foxPix`, `owlPix`).
- Teaser v „Čo je nové“ je zámerne nejasný („Ďalší vzácni hostia“).

## Krok 125 – Skrýša ako vitrína
- **Čo sa zmenilo:** izometrická scéna Skrýše (Phaser `Cellar`, na mobile veľmi oddialená) je preč. Skrýša je celoobrazovkový HTML panel `#colP` s drevenými policami (4 police po 4 veci), funguje rovnako na mobile aj desktope. Telefón: 2 stĺpce vecí, desktop: 4. Hore „← Späť do dediny“, počet vystavených vecí a riadok Strážcu (texty ostali).
- **Veci sú 3D:** každá z 16 vecí je voxelový model (`voxGen` → `voxPrep` → `voxDraw`, vlastný malý renderer na 2D canvase, bez WebGL). Nájdené veci stoja na polici, nenájdené sú tmavá silueta s „?“, nové (v batohu) žiaria a majú štítok NOVÉ.
- **Prezeranie:** ťuknutie na vec otvorí okienko s veľkým modelom. Ťahaním prstom/myšou sa otáča (zotrvačnosť, po chvíli sa sám točí), koliesko alebo dva prsty približujú, dvojklik vráti pohľad. Šípky ‹ › listujú nájdenými vecami (aj ← → na klávesnici), Esc zatvára. Slučka kreslenia beží len keď je okienko otvorené, náhľady na policiach sa kreslia raz.
- **Nové veci:** ťuknutie na „NOVÉ“ vec ju vystaví (`showItem`) a otvorí; tlačidlo „Vystaviť nové veci“ vystaví všetky naraz. Odmena za plnú policu a ostatná logika (`FOUND`, `COLL_SETS`, `showItem`) sa nezmenila, uložené hry fungujú ďalej.
- **Zamknutá vec:** ťuknutie ukáže nápovedu, kde ju nájsť (`COL_HINT`).
- Vstupy do Skrýše (`enterCellar`) ostali rovnaké: ťuknutie na halu, menu haly, „Zísť do skrýše“. Zmizli scéna `Cellar`, okno `#stash`, `uiStash` a staré CSS; pamäť klesne o scénu, nové textúry nepribudli.

### Dodatok ku Kroku 119
- Zimný teaser v „Čo je nové“ a v zozname verzií sa skrýva mimo zimy (mesiace 12, 1, 2). Ukáže sa sám od 1. 12.; `?zima` ho ukáže na skúšku.

## Krok 126 – Vzácny nález
- Keď hráč nájde vzácnu vec (zber surovín cez `rollFind`, truhla v jaskyni cez `openChest`), hore sa ukáže karta `#findC` s točiacim sa 3D modelom (`findCard(id)`, fronta `FINDQ`, po ~6,5 s zmizne sama).
- Ťuknutie na kartu otvorí vec priamo v Skrýši (`openCol` → `showItem` → `openItem`). V jaskyni/pivnici len informuje („Vystav ho v skrýši pod halou“).
- Kým je Skrýša otvorená (`body.incol`), svet v pozadí sa nekreslí (`COL_HID`) a nespawnujú sa vzácni hostia (jeleň, líška/sova, pútnik).

## Krok 127 – Dve nové police v Skrýši + opravy
- Nové police: **Polica hlbín** (zub príšery, banícky lampáš, modrý kryštál, starý kľúč; odmena 10 železa; padajú z truhlíc v jaskyni, `openChest` dáva najprv veci z tejto police) a **Polica vody** (mušľa s perlou, zlatá rybka, fľaša s odkazom, kotva; odmena 20 jedla; občas ich vytiahne rybárska chata, `waterFind` v `produceTick`). Spolu 24 vecí, 6 políc; úspechy `Skrýša` [1, 8, 24], `Plné police` [1, 3, 6].
- Opravy z kontroly: záloha sa nenahrádza starými budovami (`NOSAVE` aj v `saveBld`, `saveDecor`, fakle), validácia a vrátenie zálohy, dve okná sa neprepisujú (`storage` + skrytá karta), časy z budúcnosti sa orezávajú, plán stavby sa po načítaní dokončí, obchod a objednávky nebrať pri plnom sklade, jednorazové odmeny (`addStock(..., force)`) sa nestratia, dedina pod Skrýšou naozaj stojí (`update` skončí pri `incol`), `harvestNode` nezbiera dvakrát, znovu postavená budova preberie pôvodného osadníka (nie ďalší zadarmo), nájazdy najviac raz za 8 minút reálneho času a HP s limitom.
- Jaskyňa: schody sa zapnú, až keď hráč od nich odíde; prepínanie brnenia už nelieči; resize listener v Cross/Valley sa pridáva raz; zvuk jaskyne v `try`.
- Rozhranie: hlavička Skrýše sa zmestí na 360 px, hlášky nad panelmi, Esc zatvára panely, preklad `N z M` → `N of M` pre všetky texty, obrázok Kroniky bez PNG okľuky.

## Krok 128 – Drobné opravy pre malé telefóny
- Z testu „nový hráč na telefóne“ (360 × 640): tlačidlo Stavať v detaile budovy ostávalo pod okrajom okna (sticky tu nefunguje so zoomom), teraz sa po otvorení detailu posunie do dohľadu (`scrollIntoView`).
- Návod 5 a lišta nástroja hovoria, že na telefóne treba stavbu potvrdiť tlačidlom Postaviť. „Nahlásiť chybu“ má vlastný nadpis. Karta vzácneho nálezu sa skryje, keď je otvorený celoobrazovkový panel.

## Krok 129 – Ovládanie na MacBooku a spodný panel
- Príčina problému: každá udalosť `wheel` (aj dvojprstový posun na touchpade) bola jeden krok zoomu. Teraz: dva prsty = posun mapy, štipnutie (Ctrl+koliesko v Chrome/Firefoxe, `gesture*` v Safari) = plynulý zoom, ktorý po 140 ms dosadne na celý krok; ⌘/Ctrl + koliesko tiež zoomuje; koliesko myši = jeden krok (rozpoznáva sa podľa deltaMode / násobkov 100–120).
- Vedľajšie scény (rázcestie, dedina) majú len obmedzený krok zoomu, aby nešaleli.
- Klávesy: 0 základný zoom, H kamera späť na postavu, M minimapa. Minimapa (len počítač, vpravo dole) sa prekresľuje pri odomknutí regiónu; klik/ťahanie presunie kameru.
- Spodný panel v štýle AoE2 (len počítač, `html.desk`): vľavo hlavné tlačidlá, vpravo zoom/mriežka/menovky a minimapa. Stred panela je zatiaľ prázdny (nápad: tam dať kartu vybranej veci).
- Predvolená mierka UI na počítači: 100 % (od 1800 px šírky 120 %, od 2400 px 150 %); uložené nastavenie hráča ostáva.

## Krok 130 – Hero tlačidlá do spodného panela (počítač)
- Hero tlačidlá (Úhyb, Oheň, Akcia, Úder) už neplávajú nad mapou, sú v strede spodného panela. V režime mesta je tam krátky tip na ovládanie.
- Panel je nižší (108 px): hlavné tlačidlá v jednom rade, minimapa menšia. V okne užšom ako 1300 px sa vráti dvojradový panel (128 px). Rozloženie riadia premenné `--barh`, `--zl`, `--zr`, `--cols` v `html.desk`.


## Krok 131 – Jeden režim: Keeper stavia
- Prepínač Hrdina/Mesto je zrušený (`MODE` je vždy `hero`, tlačidlo skryté). Keeper stále behá a stavať sa dá cez Stavať aj za pochodu, aj na telefóne na výšku.
- Nové: Keeper vie stavať. Pri vchode do staveniska (do 3 políčok) sa tlačidlo Akcia zmení na Stavať; trvá ~75 % času osadníka a stavbu dokončí (osadník, čo na nej pracoval, sa uvoľní). Funguje pre všetky stavby aj most (`scanTarget`, `selfDone`).
- Ďalšie kroky (dohodnuté poradie): rozkazy osadníkom z pohľadu Keepera, rast hrdinu (XP), prepojenie dungeonu s dedinou.

## Krok 132 – Rozkazy osadníkom z pohľadu Keepera (oprava na telefóne)
- Rozkazy (označiť strom/rudu/krík na ťažbu) už fungujú v jednom režime: ťukneš na vec a ukáže sa tlačidlo. Na počítači to fungovalo, na telefóne nie.
- Chyba: karta mala triedu `mini` a CSS `.mini{display:none}` pre minimapu ju skryl. Opravené na `.mini:not(.card)`.

## Krok 133 – Jedna postava, ktorú si upravíš
- Koniec štyroch hrdinov. Jedna postava: pohlavie, pleť, vlasy (plešatý/krátke/dlhé), brada, oblečenie (rúcho/brnenie/plášť/kožušiny) s farbou, zbraň (palica/meč/luk/sekera), mount (kôň/vlk/medveď) s farbou.
- Rýchly štart z pôvodných štyroch. Nastavenie v `localStorage` kľúč `uoe-char` (starý `uoe-hero` sa prevezme).
- Zámky: v kóde sú levely pri každej možnosti, kým nie je level hrdinu (`charLevel()`), je všetko odomknuté.
- Ďalej: krok 134 – XP/levely + odomykanie + drop z bossov; krok 135 – skutočné kúzla.

## Krok 134 – Level a odomykanie
- XP (`WORLD.xp`) za príšery v jaskyni (3–8), v nájazdoch a za bossa (60, krypta +30). Level z XP: L2=30, L5=480, L10=2430 (`30·(L−1)²`).
- Level odomyká: lovec 5, barbar 10, luk 4, sekera 8, vlk 6, medveď 12, farby oblečenia 2–9, farby mountov.
- Vzácna korisť z bossa (len drop): biely vlk, ľadový medveď, hnedý kôň. Uložené v `WORLD.chDrops`.
- Tvorca postavy ukazuje level a XP a zamknuté veci označí 🔒.
- Ďalej: krok 135 – skutočné kúzla.

## Krok 135 – Skutočné kúzla
- Tri kúzla na tlačidle Oheň (`CHAR.spell`): Oheň (guľa + výbuch, cd 3 s), Ľad (guľa, menej škody, zmrazí príšeru 2,4–3 s; bossa nezmrazí, cd 3,5 s), Blesk (okamžitý, až 3 ciele v reťazi, cd 4,5 s).
- Funguje v dedine (nájazdy, terče) aj v jaskyni.
- Prepnutie: malé ⟳ v rohu tlačidla (telefón), alebo riadok Kúzlo v tvorcovi postavy. Ľad level 3, blesk level 7.
- Držanie tlačidla stále robí Ohnivý dopad (skok).
- Ďalej: kúzla z lootu bossov, ďalšie kúzla, prepojenie dungeonu s dedinou.

## Krok 136 – Jaskyňa a dedina
- Hĺbka odomyká budovy (`DEPTH_NEED`): kasárne 3., observatórium 6., svätyňa 8., knižnica 11. poschodie. Zámok sa ukáže v menu Stavať aj pri pokuse stavať.
- Pri novej hĺbke príde hláška o odomknutých plánoch.
- Hotové budovy dávajú bonus v jaskyni (`VILLAGE_BUFF`): kováčňa a kasárne +1 škoda, krčma a svätyňa +2 život, knižnica −15 % cooldown kúziel. Bonusy sa sčítajú podľa počtu typov budov a vidno ich v popise budovy.
- Ďalej: nájazdy podľa hĺbky, kúzla z lootu bossov, ďalšie 💡 nápady.

## Krok 137 – Mini udalosti a krčma
- Mini udalosti (`MEV`): každé 4–7 minút karta s voľbou (obchodník, pocestný, truhlica, vlky, oslava). Karta zmizne po 60 s. Odmeny: zlato, drevo, náradie, kryštál, XP.
- Vrany: keď je drevo/kameň/jedlo 60 s plné, prídu (raz za 5 minút), vezmú 20 % a nechajú zlato alebo kryštál. Zatiaľ len hláška, bez animácie vrán.
- Krčma (hotová): pri nej tlačidlo **Hrať**. Kocky (stávka 1/2/5 zlata, dvojica 2×), Hrnčeky (uhádni guľku), Páčenie rúk (ťukaj 8 s, XP raz za herný deň, ťažšie s levelom).
- Ďalej: animácia vrán, tajomstvo krčmára, ďalšie udalosti, „Kým si bol preč" denník.

## Krok 138 – Vrany a denník
- Vrany sú nakreslené kódom: 5 vrán priletí k ohnisku, chvíľu pobehuje a odletí. Strata suroviny a cetka sa pripíšu, keď sú pri ohni.
- „Kým si bol preč“: od 30 minút neprítomnosti ukáže okno Vitaj späť aj denník (`awayLog`): 1 záznam na hodinu, najviac 4. Niektoré dávajú malé odmeny (zlato, jedlo, kameň), krčmové záznamy sa objavia, len ak je krčma postavená.
- Ďalej: tajomstvo krčmára, ďalšie udalosti, smrť s batohom, mini hry navyše.

## Krok 139 – Výber jazyka a preklady
- Pri prvom spustení (kým nie je uložený `uoe-lang`) sa ukáže obrazovka s výberom Slovenčina / English. Predvolené podľa jazyka prehliadača. Test bez výberu: pridaj `?nolang` do adresy.
- Jazyk sa mení aj neskôr: Nastavenia (tlačidlo jazyka) a úvodná obrazovka.
- Doplnené preklady do `enDict`: tvorca postavy, level hlášky, kúzla, bonusy budov, zámky podľa hĺbky, mini udalosti, vrany, minihry v krčme, denník, zápisy v changelogu 133–139.
- Pri novom texte treba pridať kľúč do `enDict` (alebo použiť `LANG === 'en'`). Kontrola neprekladaných textov: `window.__I18NDBG = new Set()` pred štartom a po hraní prečítať `[...window.__I18NDBG]`.

## Krok 140 – Nové jednoduché logo
- Logo je inline SVG (plameň z pixelov + nápis písmom Bold Pixels), nie obrázok. Farby: oranžová, zlatá, krémová.
- Nadpis na úvodke: „Postav osadu“. Zrušené „Osada pod Prastarým stromom“; rozcestie = „Rozcestie“, strom = „Starý strom“.

## Krok 141 – Bez úvodného ducha
- Zrušený automatický štart scénky s duchom (prvá noc). Kód `duchStart` ostáva, ale nikto ho nevolá; tlačidlo `#tDuch` je skryté.

## Krok 142 – Bez ikony ducha
- `#duchBtn` skrytý cez CSS (logika Ducha ostáva). Dev World zostáva.

## Krok 143 – Počítadlo len v menu
- `#rd-stats` (z stats.js) je viditeľný len keď `body.ontitle` (úvodné menu).

## Krok 144 – Nové úvodné menu
- Pozadie `#tBg` = zmenšený záber dediny (webp v CSS). Jeden stĺpec: logo, Nová hra/Pokračovať (pod ním „Deň N“), Dev World, riadok Nastavenia / Pomoc / Novinky. Jazyk `#tLang` vpravo hore. Staré rámy, sviečky, karta a podnadpisy skryté.

## Krok 145 – Domov 2× väčší, hudba len v menu
- Domov = regióny home + e + s + nový `se` (1,1), odomknuté hneď pri štarte (`BIGH`). Okraje medzi nimi otvorené (`REG_EDGES`), bez brodov (`regSeam` vracia {}). More len na prednej strane, les vzadu.
- `RIVER_PTS` predĺžené do juhu, `carveRiverS` vyreže rieku v regióne s. V domovských regiónoch menej lesa (prah .68).
- Obchod s mapou ponúka už len Sever; `regsOwned` nepočíta domovské kúsky.
- Hudba: všetky mp3 zmazané, `music/menu.mp3` hrá v hlavnom menu v slučke (po prvom ťuknutí). `MUS_SET` prázdny → v hre ticho, kým nepríde nová hudba.

## Krok 146 – Vzácne nálezy
- `findOk`/`findDone`: `WORLD.findAt` = skutočný čas ďalšieho možného nálezu. Prvý +2 h, potom +6–14 h. Šanca pri ťažbe 3 % (bolo 14 %), rybárska chata 3 % × k.

## Krok 147 – Upratané menu v hre
- `#cfg` presunutý do hornej lišty (.tbr). Menu: Postava (=výbava + `#gLook` → výber vzhľadu), Kino, Návod, Kronika, Čo je nové, Nahlásiť chybu. Nastavenia: Zvuk/Hudba/Jazyk, hlasitosť, veľkosť, úsporný režim. Hlavné menu dole. `cfgFs`, `heroBtn` skryté.
- `SMOOTH = false` natrvalo (AoE štýl zrušený). `UIS.dev` predvolene false (v3).
- Kino: `body.cine > *:not(#game)…` skryté, bez krúžku výberu a plávajúcich textov. `floatText` ignoruje texty začínajúce „+“.
- Karta nálezu `#findC`: bez časovača, X (`#findX`), pozícia pod úlohami (`findPos`).

## Krok 148 – Keeper zapaľuje fakle
- `takeControl` a `uselSet` len pre `keeper`; zmizlo „Prevziať kontrolu“ a tlačidlo `cCtl` pri osadníkoch.
- `keeperTorch(s)`: v noci (night ≥ .6), raz za noc (`WORLD.kTorchDay`), po 15 s bez ovládania Keeper ide na vyšliapanú cestičku (`WSTAGE ≥ 2`) ďaleko od svetiel (8 políčok) a postaví skrytú ozdobu `fakla` (DECOR). Max 40. Zásah hráča errand zruší.

## Krok 149 – Nové logo a lišty na počítači
- Logo z Gemini (webp, čierne pozadie odstránené flood-fillom) v úvodnom menu.
- html.desk: lišty v štýle loga (kameň/hrdza/zlato), suroviny vľavo, dock len Osadníci+Stavať, +/− pri minimape (`--mw`), `#sPanel` široká mriežka.
- Zrušené: vrany (`crowsTick` sa nevolá), ukážkový plot `fence_demo`, slamené panáky. Chodníčky: `PATH_CFG.steps` [3, 9, 24, 60, 180], zarastanie .08/h.

## Krok 150 – Hudba hneď od výberu jazyka
- Prvé spustenie: stránka ostáva SK, výber jazyka volá `window.__applyLang` (preklad bez reloadu). Hudba v menu sa spustí tým istým ťuknutím (aj `pointerup`/`touchend`/`click` kvôli iOS).

## Krok 151 – Hudba z menu dohrá v hre
- `goWorld` uloží pozíciu pesničky do sessionStorage `uoe-mus`; v hre sa pustí od tej pozície (+ čas načítania), bez slučky. Bez povolenia prehliadača štartuje pri prvom ťuknutí/klávese.

## Krok 152 – Živé pozadie menu, hover, zvuk tlačidiel
- `media/title.mp4` (29 s, 1280×720, slučka cez xfade): kamera krúži nad Dev World, snímky po jednom cez `game.step`. V menu `#tVid` (muted autoplay), v úspornom režime nie.
- Hover: zlatý okraj a zjasnenie pre všetky tlačidlá (len zariadenia s myšou). Klik: vlastný krátky zvuk (WebAudio), `SFX('ui')` sa tesne po ňom nezopakuje.

## Krok 153 – Bez blikania UI pri štarte
- Na začiatku `<head>` skript pridá `html.boot-title`, ak nejde o svet. CSS skryje všetko okrem `#title` (a výberu jazyka, počítadla) a menu ukáže hneď.

## Krok 154 – Pozadie menu v reálnom čase
- `media/title.mp4` nahraté cez CDP screencast v skutočnom čase (predtým `game.step` po snímkach, časť animácií bežala podľa reálnych hodín → zrýchlené). Kamera: elipsa 70 × 35 px za 30 s. Slučka 30 s s 1 s prelínačkou.
- Oprava: `boot-title` sa odstráni po zobrazení menu (inak bol skrytý výber postavy pri Novej hre).

## Krok 155 – Na telefóne chodíš ťuknutím
- Dotyk v dedine: joystick a Úder/Oheň/Úhyb skryté; ťuk na voľnú zem → `moveTo`. `#aMain` len keď nie je idle.
- `fightOn()` = živý nájazdník; `body.fight` zapne joystick a bojové tlačidlá. Jaskyňa bez zmeny.
- Telefón: veľkosť ovládania 85 % (na šírku 80 %), raz prepísané (UIS v4).

## Krok 156 – Pravidlo odozvy
- Pravidlo: každé ťuknutie/klik vizuálne zareaguje do 100 ms; dlhšie veci ukážu progress, nikdy zamrznutú obrazovku.
- `.press` (pointerdown v capture, pasívne) → `scale:.95; opacity:.86`, prechod 80 ms. `touch-action:manipulation` na tlačidlách. Pri `prefers-reduced-motion` bez prechodu.
- Loading: lesk na pruhu (`transform`, beží na kompozítore) sa hýbe aj počas blokujúceho vytvárania sveta (~1 dlhá úloha pri štarte).
- Merania (headless, telefón 390×844): uloženie hry ~0 ms, vstup do jaskyne bez dlhej úlohy > 150 ms, údolie 159 ms, počas hry max 109 ms na snímku.

## Krok 157 – Fittsov zákon
- Dotyk (`html:not(.desk)`): každé tlačidlo má neviditeľný `::after` hitbox aspoň 44 × 44 px (`inset:min(0, (100% − 44px)/2)`). Spodná lišta siaha po okraj (vľavo Osadníci, vpravo Úlohy, dole až po spodok), Menu po pravý horný roh.
- Nastavenia: riadky a posuvníky aspoň 44 px. `Zbúrať` (`.cdel`) vpravo s medzerou 18 px od ostatných.
- Počítač: hitboxy bez zmeny, skratky bez zmeny.

## Krok 158 – Hickov zákon
- Stavať: karty `SBCAT` (5 kategórií budov + Ozdoby, „Ostatné“ pridané k Osade), v karte budovy zoradené podľa doby s nadpisom doby, zamknuté v `<details class=dlock>` (stav `SBLK`).
- Karta budovy: hlavné akcie + vylepšenia viditeľné; `lock` (pozastaviť), `pop` (uvoľniť) a Zbúrať v `<details class=cmore>` „Viac“ (stav `CMORE`).
- Menu: Postava, Kino, Návod, Kronika; pod „Viac“ Čo je nové, Nahlásiť chybu, Noc, Záloha sveta.
- Spodná lišta ostáva 3 tlačidlá (telefón), na PC 2 + Úlohy cez zoznam úloh.

## Krok 159 – pulse / shake
- `pulse(el)`: `scale` 1 → 1.08 → 1 (200 ms) + `.fxglow` (zlatý tieň, animuje sa len opacity, 300 ms). `shake(el)`: `translate` do strán 260 ms. Bez `el` cieľ = posledné stlačené tlačidlo (do 1,5 s a viditeľné), inak `#resBar`.
- Volania `okFx()`: placeBld, placeHut, trade, research, storeUp, addWorker, toggleJob (označenie), rozkaz cez pravý klik, Uložiť zálohu. `failFx()`: v `missText` (každé „Chýba ešte…“).
- prefers-reduced-motion: bez pohybu, len krátka zmena opacity.

## Krok 160 – swapIcon
- `swapIcon(host, html, key)`: ak sa `key` líši od `host.dataset.ik`, stará a nová ikona sú cez seba (grid). Stará: opacity 1→0, blur 0→4 px, scale 1→0,8; nová naopak; 200 ms. Prvé nastavenie bez animácie. Reduced motion: len opacity 120 ms.
- Použité: Zvuk (`snd`/`mute`), Hudba (`mus`/`musoff`), `setBtn` (zámok `lock`/`unlock` a hlavné tlačidlo karty).
- Pozn.: rozmazanie je `filter`, výnimka z pravidla „len transform a opacity“ na výslovnú žiadosť.

## Krok 161 – Gumový okraj
- Mapa: `rubPan(dx,dy)` drží surovú polohu `rubR`, zobrazí `rubAxis` (presah × 0,3, max 60 px obrazovky). Po pustení prsta/myši alebo 120 ms po poslednom touchpad posune `rubBack()` (Back.easeOut 260 ms). Ostatné presuny kamery ostávajú tvrdo orezané (`clampCam`).
- Zoom: `zoomAt(…, soft)` za hranicou s odporom (max ±15 %), `zoomBack` po štipnutí, `zoomSoft` (touchpad) dosadne s pružinou.
- Zoznamy: wheel/touchmove na konci zoznamu posúva deti cez `--rb` (translate), po skončení `rbback` 260 ms. `overscroll-behavior: contain`.
- Reduced motion: návrat 120 ms bez preskočenia.

## Krok 162 – Dôležité okná
- `dimBg(on)`: `#dlgBg` (tmavá vrstva + `backdrop-filter: blur(3px)`, animuje sa len opacity 220 ms), počíta otvorené okná. `stagger(box)`: deti nabiehajú (opacity + translateY 8 px, 200 ms, oneskorenie 50 ms × poradie). `showDlg({kick,title,text,acts})`: jedna `main` akcia zlatá (`warn` = červená), ostatné `.dlgsub`; fronta okien; Esc zavrie; v jaskyni pauza scény.
- Použité: level up (namiesto toastu), korisť z bossa, potvrdenie zbúrania z kontextového menu, Zvitok doby (`#ageSc` priesvitné pozadie + dimBg + stagger, hlavné tlačidlo zvýraznené).
- Reduced motion: bez posunu a oneskorení, len opacity 120 ms.

## Krok 163 – FLIP v okne Stavať
- Klik na `.ditem`: uloží sa rect dlaždice (`flipNext`) a scroll (`SBSCROLL`); po `sbRender` `flipOpen` animuje `#sDetail` z rectu dlaždice (translate+scale, 260 ms), obsah sa zjaví od 35 %.
- `sbBack` → `flipClose`: kópia detailu (`.flipghost`, fixed) sa zbalí na dlaždicu (240 ms, opacity → 0), zoznam sa vráti na pôvodný scroll, dlaždica sa zjaví.
- Reduced motion: len prelínanie 120 ms. Iné panely zatiaľ bez FLIP.

## Krok 164 – reveal()
- `reveal(el, {x, y, dur})`: `clip-path: circle()` z bodu (v px obrazovky) až po najvzdialenejší roh; `reveal(el, {down:true})`: `inset(0 0 100% 0)` → `inset(0)`. Reduced motion: len opacity 120 ms.
- Nová doba (`#ageSc`): kruh zo stredu 400 ms. `showDlg` (level up, odomknuté veci, korisť): kruh z posledného ťuknutia (`clickPt`, do 4 s), inak zo stredu, 360 ms. `.sheet`, `#cfgPanel`, `.full`: MutationObserver na `hidden` → zhora nadol 320 ms.
- Pozn.: `clip-path` je výnimka z pravidla „len transform a opacity“ na výslovnú žiadosť.

## Krok 165 – Ostré suroviny
- `pulse(#resBar)` už nemení `scale` ani `position` (Safari na iPhone nechal vrstvu rozmazanú). Namiesto toho bliknú dlaždice `.r` (opacity 300 ms).

## Krok 166 – Úlohy nad spodnou lištou
- Telefón: `#achv` dostane `bottom` = výška nad spodnou lištou (prepočet cez `--ui`), `dkQ` prepína otvorenie/zatvorenie a `aria-pressed`. `closeSheets` zavrie aj Úlohy.


## Krok 167 – Stavať znova funguje
- Oprava: komentár `//` za obsluhou Úloh (Krok 166) zakomentoval aj obsluhu tlačidla Stavať, takže sa nič nedialo. Kód je teraz na samostatnom riadku.


## Krok 168 – Ostré suroviny (druhá oprava)
- Príčina rozmazania: `#topbar` aj `.res` vnútri mali `zoom: var(--ui)` (0,85), takže riadok surovín bol na 72 %. Čísla mali efektívne 8,5 px. Teraz `#topbar .res{zoom:1}`, čísla 10 px.


## Krok 169 – Keeper žije sám
- V dedine sa pri štarte Keeper neovláda (bez `takeControl` v create a v `applyMode`). Kamera začne pri ňom, `followOn=false`.
- Karta Keepera: tlačidlo `#cCtl` = Ovládať Keepera / Pustiť Keepera. Pustenie: `setCtrl(false)`, kamera prestane sledovať, na počítači sa zruší výber.
- Kým ho neovládaš, ťuk na zem iba zruší výber (existujúca podmienka `ctrlNpc()`), WASD na počítači posúva kameru.
- Jaskyňa a iné miesta (vlastné scény) bez zmeny.


## Krok 170 – Keeper zosadol z koňa
- `KFOOT` (AoE a HD grafika): v dedine má Keeper prefix `k` (pešo, textúry `kF_/kB_` ako v jaskyni), origin 27/30.
- `mountTex()` kreslí len zviera (`mS/mF/mB_idle0`, `_walk0–3`). `horseInit()` nájde voľné miesto pri `home` Keepera, `horseTick()` – zviera sa každých 5–12 s prejde najviac 1 políčko; miesto má voľné okolie 4×4, rýchlosť 0,45.
- Ťuk na zviera = toast. Rázcestie a údolie bez zmeny (jazdí).


## Krok 171 – Vlastný obrázok drevorubača
- Náhľad Drevorubača v Stavať (zoznam aj detail) bral `h_log_A` (obytná chalupa). Nový `wchThumb()` kreslí `SPR.b_wchut`, ten istý sprite ako postavená chata.


## Krok 172 – Krajší kôň
- Nový `drawHorseV(pose, frame)` – pixelový kôň 36×26 z boku, pózy idle (2), graze (2), walk (4). Textúry `hv_*`, pri HD grafike zväčšené `upTex`.
- Starý kôň bol zmenšený HD kôň (46×40): zozadu bez hlavy, privysoký, chvost medzi nohami.
- `horseTick`: režimy graze (6–12 s) / look (2–4 s), smer podľa pohybu na obrazovke. Vlk a medveď ostávajú po starom.


## Krok 173 – UI ďalej od okrajov iPhonu
- iOS Safari (iOS 26) rozmazáva obsah pod stavovým riadkom. Na telefóne `.tb` padding-top 22 px + safe area (predtým 4 px).
- Spodná lišta: padding-bottom 3 px + 35 % safe area (predtým 5 px + celá safe area).


## Krok 174 – Čitateľnejšie úlohy
- Telefón: `.qstrip` písmo 12 px (predtým 16 px), cieľ `.qg` 13 px, kapitola `.qch` 10 px. Šírka karty 190 px bez zmeny.


## Krok 175 – Hladké 3D nálezy
- Nový `voxDrawSmooth`: povrchové voxely sa vkladajú ako guľôčky do hĺbkovej mapy (vnútorne najviac 300 px, potom sa zväčší). Normály z okolia v modeli (polomer 2), na obrazovke sa farba aj normály vyhladia medzi bodmi v podobnej hĺbke. Svetlo na pixel: rozptyl, odlesk, okrajové svetlo, tienenie v záhyboch.
- Maska siluety sa rozmaže a oreže (bez hrboľov), dierky sa vyplnia. Tvary (`voxGen`) bez zmeny. `window.VOX_CUBES = true` vráti staré kocky.


## Krok 176 – Nové modely piatich vecí
- `SDF_ITEMS` (prsten, spona, listok, flasa, kotva): tvary z hladkých funkcií vzdialenosti (guľa, elipsoid, kapsula, prstenec, valec, mäkké spojenie). `sdfModel()` ich vzorkuje v 2–3× hustejšej mriežke (krok 0,3–0,4), normály berie priamo z tvaru, tieň v záhyboch tiež.
- Renderer počíta s veľkosťou bodu `M.h` a odleskom podľa materiálu `M.spec`. Ostatné veci bez zmeny.


## Krok 177 – Nové modely všetkých vecí
- Zvyšných 19 vecí v `SDF_ITEMS` (šum `SDF.n`, šesťhranný hranol `SDF.hex`, reťaz kapsúl `SDF.chain`). Lampáš svieti (`emis`).
- `sdfModel` najprv hrubá mriežka (každý 4. bod), jemne len pri povrchu. Modely sa stavajú na pozadí (`requestIdleCallback`, 6 s po štarte), náhľady v skrýši sa kreslia po jednom.


## Krok 178 – Poriadok pri sklade a v zónach
- `storeFoot()`: po vytvorení obrázka skladu sa pre okolité políčka (nie za skladom) skontroluje, či by postava stála na nepriehľadných pixeloch obrázka. Také políčka idú do `STORE_X` (blokované, patria k skladu – `inStore`, `objTiles('store')`).
- Postavy a ložiská sa kreslia v `tileTop`, budovy o pol políčka inde. Stred zóny je preto `r.x + w/2 + .5, r.y + d/2 − .5` a obrys zóny počíta s výškou terénu.
- `plantableAt`: nič sa nevysadí bližšie ako 3 políčka od hlavnej budovy, skladu a budov.


## Krok 179 – Svetlo počas dňa
- `TOD_K` + `todGrade()`: kľúčové hodiny (úsvit 5:36, ráno 7:00, obed 12:30, podvečer 17:12–18:12, súmrak 19:30, 21:00). Plynulý prechod medzi nimi.
- Shader `GfxFX`: sýtosť, kontrast, tóny v tieňoch a teplé slnko z boku (ráno zľava, večer sprava). Len WebGL, `GFX.tod`.


## Krok 180 – Dážď
- `rainNow()`: bloky po 1,5 h skutočného času, 20 % šanca, nie v zime. `?rain` zapne dážď hneď.
- `#rain`: dve vrstvy čiar cez CSS (len transform), pri reduced-motion bez pohybu. `RAIN.k` plynulo stlmí sýtosť, kontrast a slnko v shaderi. `rainSplash()`: čľapky na zemi (scale + alpha, 260 ms).


## Krok 181 – Lesklá voda
- `waterFx()`: zoznam vodných políčok raz, potom odlesky (`wglint`, alpha tam a späť ~0,7 s) len vo výreze kamery, asi 20 za sekundu cez deň, menej v noci a v daždi. Občas krúžok `wring` (1,4 s). Bez LOWFX.


## Krok 182 – Dym, vietor a iskry
- `WIND` (sila, smer) sa mení každých 15–40 s, plynulo. `puff` dym sa otáča, rastie a ide s vetrom, v daždi nižšie.
- `embers()`: iskry z ohňa na námestí (1 px, ADD), v noci každých 0,09 s, cez deň 0,28 s, len keď je oheň vo výreze kamery.


## Krok 183 – Kôň už nestojí v budove
- Príčina: `horseInit` bežal skôr, než sa nakreslili budovy, a chaty (HOUSES) nemajú políčka v `objectTiles`. Teraz beží o 1,5 s neskôr a miesto (aj každý krok pri pasení) sa kontroluje aj proti obrysom všetkých veľkých obrázkov na mape, dvoru, chatám a stavbám.


## Krok 184 – Úvodná obrazovka
- `#intro` pred hlavným menu: logo, „vibe coded by Robert Ďurica“, odkaz na durica.si. 3,2 s (pri reduced-motion 2,2 s), ťuk preskočí, raz za reláciu (`sessionStorage uoe-intro`). Pri prvom výbere jazyka sa neukáže, `?nointro` ho vypne.


## Krok 185 – Motýle, svetlušky a vtáky
- `critters()`: 5 motýľov (deň), 16 svetlušiek (noc, ADD, blikanie), kŕdeľ 5–8 vtákov s tieňom každých 40–110 s. Všetko len vo výreze kamery, keď odletí z výrezu, presunie sa na náhodnú trávu vo výreze. V daždi a pri LOWFX nie.


## Krok 186 – Stopy práce
- Stromy, ložiská a kríky už mali triesky v `hitFx` (každých 0,55 s). Pribudol prach z kameňa pri každom údere.
- `workFx()`: pri stavbe každých 0,45–0,75 s obláčik prachu a 2 triesky (oblúk hore, dopad, zmiznú), najviac 30 naraz. Len vo výreze kamery, nie pri LOWFX.


## Krok 187 – Osadníci nesú náklad
- `carryTex(k)`: pixelové náklady 9×6 (polená, kamene, železo, zlato, kôš s jedlom, dosky, vrece). Pri chôdzi s `npc.carry` sa náklad kreslí na pleci (podľa najväčšej suroviny), pohupuje sa s krokom.


## Krok 188 – Nikto nechodí cez budovy
- Postavy stoja v `tileTop(x, y)` (stred políčka x−1 na zemi), budovy v `tileTop + (16, 0)`. Obrázok budovy preto zakrýva aj stĺpec `x + w`. `VBLK` (počítadlo) ho blokuje: hlavná budova, chalupy (HOUSES), každá budova v `makeBld` (okrem ciest), pri zbúraní sa uvoľní. Vchod (`bldEnt`) sa počíta až potom.


## Krok 189 – Ročné obdobia
- `SEASON_NOW` podľa mesiaca (dec–feb zima, mar–máj jar, jún–aug leto, sep–nov jeseň), `?obdobie=` na skúšku. Shader mení zelené pixely: jeseň do zlata a hneda, jar sviežejšie, leto teplejšie, zima chladné a tlmené.
- Na jeseň padá lístie (najviac 14 naraz, s vetrom). Len WebGL.


## Krok 190 – Ročné obdobia naozaj
- `seasonPaint()` raz po načítaní prefarbí zelené pixely v textúrach zeme (`ground*`) a stromov (`tr_*`): jeseň koruny podľa stromu oranžová/červená/žltá (smreky zelené), tráva zlatá; zima sneh na zemi 82–92 %, snehové čiapky na horných okrajoch korún; jar ružové a biele kvety na listnatých stromoch, kvety v tráve. Leto bez zmeny. Nové regióny sa prefarbia pri vzniku. Farebný posun v shaderi zoslabený.


## Krok 191 – Sneh na strechách
- `snowRoof()`: v každom stĺpci obrázka budovy čiapka 3–5 px od horného okraja a zasnežená horná časť (do 40 % výšky, smerom dole redšie). Budovy `bk_*`, chalupy `h_*`, sklad, hlavná budova, brána; nové budovy pri vytvorení textúry. Stromy: čiapka do 3 px.


## Krok 192 – Rýchlejšie spustenie
- Profil: pri štarte ~11 s z toho ~9 s `makeGround` (4 regióny po ~2,2 s).
- Cache API `uoe-gnd-1`: po nakreslení sa obrázok zeme (už s ročným obdobím) uloží ako PNG (9 s po štarte, po regiónoch). `gndPreload()` pred štartom Phaseru načíta uložené obrázky (najviac 2,5 s). Kľúč `gndKey()` = región + hash kódu kreslenia zeme, seed, svet, obdobie, odomknuté regióny, most, zoznam budov. Pri zhode sa `makeGround` preskočí. `?nogcache` vypne.
- Test: 12,7 s → 3,5 s.


## Krok 193 – Tlmenejší sneh, chodníky bez snehu
- Sneh na strechách (`snowRoof`) a čiapky na stromoch majú rovnaký jas ako sneh na zemi (na obrazovke ~170–200 namiesto 250). Zem o kúsok viac zasnežená.
- Vrstva vyšliapaných chodníkov je nad zemou, takže hlina na nich ostáva; okraj chodníka má farbu podľa obdobia (zima rozšliapaný sneh, jeseň zlatistá tráva).


## Krok 194 – Vyšliapané cestičky bez snehu
- `drawWear`: v zime pokrytie podľa stupňa 0,72 / 0,86 / 0,95 / 1 / 1 (inak 0,16–1), takže aj slabo vyšliapaná cestička je hlina bez snehových bodiek.


## Krok 195 – Ročné obdobie v Nastaveniach
- `#cfgSeason` (Podľa dátumu / Jar / Leto / Jeseň / Zima), uložené v `localStorage uoe-season`, po zmene uloženie hry a obnovenie stránky. `SEASON_NOW` číta najprv `?obdobie=`, potom túto voľbu.


## Krok 196 – Vzdušnejší svet
- `VIS`: postavy 0,8 × 0,88 (šírka × výška), budovy (`makeBld`) a chalupy 0,76 × 0,7, hlavná budova 0,82. Zmenšuje sa okolo stredu pôdorysu, svetlá, dym a krídla mlyna cez `visP()`. Políčka a pôdorysy bez zmeny.


## Krok 197 – Tlmenejšie farby a tiene
- `tameSpr(im, max)`: pixely jasnejšie ako `max` sa stlmia (g_d_* 150, p_bench 120, p_chest 130).
- Tráva a kríky (DECO_K) majú tieň `castSh` (okrem kameňov a fľakov).
- Postavy: kontaktný tieň `shadowC` stále pod nohami (cez deň 55 %), šikmý tieň uhol −38°, výška 0,34, alpha 0,24. Motýle tlmené farby.


## Krok 198 – Ostré ikony surovín
- `resIcon(k)`: ikona v `#resBar` je PNG 12×12 nakreslené z `ICON[k]` (`iconPng`, cache `ICON_PNG`), `image-rendering: pixelated`. SVG zostáva ako záloha.
- Dlaždice `#resBar .r` bez `transform` a `transition` (aj `.bump`). `pulse(#resBar)` bliká len číslom `b` (opacity), nie celou dlaždicou.

## Krok 199 – Spodné menu až dole
- Telefón: `padding-bottom` docku = 4 px + 35 % safe area (silnejší selektor, predtým vyhrával `html body.mode-hero .dock` s celou safe area).
- iOS 26 v appke z plochy: keď stránka siaha pod stavový riadok a je nižšia ako obrazovka, `--iosgap` = rozdiel a dock sa posunie `translate` až na spodok (`html.iosgap`). `?iosgap=62` na skúšku. `--dkh` počíta viditeľnú časť docku (`innerHeight − top`).

## Krok 200 – Lišty vždy navrchu
- `#topbar` a `#dock` z-index 9000 (pod dialógmi 9490+ a obrazovkami). Telefón: `.full` a `#colP` majú `top: var(--tbh)` a `bottom: var(--dkh)`, takže sú medzi lištami.

## Krok 201 – Úvod s logom
- `#intro` pri každom otvorení stránky, aj pri prvom spustení pred výberom jazyka. Neukáže sa, keď je to reload do 6 s po `pagehide` (`sessionStorage uoe-leave` – prechod menu ↔ hra). `?nointro` ostáva.
- Logo v menu, úvode aj načítaní `width: min(64vw, 270px)`. `#load` má `img.llogo` (src z `#title .logo`) namiesto nápisu.

## Krok 202 – Vzhľad podľa loga
- Farby z loga: kameň `--st1…5`, krv `--bl1/2`, zlato `--au1…3`, tŕne `--thorn` (pixelový pás 24×8, zobrazený 36×12) pod hornou lištou a nad dockom.
- Telefón: horná lišta, suroviny (zapustené kamenné okienka), tlačidlá, dock (stlačené = krvavá červená, odznaky červené so zlatým lemom), karta úloh, `.full` hlavičky, `.sheet`, `.cfgp`. `--wood` a `--fr` sú kameň, takže sa zmenia aj ďalšie okná. Hlavné menu: Nová hra zlatá v kamennom ráme, ostatné tlačidlá kameň. `#ageBtn.ready` zlatý namiesto zeleného. Úvod a načítanie s tmavočerveným pozadím, zlatý pruh.

## Krok 203 – Kríky podľa obdobia
- Scatter kríkov/trávy preskakuje okruh 4,6 políčka okolo `CAMPFIRE` (lavičky, mrazák): suchý krík už neleží pod lavičkou.
- `seasonPaint` má vetvu `veg` pre `g_d_bush/fern/grass/weed` a `bush`: jeseň žltohnedá, zima hnedosivá so snehom navrchu, jar drobné kvietky len na kríkoch; `seasonPaintAll` ich maľuje.

## Krok 204 – Tlačidlá dole znova vidieť
- Zrušený `translate:0 var(--iosgap)` z Kroku 199: iOS 26 v appke z plochy nekreslí fixed prvky pod `innerHeight`, takže posunutý dock bol skrytý. Dock ostáva na spodku viditeľnej časti, pás pod ním má tmavé pozadie `#0d0806`.
- Karta úloh na telefóne: `.qg` 11 px, `.qstrip` 10 px, `.qch` 9 px.

## Krok 205 – Jemnejší dážď, posúvanie v Stavať
- Dážď: 16+8 kvapiek (predtým 26+14), ťah .45, opacity .42 (noc −.17), sýtosť v daždi .86, čľapky .32 a polovičný počet. `#rain .rz` sa škáluje `--rz` = (zoom / najväčší zoom)^.85, min .3.
- Gumový okraj (Krok 161) bral `#sList` ako posúvač a vždy volal `preventDefault`, takže `#sPanel` sa nedal posúvať. Teraz `scr()` nájde skutočný posúvateľný rodič.
- Telefón: `#sPanel:not(.det)` max. 56 % výšky obrazovky.

## Krok 206 – Predmety z Meshy
- GLB z Meshy sa offline vykreslia (Three.js len ako nástroj, nie v hre) do `items/<id>.webp`: 24 otočení × 3 sklony (0, .35, .75 rad), políčko 192 px, ~150–360 kB.
- `voxModel` vráti pre vec s obrázkom ľahký záznam (`lite`), `voxDraw` kreslí políčko podľa otočenia a sklonu; kým sa obrázok načítava alebo ak chýba, kreslí sa starý model. `?stare` vráti staré modely.
- Chýbajú: rybka, flasa, kotva.

## Krok 207 – Nová ikonka a návod na plochu
- Ikonky (`favicon`, `apple-touch-icon`, `icon-192/512`, maskable) z loga z úvodnej obrazovky na tmavočervenom pozadí; odkazy `?v=2`.
- Hlavné menu: tlačidlo `#tInst` → panel `#tInstP` s návodom pre iOS, Android a počítač; návod pre aktuálne zariadenie je prvý a orámovaný. Android má tlačidlo Nainštalovať (`beforeinstallprompt`). V appke z plochy je tlačidlo skryté.

## Krok 208 – Zvitok doby bez reštartu
- `#ageSc .rays` mal 220vmax (na iPhone ~6000×6000 px vrstva) a točil sa; spolu s `backdrop-filter` z `dimBg` to pravdepodobne zhodilo Safari (stránka sa načítala znova). Teraz max 900 px a `scale(2.45)` v transforme. Anglický text tlačidla „Postúpiť do doby“.

## Krok 209 – Ostrejšie 3D predmety
- `items/<id>.webp`: 24 otočení × 2 sklony (.15, .55 rad), políčko 320 px (7680×640). Smer otáčania opravený (frame rastie s yaw doprava).
- `items/<id>-t.webp`: 160 px ikonka pre zoznam a police. Veľký obrázok `itemLoad` len pre otvorenú vec (`openItem`, karta nálezu), `itemKeep` ho po zatvorení uvoľní – predtým sa načítali všetky naraz (~220 MB v pamäti).
- Sklon v okne veci 0 až .8 pre obrázky z Meshy.

## Krok 210 – Prirodzenejšie chodenie a chodníky
- `findPath`: 8 smerov (šikmo len cez voľný roh, cena ×1,414), potom `smoothPath` – priamky medzi bodmi, ak `lineOk` (bez lesa, dvora, plotu, útesu); body každé ~1 políčko, aj medzi stredmi.
- Chôdza: malá odchýlka stopy na osadníka (±0,08), zákruty sa zrežú (0,3), posledný bod presne. `onStep` (šliapanie chodníka) sa volá pri zmene políčka pod nohami, nie pri bode trasy.

## Krok 211 – Strechy a svetlá v zime
- `snowRoof`: čiapka 2–4 px, pod ňou 1 px tieň, ďalší sneh len do 26 % výšky s plynulou (nie prahovou) hrúbkou; farba 146+46·l (zem 166+50·l).
- `makeLight`: plynulý prechod (bez 16 stupňov), teplejšia farba; v zime svetlá ×0,68. Hlavná budova: zrušené 2 okenné svetlá vysoko na streche.

## Krok 212 – Nové vyšliapané chodníky
- Jemná mapa `FW` (4×4 body na políčko). `fwWalk` pri chôdzi každých ~0,22 políčka pridá mäkkú stopu (`fwStamp`, gauss σ 0,65 bodu) presne pod nohy.
- `drawWear` kreslí z `FW` (bilineárne + široké okolie, šum na okrajoch): pošliapaná tráva / udupaný sneh → hlina → tmavá ryha; dlažba (štádium 5) dáva kamene len do hliny. Prekresľuje sa po dávkach (`FW_DIRTY`, 60 políčok / 0,3 s).
- Zarastanie ×0,985 za hernú hodinu (dlažba nie). Uloženie `devworld-fw-v1`; staré `WEAR` sa pri prvom načítaní prevedú (rozmazané).
- Zima: odtlačky nôh (`footprint`, max 260, zmiznú po ~23 s).
- `WEAR`/`WSTAGE` ostávajú pre hľadanie cesty a info o políčku.

## Krok 213 – Pracovníci si nosia sami
- `postHaul`: pracovník na stanovišti výrobnej budovy, keď `buf ≥ 4` a nosič nemá budovu zabratú (`claimC`), vezme až 8 kusov (`n.haul`, jeden z posádky naraz), odnesie do skladu (`nearStore`), cestou späť nesie surovinu (len vizuálne, výroba ju berie zo skladu ako doteraz) a vráti sa k práci.
- Ak cesta neexistuje, tovar ostane pred budovou.

## Krok 214 – Jeden zoznam ľudí, nosič ako profesia
- `PROF` má `cart` (Nosič, ikona `cart`). Osadník s touto profesiou plánuje cez `rolePlan` → `planCarter` (fúrik sa mu pridá), nespadá do `autoWork`/`autoStaff`/výprav. `cartRelease` pri zmene profesie vráti náklad do skladu a uvoľní rezervácie.
- `autoCarters` už nespawnuje nových nosičov, raz zobrazí tip. Ondro a doterajší nosiči ostávajú (zamknutá profesia).
- `uiPeople`: jeden zoznam (hrdina, osadníci, stáli s 🔒), ťuk na meno = kamera + premenovanie.

## Krok 215 – Voľní robia, čo treba
- `haulNeed`: čakajúce odvozy (stavba bez dreva, výroba `buf ≥ 6`, chata drevorubača) vs. voľní nosiči. Ak čaká viac, `autoWork` dá najviac 2 voľným `tmpCart` → plánujú ako nosiči (`planCarter`) a keď nemajú čo, vrátia sa k bežnej práci.
- Zber pre voľných má dôvod v texte (`j.why`), napr. „v sklade treba drevo“.

## Krok 216 – Priorita, kto čaká, skúsenosti
- `WORLD.prio` (★ pri profesii): `autoWork` pridá surovine +400 k potrebe voľných.
- Zoznam: žltá bodka pri čakajúcich (`Nemá čo robiť`, `Čaká…`), v hlavičke `čaká N`.
- `WORLD.xp[key][res]` sa zvýši v `finishJob`; ★ od 15 (−10 % času), ★★ od 50 (−20 %) cez `xpMul` v trvaní práce.

## Krok 217 – Zarovnané ohnisko a miesta na sedenie
- Oheň sa kreslil na `tileTop + (16, 8)`, teda na políčku x+1; teraz na `tileTop` políčka `CAMPFIRE`.
- Lavice: (±2, ±2) okolo ohňa, sú v `objectTiles`. `SPOT_RES` rezervuje miesta (kruh okolo ohňa, 2 sedadlá na lavici); osadník ide k políčku vedľa lavice a pri príchode sa posunie na sedadlo (`seatOff`). Pri ďalšom `plan()` miesto uvoľní. Kruh okolo ohňa od 2 políčok. Fakle v novom svete (18,30) a (24,24).

## Krok 218 – Míňanie a pozdravy

- `scene.crowd(dt)` každý snímok: páry bližšie ako 0,46 políčka dostanú vizuálny odsun `n.ox/n.oy` (max 0,32, vyhladený). Idú proti sebe → každý uhne vpravo. Inak sa odtlačia. Sediaci, ovládaný hrdina a nosič s vozom sa nehýbu.
- Pozdrav: pri prvom priblížení páru (<0,95) šanca 1/6, cooldown páru 90 s. Emote `wave`, krátka pauza `pauseT` vo fáze walk. 35 %: zastavia sa 2–3,5 s a pokecajú. S nákladom len kývnu. Polovica pozdravov má text (Čau!, Ako sa máš?, v zime Brrr, zima!).
- Pri ohni každých 3–7 s niekto zo sediacich ukáže bublinu (rozhovor).

## Krok 219 – Skutočný čas dňa

- `realMin()` = čas telefónu (+ `CLOCK_OFF` na testy: `?hod=21.5` alebo `uoeHour(h)`). `sunTimes()` = východ, západ a poludnie pre `WORLD.city` (predvolene Bratislava) cez vzorec NOAA, časové pásmo a letný čas z telefónu.
- `clock.min` je teraz „čas svetla“: `canonMin()` mapuje skutočný čas po úsekoch (východ−90 min → 4:30, východ → 6:30, poludnie → 12:30, západ → 18:30, západ+90 → 21:30). Všetko staré svetlo, farby a hodiny podľa svetla tak sedí so skutočným slnkom. `clock.real` je skutočný čas na displeji.
- `dayPhase()`: deň (východ–západ), večer (západ–22:00), noc (22:00–východ). `scene.dph`.
- `shiftOn(n)`: cez deň všetci, večer 45 %, v noci 30 % pracovníkov a nosičov (hash meno+deň+fáza). Priraďovanie prác, práca v budovách, nosiči a pomocníci s fúrikom sa riadia `shiftOn`. Ostatní večer idú na 80 % k ohňu, v noci spať.
- Rýchlosť hry už hodiny nezrýchľuje. Tlačidlo Noc/Deň v Dev World posúva `CLOCK_OFF`.

## Krok 220 – Skutočné dni a udalosti

- `WORLD.found` = polnoc dňa založenia, `dayNum()` = deň dediny. Horná lišta: `fmtDate()` (Št 3. dec / Thu 3 Dec) + skutočný čas.
- Jednorazovo sa zmaže uloženie Novej hry (`nw-*` → záloha `bk220-nw-*`, príznak `uoe-real1`). Dev World ostáva, deň sa mu dopočíta.
- Skryté tempo `WORLD.pace` (herné minúty, 6 min hry = 1 deň) poháňa dorastanie stromov (`gtotal()`) a jedlo/pribúdanie ľudí (`meal(quiet)` bez oznamu Večera).
- Udalosti v `WORLD.ev`: `evDue(k,a,b)` (prvý termín o 40 % medzery), `evAt(dni,'eve'|'day')`, `vnow()` = čas + `CLOCK_OFF`.
  - nájazd: večer o 4–7 dní; do 3 h po termíne naživo, neskôr `raidOffline()` (veže ×3 + ľudia/4 proti sile 3+deň/8), správa v `WORLD.awayEv`.
  - loď: cez deň každé 2–3 dni na 4 h; prístav ukazuje `whenTxt()`.
  - biela líška (zima, ±45 min okolo západu, 5–9 dní, 30 min), sova (noc, 5–9 dní, 30 min), zlatý jeleň (deň, 2,5–4,5 dňa, do západu), pútnik (3 h pred západom až hodinu po, 2–3,5 dňa, do rána+30 min). `until` prežije zatvorenie hry, odchod ho nuluje.

## Krok 221 – Počasie podľa mesta

- `CITY` z `localStorage['uoe-city']` (predvolene Bratislava), výber v Nastaveniach cez Open-Meteo geocoding. Mení aj `sunTimes()`.
- `wxFetch()` každých 20 min, `current=temperature_2m,weather_code,cloud_cover,wind_speed_10m`, cache `uoe-wx`. `wxNow()` platí 3 h, inak `null` → staré náhodné počasie. Test: `?pocasie=fog|storm|snow|rain|cloudy|clear|vietor`.
- `wxKind()`: 0–1 jasno, 2–3 oblačno, 45/48 hmla, 51–67 a 80–82 dážď, 71–77 a 85–86 sneh, 95+ búrka.
- Dážď a sneh (`rainNow`, `snowTick`) idú podľa počasia, sneh aj mimo zimy. Hmla = CSS vrstva `#fog`. Búrka = blesk `#flash` (bez neho pri obmedzenom pohybe) a zvuk `SFX('thunder')`. Oblačnosť tlmí slnko (`wxCl`). Vietor `WIND.ts = km/h / 40`.
- `sw.js` (uoe-v3) open-meteo.com neukladá.

## Krok 222 – Sviatky, mesiac, trh a narodeniny

- `holToday()`: mikulas 6.12, stedry 24.12 (večer `shiftOn` = nikto), vianoce 25.–26.12, silvester 31.12, novyrok 1.1, velkanoc (veľkonočná nedeľa a pondelok, `easterOf`), fasiangy (nedeľa–utorok pred Popolcovou stredou). `holTick` raz za deň: oznam, malý darček, bubliny.
- `fireworks()`: 31.12 od 19:00 do 1:00 1.1, výbuchy z bodiek (700–900 ms, len posun a priehľadnosť), pri obmedzenom pohybe zriedka a krátko.
- Mesiac: `moonPhase()`, `moonIc()` v lište v noci (ak je jasno alebo oblačnosť < 60 %), `moonDark()` zosvetlí nočnú tmu až o 28 % pri splne.
- Sobotný trh `marketOn()` (sobota, východ+1 h až západ): stánok pri ohni, obchody lode pri sklade, `tradeN` sa vynuluje.
- Narodeniny `WORLD.bday[key]` (náhodný deň, priradí sa pri prvom pohľade), 🎂 v zozname ľudí, oznam a +3 jedla.
- Vitaj späť: najprv `WORLD.awayEv` (nájazd), loď, Mikuláš, spln, potom náhodné zápisky.
- Letný čas: ide sám z hodín telefónu (už od Kroku 219).

## Krok 223 – Oprava pádov na iPhone

- Príčina: `#ageSc .rays` mal 900 px × `scale(2.45)` a nekonečné otáčanie. WebKit vrstvu rasterizuje v zväčšenej veľkosti (~6600 px štvorec pri 3× = ~175 MB) → „A problem repeatedly occurred“.
- Lúče: plná plocha bez transformu a otáčania, len nábeh priehľadnosti. `gamePause(true/false)` uspí Phaser loop, kým je zvitok otvorený.
- `#dlgBg` bez `backdrop-filter: blur` nad WebGL (tmavšie pozadie namiesto rozmazania).
- Skrýša: `cvFree()` nastaví staré canvasy na 0×0 pred prekreslením a pri zatvorení.

## Krok 224 – Späť zo Skrýše na počítači

- Príčina: `#topbar` má `z-index:9000` (Krok 200) a `#colP` dostal posun pod lištu len na mobile (`html:not(.desk)`). Na počítači lišta prekryla hlavičku s `#colX`, odísť sa dalo len cez Esc.
- `html.desk #colP{top:var(--tbh)}` – skrýša začína pod hornou lištou.
- `.colback::after` na počítači ukáže značku „Esc“ (Esc už skrýšu zatváral).

## Krok 224 – Pokojnejší zoom na Macu

- `zoomCap(z)` (len `DESK`): zmena zoomu za snímok max. `ln(max/min)/4 · dt` (dt 1/120–0,25 s) → celý rozsah ≥ 4 s. Pri prechode cez celý krok z `zoomLevels` zastaví na 200 ms (dead zone).
- Koliesko myši: najviac 1 krok za `4000 / počet krokov` ms (~0,44 s).
- Safari `gesture*` ide tiež cez `zoomSoft` → rovnaký strop.

## Krok 225 – Automatický úsporný režim

- Srdce `uoe-hb` {t, c} každé 3 s; `pagehide`/skrytie → c=1. Pri štarte c=0 a menej ako 120 s → `CRASHED` (len dotykové zariadenia) → `dw-low=1`, `uoe-autolow`, oznam.
- FPS: každé 2 s `actualFps`, medián z 15 vzoriek < 24 dvakrát po sebe → `dw-low=1` na ďalšie spustenie.
- Ručné vypnutie v Nastaveniach → `uoe-lowoff=1`, auto sa už nezapne.

## Krok 226 – Počasie mení prácu

- `wxEff()` (cache 1 s): dážď farma ×1,25, strom ×1,2, chôdza ×0,92; búrka farma ×1,1, strom ×1,3, chôdza ×0,85, ryby ×0,6; sneh farma ×0,7, strom ×1,1, chôdza ×0,8; hmla chôdza ×0,9; vietor ≥ 30 km/h mlyn ×1,3, < 8 km/h ×0,85; jasno a ≥ 24 °C farma ×1,1.
- `prodMul` (aj offline dobiehanie), dĺžka práce pri strome, `pace` chôdze.
- Kúrenie v `meal()`: pri snehu alebo ≤ 0 °C −⌈ľudia/3⌉ dreva za skrytý deň; keď chýba → `COLD` (chôdza ×0,85) a oznam.
- `wxTick()` každých 5 s: oznam pri zmene druhu počasia. Žiadne blesky do stromov.

## Krok 227 – Miesto dediny si vyberieš

- `LAY` {hx, hy, sx, sy} z `nw-layout`: posun hlavnej budovy, ohňa, fakieľ, spania v hale, domovov osadníkov, štartových pozícií a skladu. `LBOX`/`SBOX` = jadro dediny a dvor skladu, pri posune sa pridajú do `RESERVED` (žiadne stromy) a ložiská sa im vyhnú (`LAYBOX`). `gndKey` obsahuje LAY.
- `layAsk()` 1,6 s po štarte: len Nová hra, deň 1, bez budov, `nw-layask` nie je. Test: `?nolay`.
- `layStart/layTap/layDraw/layNext`: lišta `#layBar` hore, ťuk na políčko, zelený/červený obdĺžnik. Platné políčko: tráva, výška 0, bez chodníka, ďaleko od rieky, mimo jaskyne. Sklad sa nesmie prekrývať s dedinou.
- Po potvrdení `NOSAVE`, zmažú sa `nw-*` (okrem layout a layask) a stránka sa znova načíta.

## Krok 228 – Fotorežim v kine

- `#photoBtn` (len v `body.cine`, výnimka v pravidle, ktoré v kine skrýva všetko), záblesk `#photoFl` (bez neho pri obmedzenom pohybe).
- `renderer.snapshot` → canvas s pruhom dole (názov, `fmtDate`, rok, čas, `WX_IC`+teplota, mesto) → JPEG 0,9 → náhľad `#photoP`. Ak beží stmievačka strihu, `resetFX` a 120 ms počkať.
- Uložiť: `navigator.share({files})` (iPhone → Uložiť obrázok), inak stiahnutie `dedina-YYYY-MM-DD.jpg`.
- `cinePOI` berie stred haly z `BUILDING` (posunutá dedina z Kroku 227).

## Krok 229 – Karavana obchodníkov

- `carTick` v `update`: `evS('car')`, cez deň (východ+1 h až západ−2 h), 7–8 dní, s trhoviskom 5–6. `until` prežije zatvorenie hry.
- `carSpawn`: voz `makeWagon()` + obchodník (`pilg` sprite, teplý odtieň), cesta 13–19 políčok od ohňa k `carSpot()`. Klik na voz = sklad.
- `carTrades()`: predaj surovine s najvyšším naplnením (25 % kapacity → zlato /4), vzácna vec za 10 zlata (do skrýše, `findCard`), kryštál 15, náradie 10, železo 5. Limity v `WORLD.carN`.

## Krok 230 – Týždenná kronika

- `WORLD.wk` {k = pondelok týždňa, s = snímka GOT + ľudia + budovy, c = počítadlá udalostí}. `wkInc`: loď, karavana, pútnik, pohladená líška/sova, zlatý jeleň.
- `wkTick` každých 20 s: v nedeľu po 18:00 alebo v novom týždni zapíše `chron('week', text)` a ukáže okno (raz za týždeň, `done`), v novom týždni nová snímka.
- `wkText`: len nenulové veci, slovenské tvary (1 / 2–4 / 5+), rozsah dátumov.

## Krok 231 – Nálady osadníkov

- `moodWhy(n)`: hlad −30, zima −20, dážď/búrka −6, jasno cez deň +6, nočná zmena −10, sedí pri ohni +8, sviatok +15, narodeniny +25, pokec (do 15 min) +5, skúsenosť ≥ 50 +5. Základ 65, rozsah 5–100.
- `moodTick` každých 10 s, vyhladené (12 %). `moodMul`: ≥ 78 → práca ×0,92, < 38 → ×1,12.
- Ikonka `.mood` v zozname ľudí, ťuk ukáže `moodTip` (najviac 3 dôvody).

## Krok 232 – Pripomienka zálohy

- `bkSave` zapíše `SK('bk-last')`. 9 s po štarte: deň ≥ 3, posledná záloha > 7 dní a pripomienka nie častejšie ako raz za 3 dni (`bk-ask`) → okno s tlačidlom Zálohovať teraz.
- Skutočný cloud (Supabase) zatiaľ nie, súbor cez zdieľanie ide do iCloudu.

## Krok 233 – Vydláždené chodníky

- `wearStep`: bez dlažby sa `WEAR` zastaví pod `steps[4]` (štádium 5 len cez `pave`).
- `paveOffer` každých 5 min: ≥ 10 políčok v štádiu 4, najviac raz za 2 dni (`WORLD.paveAsk`), zvýraznenie `paveShow`, okno.
- `pave(L, cost)`: −kameň, `WEAR = steps[4]`, `fwStamp`, prekreslenie. Chôdza na dlažbe ×1,15 (nosiči majú vlastný bonus).

## Krok 234 – Rodiny a deti

- `famTick` každú minútu. `WORLD.couples` [a, b, od]: nový pár najskôr na 2. deň, potom raz za 3 dni zo slobodných pracovníkov (nie hrdina, strážca, nosiči s rolou).
- Dieťa: pár ≥ 4 dni, voľná posteľ v chalupe, jedlo ≥ 20 (−5), raz za 6 dní (`WORLD.kidAt`). Záznam v `WORLD.pop` s `kid` (čas), `par`, `nm` (`KID_NAMES`). `newSettler` → `worker:false`, `npc.kid`, mierka 0,72, rýchlosť 1,2.
- Po `KID_MS` (14 dní) `kid = 0`, stane sa pracovníkom. `wkInc('kid')`.

## Krok 235 – Týždenná výzva

- `WCH` (6 druhov, poradie podľa čísla týždňa), `wchNow()` → `WORLD.wch` {k, i, n, base, done, ann}; suroviny ×(ľudia/4), zaokrúhlené na 10.
- Postup = `GOT[k] − base`. `wchTick` s `wkTick` každých 20 s: oznam novej výzvy, pri splnení vzácna vec do skrýše (alebo 10 zlata), `wkInc('wch')`.
- Riadok `.qrow.wch` navrchu `qList` a `achQ`.

## Krok 236 – Zvuky podľa počasia a času

- Nové vrstvy `rain` (pásmový šum 1,7 kHz) a `drops` (vysoký šum): hlasitosť `RAIN.k`, búrka ×1,4.
- `wind` × (0,4 + km/h / 25), najviac ×1,6. Cvrčky: leto 1, jar/jeseň 0,5, zima 0; teplota ≥ 14 °C plne, ≥ 8 °C 0,4; v daždi 0,2.
- Ranný spev: východ −30 až +100 min, `warble/chirp/thrush` do plánovača; v daždi, snehu, búrke a cez zimný deň sa vtáky vyhodia.
- Prepínač `dw-sndwx` v Nastaveniach pri meste.

## Krok 237 – Zvieratá v dedine

- `animSync` každých 30 s (len Nová hra): sliepky `fc<x>_<y>` pri chalupách (2 na chalupu, max 4 chalupy), ovce `fsheep` pri ≥ 6 ľuďoch. Voľné ohrady `pen.free`, `animalTarget` sa vyhne zablokovaným políčkam.
- Jedlo: v `meal()` +⌊zvieratá/3⌋ za skrytý deň.
- Pes: `makeDog` (3 snímky), `dogTick`: cez deň za strážcom (`keeper`), večer/v noci leží pri ohni, občas `dog` zvuk.

## Krok 238 – Pohľadnica pre kamaráta

- `pcLink()`: dáta zálohy bez ťažkých máp (`fw-v`, kľúče nad 60 kB), JSON → `CompressionStream('deflate-raw')` → base64url, `#pc=z...` (bez kompresie `#pc=j...`).
- Skorý skript v hlavičke: rozbalí do `pc-*` v localStorage, `sessionStorage['uoe-pc']` a otvorí `#w=pc`.
- `PC` svet: `NEW` logika, `SK` = `pc-`, `NOSAVE = true`, bez výberu miesta a pripomienky zálohy, lišta `#pcBar` s tlačidlom Moja dedina.

## Krok 239 – Majstri remesla

- `xpLv`: 15 → ★, 50 → ★★, 150 → ★★★ majster (rýchlosť ostáva max −20 %). `masterOf(n)` → {r, t} podľa najvyššej skúsenosti ≥ 150, tituly `MASTER_T` v mužskom/ženskom tvare (`fem`).
- Pri zbere (`act === 'job'`): majster vo svojom remesle 12 % → náklad ×2 a iskra.
- `chron('master', meno · titul)`, ikonka `.mstr` v zozname ľudí (ťuk ukáže titul).

## Krok 240 – Krajšia dedina: stromy a budovy

- Stromy `tr_*` sú nakreslené nanovo (`tools/art/trees.py`), budovy `b_*`, `hall`, `store`, `hut` premaľované (`tools/art/paint.py`): materiál strechy podľa polygónov `RF`, svetlo zľava, svetlejšie steny. Rozmery budov sa nezmenili. Do hry ich vloží `tools/art/inject.py`. Vrhané tiene budov ostávajú zrušené (Krok 50.3).
- Pixely strechy majú v PNG alfu 252 – podľa nej `snowSpr` kladie sneh (po zasnežení 251). Pri úprave spritu alfu zachovaj.
- `snowSpr` nahrádza `snowCap`/`snowRoof` pre `SNOWY` (stromy a budovy). Jeseň: jedna farba na strom.
- `packVeg`: stromy, tráva, kríky, rákosie, brehové kamene a tiene v jednej textúre `vegatlas`; jednotlivé kľúče fungujú ďalej, ale `getSourceImage()` pri nich vráti celý atlas. Počiatky tieňov sú v `SHO`.
- `vegScan`/`vegCull`: štvorce 256 px, mimo výrezu `cameraFilter = -1`.
- Merané (Dev World, 390×844, MobilePipeline): 6430 → 335 kreslení na snímok, sprity v HTML 885 → 538 kB.

## Krok 241 – Krajšia zem

- `makeGround`: `mudAt` (plynulá hlina + kamienky) a `cobAt` (dlažba z najbližších stredov, svetlo zľava) namiesto `mudC`/`grav` šumu.
- `winterPix`: presvitanie trávy plynulé, mäkké záveje. `seasonPaint` už v zime zem druhýkrát nefarbí.

## Krok 242 – Hrdina, ktorý počúva

- Jedno pravidlo: hrdina zavolaný (tlačidlo `#heroB` alebo ťuk naňho) → čo ťukneš, to spraví (`heroCmd`): zem, strom, kameň, krík, stavba, oheň, jaskyňa. Na počítači to isté pravým klikom. Druhý ťuk na hrdinu otvorí jeho kartu.
- `hw` = rozrobená práca: `heroNext` po dokončení pokračuje na najbližšom rovnakom mieste do 10 políčok; končí pri plnom sklade, inom príkaze alebo pohybe.
- `heroTick`: nájazd ho zapne sám a pri príšere do 3 políčok bije sám; po 45 s bez príkazu sa vráti k svojmu životu (po nájazde po 15 s).
- `heroMul`: ľudia do 6 políčok od vedeného hrdinu pracujú ×0,8 času (iskra). XP: +1 za zber, +4 za stavbu.
- Opravené: značka cieľa (`targetMark`) sa nikdy neskrývala, lebo `else` bolo v komentári.
- Hudba: `MUS_SET` je stále prázdny, čaká na skladby zo Suno (day, night, cave, win).

## Krok 243 – Hudba v dedine

- `music/day1.mp3`, `night1.mp3`, `cave1.mp3` (Suno, −18 LUFS, 112 kb/s, stiahnuté okraje). Ďalšiu skladbu stačí nahrať do `music/` a pridať meno do `MUS_SET`. Chýba `win` a hudba bossa.
- Prvá skladba do 1,5 min, ďalšie o 4–9 min, v jaskyni o 25–60 s. Pri zmene deň/noc sa skladba stiahne a príde správna (`MUS.night`).

## Krok 244 – Skaly, kríky a polia

- `trees.py` kreslí aj kríky (`bush`), `paint.py` → `simple()` presvetlí skaly, drobnosti, polia, most a prastarý strom.
- `snowSpr` aj pre kríky. `winterPix`: hranica lesa v snehu je plynulá.

## Krok 245 – Hrdinu vždy vidíš

- `heroSee`: stromy a budovy, ktoré zakrývajú vedeného hrdinu, majú alpha 0,38 (kontrola každých 0,14 s, len vo výreze).

## Krok 246 – Osadníci, ktorých spoznáš

- `settler(back, pose, f, CP, wear, tool)`: 22×24, kreslí sa 1:1 (mierka 1, deti 0,75), svetlo zľava. Nahrádza `lowChar` v AoE režime.
- `npcLook(n)` → `oblečenie,náradie` podľa profesie, práce, stanovišťa; `npcTex` vytvorí textúru až keď ju treba (kľúč `p1F_walk0|wood,wood`). Farby v `WEAR_P`. V zime šál. Hrdina bez zmeny.

## Krok 247 – Údolie je hotové

- `makeVlGround` kreslí skutočnú zem (lúka, ľan, dlažba, cesty, jazero, sneh), `vlNodeTex` kryštály, ľan, zrúcaniny a truhlicu, `decorate()` les a podrast z obrázkov dediny. Rozloženie zón, uzly a odmeny sa nezmenili.
- Na rázcestí a v údolí sa skryje karta úloh (prekrývala tlačidlo Späť).

## Krok 248 – Hlavná budova rastie s dobou

- Sprity `hall0` (Pravek), `hall1` (Doba kamenná), `hall` (Doba železná). Rovnaký rozmer 205×160 a pôdorys, preto svetlá, fakle aj ťuknutie ostali. Kreslí ich `tools/art/ages.py` z pôvodného `spr/hall.png`, farby strechy sú v `paint.py`.
- `hallIm()` vyberie sprite podľa `WORLD.age`, `hallTex()` nahradí textúru `tcS` (aj so snehom), `hallGrow()` po zavretí zvitku novej doby ukáže prestavbu. Ukážková dedina v menu (`WORLD.demo`) má vždy poslednú podobu.

## Krok 249 – Chalupy rastú s dobou

- Sprity `hut` (Pravek), `hut1`, `hut2`, kreslí ich `huts()` v `tools/art/ages.py`. `hutIm()` vyberá podľa `WORLD.age`, okná sú v `HUT_L`.
- `hutsGrow()` (volá ho `hallGrow`) vymení textúry `bk_hut` a `bs_hut0–2` pod rovnakým kľúčom, vráti ich všetkým obrázkom a obnoví svetlá. V Dev World ostávajú vedľa seba podoby 1 a 2.

## Krok 250 – Rieka a most

- `WETM` (plní ho `makeGround`): hĺbka vody po pixeloch. `winterPix` podľa nej kreslí ľad, vodu a kryhy, preto rieka pokračuje aj pod mostom a nie je z políčok. `wetS(x, y)` = to isté pre bod na mape.
- `brShade` = tieň mosta na hladine, dláždený nástup na oboch koncoch, okraj piesku ide podľa `wetV`.
- `riverTidy()` posunie stromy z vody a spred mosta (políčko na ťažbu ostáva), zmaže kríky vo vode a trstinu nechá len v trsoch. Trstina = `makeReed()` (`reed`, `reed2`).
- **Safari nemá `ctx.filter`:** rozmazanie robí `softDraw()`. Tieň pod stromami (`castSh`) je elipsa. Pri skúšaní pre iPhone v Chrome zmaž `CanvasRenderingContext2D.prototype.filter`.
- `snowSpr`: holý kmeň pod korunou sa nesneží.

## Krok 251 – Pokojný začiatok

- Poradie: okno „Kde bude dedina?“ (hlavné tlačidlo = Začať tu) → návod `TUT` (9 krokov) → karta cieľa. `tutBusy()` drží oznamy, sviatky, výzvu týždňa a prácu osadníkov, kým hráč nedôjde ku kroku 4. V pohľadnici (`#pc=`) sa návod nespúšťa.
- `TUT[].in` = čo sa spraví na začiatku kroku, `tutFree()` pustí hrdinu, `tutLook()` posunie kameru. Počas návodu je karta cieľa skrytá (`body.tuton`).
- Karta `#qCard`: hlavný cieľ + `gSub` (ako na to). V I. kapitole bez vedľajších úloh, potom 2 najbližšie k splneniu. Keď je stavba cieľa položená, `siteOn()` ukáže, že treba len počkať alebo poslať hrdinu.
- Číslo na Úlohách = kroky do konca kapitoly. Nová dedina (I. kapitola) pracuje aj na Štedrý večer.

## Krok 252 – Menej čakania

- `goalNeed()` = suroviny, ktoré chýbajú na hlavný cieľ. `autoWork` im dáva +200, ak má dedina aspoň 2 jedlá na človeka (hviezdička hráča má stále 400).
- Dosky: cieľ 30 (bolo 60), `sawmill.prod.every` 20 s (bolo 30). Nová hra začína so 60 drevami.
- Zaseknuté stavby, 3 príčiny: (1) staviteľa si zobrala budova ako pracovníka (`lostT` po 4 s stavbu uvoľní), (2) jediný vchod bol v stĺpci, ktorý si budova sama zablokuje (`bldEnt` ho pri novej stavbe neponúkne, staré stavby si ho uvoľnia), (3) zastavaný osadník dostával stavbu stále dokola (`badW`, `failJob` ho presunie k ohňu).
- Meranie: `scene.sys.step(t, 100)` v slučke bez kreslenia zrýchli hru, robot plní hlavné ciele.
- Chalupy `hut1` a `hut2`: okná a dvere sú kosodĺžniky podľa sklonu steny (`win`, `door` v `tools/art/ages.py`), body svetiel v `HUT_L` sú posunuté s nimi.

## Krok 253 – Nové budovy, tiene a názvy dôb

- Doby: Raný stredovek, Vrcholný stredovek, Renesancia (`AGES[].name`), v lište Vek I až III. `WORLD.age` ostáva 0 až 2.
- `tools/art/ages.py`: `huts()` kreslí `hut0–2` (steny, okná, okenice, sudy, drevo, brečtan), `hallwalls()` mení steny hlavnej budovy a pridáva zástavy, `wonder()` vykreslí Plameň predkov (`b_wonder`). Predlohy `hut.png` a `hall.png` sa nemenia; `inject.py` vloží `hut0` ako `hut` a `hall2` ako `hall`.
- Tieň v `sprPack()`: zo spodnej hrany spritu so sklonom 0,5 na bok, mäkký presah doprava a tmavší dotyk pri zemi. Okraj obrázka je `PAD = 6`, aby sa vľavo neodsekol.

## Krok 254 – Jaskyňa, súboj a most

- Tlačidlá v jaskyni a na rázcestí: pravidlo `html:not(.desk) :where(button…){position:relative}` prebíjalo `position:absolute`. Teraz má nulovú váhu (`:where` aj na začiatku).
- `makeCaveRoom()`: dlaždice v izometrii, rady kameňov, mach, trhliny, suť, fakle z `cvTorch()`. `makeDark(96/140)`, okraj tmy .66. `fit()`: na výšku sa počíta s .72 šírky miestnosti.
- Boj: po vyčistenom poschodí +2 srdcia (`floorClear`), východ sa neozve, kým je príšera bližšie než 130 bodov, `askFloor` ponúka poschodie hneď za každým porazeným bossom.
- Meranie robotom (10 pokusov, poschodia 1 až 5, základná výbava): bez uhýbania 0/10, s uhnutím pri polovici útokov 6/10, pri 85 % 9/10. Pred zmenou bez uhýbania padal na 3. a 4. poschodí.
- `firstOrder()`: prvých 5 kusov náradia a 30 dosiek ide 1,8× rýchlejšie a kováč smie vziať aj odloženú zásobu železa (`KEEP_IN` ho predtým blokoval). `PRICE.bridge` 2 (bolo 3).
- Dvere: stavba pred vchodom chaty drevorubača ju natrvalo zablokovala a `planCutter` hľadal cestu v každom snímku (87 % výkonu). `onDoor()` také miesto nedovolí, `fixDoors()` presunie zastavaný vchod, `planCutter` bez cesty 3 s čaká.

## Krok 255 – Div sveta a zlato

- Div sveta na 3 etapy: `WST` (podstavec, obelisk, večný oheň), `r.wp` zaplatené, `r.wb` hotové, `wHold(r)` čaká na zaplatenie, `scene.wonderPay()`. `BLD_DEF.wonder.cost` je cena prvej etapy, `full` celá. Staré stavby bez `wp` majú zaplatené všetko.
- Nový cieľ kapitoly IV: 3 objednávky alebo obchody. Zlato bolo dovtedy neviditeľná stena: dedina ho za 100 minút vyrobila asi 6, Div chcel 90.
- Ceny: `PRICE.wonder` 1.2 (bolo 1.5), Renesancia × 1.5 (bolo × 2), Kasárne 30 dreva a 26 kameňa v základe. `FIRST_N.weaver` 10.
- `reachMap()` / `canReach()`: mapa dosiahnuteľných políčok od hlavnej budovy, prepočíta sa po zmene prekážok (`BV`) alebo po 10 s. `findPath` podľa nej hneď odmietne nedosiahnuteľný cieľ, `nearStore` a `fixEnt` vyberajú len dosiahnuteľné miesta.
- `unstick(n)`: kto ostal zastavaný bez cesty von, vráti sa k ohnisku.
- Meranie robotom (2 behy, bossovia sa rátajú ako porazení po 5 a 7 minútach): Plameň predkov po 131 a 132 minútach, predtým ani po 164.

## Krok 256 – Celá dedina starne s dobou

- Kresby budov podľa doby: kľúč `b_xxx@0|1|2` a `store@0|2`, vyberá `ageSpr()`, chýbajúca doba = základná kresba. Maľuje ich `tools/art/paint.py` (tabuľka `AGE`), strecha sa zapisuje s alfou 252 kvôli snehu.
- `agesGrow()` pri novej dobe vymení textúry skladu a budov a postupne prekreslí cesty (30–70 ms v prehliadači na serveri).
- Cesty: `gravel()` vo Vrcholnom stredoveku, `cobble()` v Renesancii, len vo vychodenom strede. Dlažba od hráča ostáva samostatná.
- `storeFloor()`: podlaha pod skladom namiesto tmavého tieňa na tráve.

## Krok 257 – Dedina žije

- Prestávky: tabuľka `USE` (budova → texty, bublinky, nálada), `planUse()` raz za 5 až 8 minút na človeka, naraz najviac pätina dedinčanov. `n.useOk` dá +9 k nálade na 12 minút. V teste berú 4 až 5 % času, dĺžka hry sa nezmenila (134 minút).
- Deti: `planKid()` a `KID_ACT` (naháňačka, schovávačka, zvieratá, pomáhanie, studňa). Prvé dieťa už deň po vzniku páru.
- Prosby: `WISH`, `wishTick()`, `wishOpen()`; výkričník `ask` nad hlavou, prvá po 2,5 až 4 minútach, ďalšie po 8 až 13. `WORLD.promise` = sľúbená budova, odmena v `bldDone`.
- Oprava: `WORLD.xp` používal hrdina (číslo) aj osadníci (objekt). Teraz `WORLD.hxp` a `WORLD.sxp`, starý záznam prevedie `xpMig()`; pokazený sa odhadne ako 5 za príšeru a 60 za bossa.
