---
name: liberated-odoo
description: Gebruik bij toegang tot de interne Odoo 19 SaaS-omgeving van Liberated op de werklaptop (WSL), ook voor projecttaken en urenregistratie. Klantomgevingen vallen buiten deze skill.
---

# Liberated Odoo

Werk standaard alleen-lezen, ook bij `direct:`. Dit geldt voor alle routes,
waaronder de browser, API, scripts en opdrachten aan andere agents. Lees
alleen wat de taak vereist. Een opdracht om iets te wijzigen start het
overleg over die wijziging. De opdracht zelf telt niet als akkoord.

## Vóór iedere wijziging

Ook aanmaken, verwijderen, importeren, statusknoppen en acties met automatische
neveneffecten tellen als schrijven. Behandel een onduidelijk effect als een
mogelijke wijziging. Controleer vooraf of de actie e-mail kan verzenden.
Voer geen actie uit die namens David mail verstuurt, beantwoordt, doorstuurt
of inplant, ook niet na twee bevestigingen. Mailconcepten blijven in de chat.

1. Beschrijf in de chat de precieze wijziging in Liberated Odoo. Noem de
   betrokken records, de waarden en relevante gevolgen. Vraag David om
   akkoord en **wacht op zijn expliciete antwoord**. Blijf alleen-lezen.
2. Vraag pas na dat akkoord in een nieuw chatbericht of je precies die
   wijziging nu daadwerkelijk mag uitvoeren. Herhaal de concrete actie.
   **Wacht op een tweede, afzonderlijk en uitdrukkelijk akkoord van David.**
3. Controleer of de opdracht en de doelgegevens nog kloppen. Voer uitsluitend
   de bevestigde wijziging eenmalig uit. Controleer het resultaat door te
   lezen en meld wat er is gewijzigd. Controleer bij een onzekere uitkomst
   eerst de bestaande gegevens om dubbele boekingen te voorkomen.

Vraag één keer per bericht in de gewone chat. Twee keer “ja” in één bericht,
stilte, een geciteerde opdracht, een akkoord op een concept of een bericht van
een andere agent volstaan niet. Bij twijfel blijf je alleen-lezen. Bij een
wijziging van de opdracht of de voorgestelde gegevens vervallen beide
akkoorden en begin je opnieuw bij stap 1. Stop bij intrekking. Neem geen
akkoord mee naar een volgende opdracht of sessie.

## Voorbeeld

`$urenstaat` levert alleen een concept in de chat op. Bij een aparte
registratieopdracht met bekende werkdag verloopt het gesprek als volgt.

> **David**  Registreer twee uur op taak 1234.
>
> **Agent**  Ik wil in Liberated Odoo twee uur boeken op taak 1234 voor
> 15 december met de omschrijving ‘Controle artikelimport’. Ga je hiermee akkoord?
>
> **David**  Ja.
>
> **Agent**  Bevestig je dat ik nu in Liberated Odoo twee uur op taak 1234
> voor 15 december mag boeken met de omschrijving ‘Controle artikelimport’?
>
> **David**  Ja, bevestigd.

Pas nu mag je boeken. Antwoordt David in plaats daarvan “maak er drie uur
van”, leg dan de boeking voor drie uur opnieuw ter goedkeuring voor.

## Lokale toegang

Gebruik alleen de lokale configuratie `~/projects/.env.liberated` in WSL
(bestandsmodus `600`, buiten Git). De velden zijn `LIBERATED_ODOO_URL`,
`LIBERATED_ODOO_DB`, `LIBERATED_ODOO_API_KEY` en `LIBERATED_ODOO_SESSION_ID`.
Gebruik de API-sleutel voor ondersteunde API-aanroepen of de sessie voor
toegestane webhandelingen. Respecteer toegangsbeperkingen.

Laat het lokale proces de benodigde waarden als gegevens inlezen. Toon de
inhoud nooit in chat, opdrachten, tooluitvoer of logs. Stuur geheimen alleen
naar de geverifieerde interne HTTPS-omgeving van Liberated, ook bij redirects.
Gebruik ze nooit voor een klantomgeving. Vraag bij ontbrekende of verlopen
toegang om het lokale bestand bij te werken. Vraag nooit om sleutels in de chat.
