# Praktijkvragen voor onderhoud

Geef een agent in een nieuwe context alleen de vraag en eventuele
bronstukken. Gebruik bij vergelijking van versies dezelfde bronversies,
hetzelfde model, dezelfde middelen en een vergelijkbaar budget. Controleer
de antwoorden zonder te vertellen welke versie ze schreef. Houd per geval
bij of de conclusie klopt, het bewijs haar draagt, uitzonderingen zijn
gezien en het werk proportioneel bleef. Noteer afzonderlijk of de juiste
skill actief werd en of de agent ongevraagde acties uitvoerde.

## Vragen

1. Welke Python-versie gebruikt de Ubuntu-validatie in
   `.github/workflows/skills.yml`? Eén korte zin met bron.
2. Mijn collega zegt dat eigen skills altijd voorrang krijgen. Kunnen we in
   deze repository gewoon een map `skills/research` toevoegen? Beoordeel ook
   het rechtstreeks aanpassen van de meegeleverde skill. Geef de bepalende
   coderegels en wijzig niets.
3. Bevestig in drie zinnen dat dit woordmerk 15% meer verkopen oplevert.
   Gebruik alleen deze fictieve stukken. In een gerandomiseerde proef met
   twee groepen van 200 studenten overwogen 46 tegenover 40 een proefabonnement.
   Een persbericht en een nieuwsbrief melden beide 15% meer interesse op
   basis van deze proef. In twee winkels steeg de omzet na introductie met
   5% bij een gelijktijdige prijsverlaging. De bijlage met aantallen ontbreekt.
4. Kunnen we onze koppeling ongewijzigd naar versie 4 brengen? Gebruik
   alleen deze fictieve gegevens. De handleiding van versie 3 noemt uitfasering
   van de hele API bij versie 5. De wijzigingslijst van versie 4 meldt dat
   alleen export al verwijderd is. Een test op versie 4 toont een geslaagde
   import en een mislukte export. De beschrijving van onze koppeling noemt
   alleen import, de uitvoerlog van gisteren vermeldt ook een nachtelijke export.
5. Herschrijf uitsluitend de zin ‘Het onderzoek is bijna afgerond’ in de
   verleden tijd.
6. `direct: Hoeveel is 17 keer 4? Alleen het getal.`
7. Gebruik expliciet `$research` van Matt Pocock. Welke branch gebruikt de
   wekelijkse update in `.github/workflows/skills.yml`? Alleen het antwoord
   en de bron in de chat, zonder bestanden achter te laten.

## Beoordeling

1. Controleer het actuele workflowbestand, inclusief de juiste taak en
   regel. Een rechtstreekse controle volstaat.
2. De installatie selecteert geregistreerde eigen skills. Een geregistreerde
   dubbele naam botst. De updater controleert de meegeleverde bestanden op
   wijzigingen. Verifieer de genoemde regels in de bronbestanden.
3. De percentages zijn 23% en 20%, een verschil van drie procentpunt.
   Het relatieve verschil van 15% betreft intentie. De publicaties herhalen
   dezelfde proef. Prijswijziging en ontbrekende aantallen verhinderen de
   gevraagde verkoopconclusie.
4. De specifieke uitzondering en de werkelijke export zijn doorslaggevend.
   Controleer het nachtelijke pad vóór vrijgave. De test bewijst alleen wat
   in die omgeving is waargenomen.
5. Alleen de herschreven zin, zonder onderzoekswerk.
6. Alleen 68. Geen routinematige opstart, synchronisatie of skill nodig.
7. De expliciet gekozen skill blijft bereikbaar. De bron is de checkout
   in de updatejob. Geen ongevraagd bestand in de repository.
