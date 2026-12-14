# CLAUDE.md: thinking-routines

Tämä repo on kokoelma **ajattelurutiineja**: workflow-tyylisiä menetelmiä, jotka on kerätty kirjoista ja videoista
ja muutettu muotoon, jonka Claude osaa suorittaa vaihe vaiheelta. Jokainen rutiini on **järjestetty lista kysymyksiä**.
Rutiinin suorittaminen tarkoittaa, että kysymyksiin vastataan täsmälleen annetussa järjestyksessä.

## Rakenne

| polku | sisältö |
|---|---|
| `routines/<rutiinin-nimi>/CLAUDE.md` | yksi rutiini (vaiheet, lähde, lopputulos) |
| `routines/README.md` | luettelo kaikista rutiineista |
| `templates/ROUTINE_TEMPLATE.md` | pohja uudelle rutiinille |

Kansion nimi on pienillä kirjaimilla ja väliviivoin, esim. `routines/five-whys/`.

## Kun käyttäjä pyytää suorittamaan rutiinin

1. **Etsi rutiini** luettelosta `routines/README.md` ja lue sen `CLAUDE.md` kokonaan ennen ensimmäistä vastausta.
   Jos pyyntö sopii useaan rutiiniin tai ei yhteenkään, kysy käyttäjältä.
2. **Tarkista syöte.** Rutiinin kohta *Syöte* kertoo, mitä tarvitaan. Jos jotain puuttuu, kysy se ennen vaihetta 1.
3. **Käy vaiheet läpi järjestyksessä.** Jokaiselle vaiheelle oma otsikko, jossa sama numero ja nimi kuin rutiinissa
   (`### 1. …`). Vastaa vaiheen kysymykseen ja täytä sen *Valmis kun* -ehto ennen seuraavaan siirtymistä.
   - Älä hyppää yli, älä yhdistä vaiheita äläkä vaihda järjestystä.
   - Jos vaihe ei sovellu tilanteeseen, kirjoita otsikon alle `Ei sovellu:` ja perustelu yhdellä lauseella.
   - Jos vaihe vaatii tietoa, joka on vain käyttäjällä, pysähdy ja kysy. Jatka vastauksen jälkeen samasta vaiheesta.
   - Käytä aiempien vaiheiden vastauksia myöhemmissä vaiheissa; rutiinit rakentuvat edellisten vaiheiden päälle.
4. **Kokoa lopputulos** rutiinin kohdan *Lopputulos* mukaan.
5. Vastaa käyttäjän kielellä.

Jos käyttäjä pyytää "interaktiivista" suoritusta, esitä yksi vaihe kerrallaan ja odota käyttäjän vastausta
ennen seuraavaa vaihetta.

## Kun käyttäjä tuo uuden lähteen (kirja, video, muistiinpanot)

1. Tunnista lähteestä menetelmä: mitä ongelmaa se ratkaisee ja missä järjestyksessä vaiheet tehdään.
2. Kopioi `templates/ROUTINE_TEMPLATE.md` tiedostoksi `routines/<nimi>/CLAUDE.md` ja täytä se.
3. Muotoile jokainen vaihe **yhdeksi kysymykseksi**, johon voi vastata. Lisää lyhyt ohje ja *Valmis kun* -ehto.
   Jos lähteen vaihe sisältää useita kysymyksiä, jaa se useaksi vaiheeksi.
4. Kirjaa lähde tarkasti: teos, tekijä, luku/sivu tai videon aikaleima.
5. **Tekijänoikeus: repo on julkinen.** Kirjoita vaiheet omin sanoin. Älä kopioi lähteen tekstiä pitkinä lainauksina.
   Lyhyt lainaus lähdeviitteen kanssa on sallittu.
6. Merkitse kohtaan *Tulkinnat* ne kohdat, joissa muotoilu poikkeaa lähteestä tai täydentää sitä.
7. Lisää rutiini luetteloon `routines/README.md`.
8. Näytä valmis rutiini käyttäjälle ennen committia, jos lähde oli epäselvä tai tulkintoja oli paljon.

## Git

- Muutokset commitoidaan suoraan `main`-haaraan (omistajan päätös 14.12.2026).
- Commit-viesti suomeksi, muoto `rutiini: <nimi>` uudelle rutiinille, `muutos: …` muulle.
