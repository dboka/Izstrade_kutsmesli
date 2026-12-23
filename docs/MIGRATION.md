# Operatīvā vietne

No 2026. gada 23. decembra darba vietne ir https://dboka.github.io/Izstrade_kutsmesli/.
Repozitorija: https://github.com/dboka/Izstrade_kutsmesli.
Iepriekšējā TESTING_MANURE_SPREADING lapa saglabāta kā datēts arhīvs ar izslēgtu automātisko atjaunošanu.

## Datu un publicēšanas ritms

- GitHub Actions `operations.yml` iegūst prognozes un satelītus četras reizes dienā: 00.35, 06.35, 12.35 un 18.35 Latvijas laikā. Rezerves ierosinājumi atkārto nepabeigtu pārbaudi; jau publicēts pilns termiņš tiek izlaists.
- Autorizētā Windows darbstacija katru stundu plkst. :20 nolasa jaunākos CLIDATA novērojumus un aprēķina sasalumu. Nepieciešama ieslēgta darbstacija, piekļuve avotam un tīklam. Instalācija: `scripts/install_publish_hourly.ps1`; uzdevums `Izstrade Kutsmesli Hourly Frost Publication`.
- Publicētā `thermal-feed` atzara saturs ir tikai atvasināti rezultāti un kontrolpunkts. Oracle pieslēguma dati un avota novērojumi netiek augšupielādēti. `main` un `thermal-feed` raksta atsevišķi procesi, tāpēc stundas aprēķins nekonfliktē ar prognožu atjaunošanu.
- Pēc stundas rezultāta publicēšanas darbstacija ierosina Actions ar `publish_only=true`. Darbplūsma importē atvasināto rezultātu, pārbauda datus un izvieto vienu GitHub Pages artefaktu; prognozes un satelītus šajā palaišanā nelejupielādē.
- Koda izmaiņas `main` automātiski izvieto lapu. Manuālai pilnai avotu pārbaudei palaist Actions ar `publish_only=false`.
- Sasaluma stāvokļa momentuzņēmumi tiek saglabāti 00.00, 06.00, 12.00 un 18.00, tikai ja ir precīzās stundas novērojumi. Esošais nemaināmais :35 avotu iegūšanas arhīvs saglabāts ar patiesajiem laikiem.

GitHub Secrets: `HSAF_USER`, `HSAF_PASSWORD`, `CDSE_USER`, `CDSE_PASSWORD`. GitHub Pages avots: **GitHub Actions**. Publicēšanas žurnāls ir Actions darbplūsmas palaišanās; darbstacijas žurnāls ir ignorētajā `data/local/publication/hourly.log`.

Ja avots īslaicīgi kavējas, karte saglabā pēdējo derīgo sasaluma rezultātu tā 9 stundu derīguma robežās un rāda novērojuma laiku. Trūkstoši vai novecojuši dati netiek pasniegti kā riska neesamība. Mitruma modelis ir bloķēts izstrādes fāzē; datu slāņi saglabāti.

## Pages apjoms

Pages artefakts tiek ierobežots līdz 850 MB. Vecāki nemaināmi operatīvā arhīva objekti, prognožu versijas un sasaluma metriku faili vajadzības gadījumā tiek ielādēti no šīs pašas publiskās GitHub repozitorijas. Sākotnējie faili Git paliek pilnā apjomā; to izvēle un arhīva laika sasaiste nemainās. Aktuālie dati, klasifikācijas, kartes ģeometrija un saskarne vienmēr atrodas Pages artefaktā.
