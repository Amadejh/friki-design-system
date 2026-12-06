# Objave na družbenih omrežjih

Ta razdelek obstaja zato, da je naročilo ena poved. Namesto opisovanja postavitve
poveš tip objave in podatke — "uradna objava: seja UO ŠO FRI, 10. 11. 2026,
18.00, P20" — vse ostalo pa je določeno tukaj. Kar je spodaj zapisano kot
vrednost, se ne izbira sproti.

## Dva formata

Objava je **1080 × 1350** (4 : 5). Več strani je oštevilčenih in jih Instagram
prikaže kot vrtiljak; prva stran mora delovati sama, ker jo večina vidi edino.

Zgodba je **1080 × 1920** (9 : 16). Spodnja tretjina ostane prazna za nalepke in
za vrstico s sporočilom — vanjo ne postavljamo besedila, ki ga je treba prebrati.

## Dve ogrodji

Vsaka objava stoji v enem od dveh ogrodij. Tretjega ni.

### Terminal — privzeto ogrodje FRIKI

Rdeče ozadje s pikselnim raztezanjem obročev, na njem bela kartica, ki posnema
okno namiznega sistema. To je glas znamke: suho tehnično pohištvo in ena glasna
rdeča.

Ozadje je polno polje `accent`, obroči so en odtenek temnejši (`#ce2a1f`),
rastrirani na mrežo 10 px, s središčem zunaj kadra in rahlo nepravilnim robom.
Obroč nikoli ni pravi krog.

Okno ima rob 4 px v `#fffaf7`, levi in desni odmik 58 px. Naslovna vrstica je
visoka 70 px v `#2e2c2b`; v njej je levo kvadrat 98 px v `accent` s številko
strani v `mono` 700/31, nato naslov v `mono` 400/25 v `#c9c6c2` s črkovnim
razmikom 0,05 em, desno pa trije gumbi po 62 px — pomanjšaj, povečaj, zapri —
ločeni z 2 px navpičnicama v beli pri 40 % krivosti. Naslov je vedno zapisan kot
`friki – <področje> – <podstran>`, z male začetnico in pomišljaji.

Telo okna je belo, z odmiki 52 px zgoraj, 56 px ob straneh in 46 px spodaj.

Spodaj levo stoji beli logotip FRIKI, širok 216 px, 54 px od dna. Spodaj desno
je števec strani v `mono` 700/25 v beli pri 82 % krivosti, s črkovnim razmikom
0,12 em, zapisan `01 / 03`. Števec je tudi pri enostranski objavi.

### Nevtralno ogrodje — zunaj sfere FRIKI

Za gradivo organov, kjer FRIKI ni avtor: študentski svet, volitve, uradna
obvestila fakultete. Kremno ozadje `#f3e9da`, rdeča `#d4202a`, črnilo `#16161b`,
papir `#fffdf7`. Naslovi v `Source Serif 4` 700, vse ostalo v `Archivo`.
Zgoraj tanek rdeč pas 16 px, vsebina na belem lističu s črnim robom 7 px in trdo
senco brez zabrisa.

V tem ogrodju ni znaka FRIKI, ni rdeče znamke `accent` in ni terminalskega okna.
Če objava hkrati nosi znak FRIKI in nastopa v imenu organa, je ogrodje izbrano
narobe.

## Stalne komponente terminalskega ogrodja

**Uvodna vrstica.** `mono` 700/24 v `accent`, ena poved, konča se s piko. Pove
kontekst, ki ga naslov ne more nositi. Če ne pove nič novega, je ni.

**Naslov.** `Archivo Black` 84 px, višina vrstice 1,0, črkovni razmik −0,018 em,
velike tiskane, barva `#141414`. Največ dve vrstici. Višina vrstice ne gre pod
1,0, ker se strešice na Š in Č zaletijo v vrstico nad sabo.

**Rdeča palica.** 142 × 11 px v `accent`, 30 px pod naslovom in 34 px nad
vsebino. Odpira vsebinski del in se na strani pojavi enkrat.

**Vrstica s podatkom.** Kvadrat 66 × 66 px z robom 4 px v `accent` in zaobljenim
vogalom 7 px, v njem črtna ikona; ob njem krepak naslov `Archivo` 700/30 in pod
njim razlaga `Archivo` 400/23 z višino vrstice 1,42 v `#4d4a46`. Med vrsticami
2 px črta `#e6e3df` z odmikom 24 px. Tri do štiri vrstice na stran, nikoli pet.

**Oštevilčen seznam.** Rdeč kvadratek 34 px s številko v `mono` 700/20 v beli,
besedilo `Archivo` 400/25. Uporablja se za dnevni red in postopke.

**Podpisni blok.** Ločen z 2 px črto. Levo podatki o kraju, datumu in vabljenih,
desno ime in funkcija podpisnika.

## Tipi objav

### 1. Uradna objava organa

Sklic seje, vabilo, obvestilo, razpis. Terminalsko ogrodje, dve strani.

Prva stran nosi naslov dogodka in tri vrstice s podatki: datum z uro, prostor z
naslovom, obseg (koliko točk, kaj se odloča). Brez uvodne vrstice — naslov je
dovolj. Druga stran nosi celotno uradno besedilo: pravno podlago, sklic, dnevni
red kot oštevilčen seznam, vabljene in podpis.

