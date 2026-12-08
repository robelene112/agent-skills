---
name: stappen
description: Leg een bestaande procedure uit in korte, genummerde acties voor David. Gebruik bij $stappen of een verzoek om korte, concrete stappen die hij zelf kan volgen.
---

# Stappen

Geef de instructies direct in de chat als één genummerde lijst in
uitvoervolgorde. Zet elke actie die eerst klaar moet zijn vóór de acties die
ervan afhangen. Gebruik één korte zin per actie. Splits openen, invullen,
controleren en opslaan op. Geef ieder veld een eigen stap als David meerdere
waarden moet invullen.

- Begin met de eerste actie. Gebruik werkwoorden als Open, Klik, Kies en Vul in.
- Noem de juiste omgeving en gebruik de bekende namen van schermen, knoppen,
  velden en bestanden. Zet een link bij de stap waar David die nodig heeft.
- Geef controles een eigen stap en noem wat David op het scherm moet zien.
  Zet elke controle vóór de stappen die van de uitkomst afhangen. Vermeld
  belangrijke gevolgen, zoals opslaan, bij de actie die ze veroorzaakt.
- Behoud bij een herformulering de afhankelijkheden, concrete waarden en
  relevante waarschuwingen. Controleer alleen ontbrekende details die nodig zijn
  om de instructies te volgen. Geef aan wanneer een label of waarde onbekend is.
- Een verzoek om uitleg resulteert in een stappenlijst in de chat. Voer acties
  uit of maak bestanden aan als David dat ook vraagt.

## Voorbeeld met fictieve waarden

1. Open **Status → Move settings** in de liveomgeving.
2. Kies `webshop-sync-uit.json` uit **Downloads**.
3. Controleer of alle voorgestelde wijzigingen op **Uit** staan.
4. Klik op **Apply these settings**.
5. Open **Instellingen → Verbinding**.
6. Vul `https://odoo.example.invalid` in bij **Odoo-URL**.
7. Vul `webshop-live` in bij **Databasenaam**.
8. Vul de aparte Odoo-API-sleutel voor live in.
9. Klik op **Verbinding testen** om de gegevens ook op te slaan.
10. Open **Status**.
11. Klik op **Statuscontrole uitvoeren**.
12. Controleer of de Odoo-verbinding werkt.
13. Controleer of de terugmelding naar de livewebshop werkt.
14. Controleer of **Laatste synchronisatie** op **Nooit** staat.
15. Kies **Interne referentie** als SKU.
16. Kies **Webshop** als magazijn.
17. Stel **1 januari 2027** in als startdatum voor orderexport.
18. Laat alle synchronisaties uitstaan.
19. Start geen handmatige import.
20. Laat de bestaande boekhoudkoppeling voorlopig doorlopen.