Uradnega besedila ne krajšam in ne preoblikujem; tipografsko poenotim le zapis
ure in datuma. Kjer je dokument podpisan elektronsko, potrdila o podpisu ne
prerisujem — na omrežju ne pomeni nič, vsebuje pa številko potrdila.

Potrebujem: naziv organa in dogodka, datum, uro, prostor z naslovom, dnevni red,
podpisnika z nazivom in koga se vabi.

### 2. Najava dogodka

Kviz, zabava, izlet, delavnica. Terminalsko ogrodje, ena stran, izjemoma dve.

Naslov je ime dogodka, ne opis. Pod palico dve do tri vrstice: kdaj, kje, cena
ali prijava. Zadnja vrstica vedno pove, kaj mora človek narediti — prijava,
povezava, pridi. Če je dogodek plačljiv ali omejen, to stoji na prvi strani.

Potrebujem: ime, datum, uro, lokacijo, ceno ali "brezplačno", način prijave.

### 3. Programska objava

Razlaga ene zaveze ali teme, tipično vrtiljak petih strani, kot serija o
dostopu do fakultete. Terminalsko ogrodje.

Vsaka stran je ena tema: uvodna vrstica poda trditev, naslov jo poimenuje v
dveh besedah, pod palico sta dve vrstici s konkretnima ukrepoma. Številka v
naslovni vrstici okna teče `01`, `02`, `03` in se ujema s številko teme, ne s
številko strani v vrtiljaku.

Potrebujem: seznam tem in za vsako dva konkretna ukrepa z argumentom.

### 4. Predstavitev kandidata ali člana

Terminalsko ogrodje, dve strani: portret na prvi, besedilo na drugi.

Besedilo je v prvi osebi, kratke povedi, brez nazivov pred imenom. Zaveze so
oštevilčen seznam, največ štiri. Zaključi poziv k volitvam ali k stiku.

Potrebujem: ime, letnik in program, funkcijo za katero kandidira, tri do štiri
zaveze, fotografijo.

### 5. Zahvala in rezultat

Terminalsko ogrodje ali čisto rdeče polje brez okna, ena stran.

Tu okno lahko odpade: velik napis na rdečem ozadju, znak in nič drugega. Številk
rezultata ne objavljamo, dokler niso uradne.

Potrebujem: eno poved in podatek, ali so rezultati uradni.

### 6. Rekrutacija

Terminalsko ogrodje, ena stran plus zgodba. Naslov je poziv, pod palico seznam
zaželenih veščin kot oštevilčen seznam, zadnja vrstica pove pot do prijave.

Pri rekrutaciji je dovoljen fotografski ali 3D prizor namesto pikselnega ozadja,
ker gre za oglas in ne za obvestilo. Okno ostane.

Potrebujem: rok prijave, seznam veščin, kam se prijavi.

### 7. Praznik in čestitka

Čisto rdeče polje brez okna, ena stran, brez datuma in brez podatkov.

Ena vrstica v `Archivo Black`, velika, vodoravno sredinsko, pod njo največ ena
poved v `Archivo` 400. Znak FRIKI na dnu. Brez uvodne vrstice, brez palice, brez
števca. Praznična grafika ne oglašuje ničesar — če ji dodajamo dogodek, to ni
več čestitka, ampak najava.

Potrebujem: povod in ali gre čestitka ven v imenu FRIKI ali organa.

### 8. Zgodba

Zgodba povzame objavo, ne ponovi je. Naslov, en podatek, poziv.

Če zgodba vsebuje povezavo, je nad spodnjo tretjino črtkan rdeč okvir
620 × 146 px z zaobljenim vogalom 26 px in nad njim vrstica "GLASUJ TUKAJ ↓"
oziroma ustrezen poziv. Okvir je prostor, kamor se v aplikaciji prilepi nalepka
s povezavo — ni gumb in ne vsebuje besedila.

## Pravila, ki veljajo povsod

Datum se piše `10. 11. 2026` s presledki, ura `18.00` s piko, razpon `9.00–17.00`
s pomišljajem brez presledkov. Pred dvopičjem ni presledka.

Naslov v velikih tiskanih nikoli nima višine vrstice pod 1,0, sicer se strešice
zaletavajo. Enako velja za vsak napis s Š, Č ali Ž.

Besedilo se ne postavlja v `accent` pod 24 px — za rdeče besedilo v velikosti
odstavka obstaja `accent-text`.

Znak FRIKI stoji le tam, kjer je FRIKI avtor. Na gradivu organa ga ni, tudi če
ga je pripravil član FRIKI.

Posnetka zaslona ne povečujem čez izvorno velikost. Če je dokument dosegljiv kot
PDF ali besedilo, ga postavim na novo; če ni, povem, da bo mehak.

Grafika ne trdi ničesar, česar vir ne pove: nazivi, zneski in datumi se prepišejo
in ne sklepajo.

## Odprto vprašanje

Telo teh predlog je trenutno postavljeno v `Archivo`, ne v `Barlow Condensed`, ki
je v tem sistemu zapisan kot `sans`. Tako so bile potrjene vse dosedanje objave.
Preden to postane pravilo, se je treba odločiti: ali `Archivo` postane pisava
teles za družbena omrežja, ali pa predloge preidejo na `Barlow Condensed`.
