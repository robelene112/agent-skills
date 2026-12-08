---
name: urenstaat
description: Reconstrueer Davids consultancywerk op één specifieke werkdag en schrijf een beknopte omschrijving voor zijn urenstaat. Gebruik bij $urenstaat of een verzoek om een dagboeking of uitsplitsing per taak.
---

# Urenstaat

## Bepaal de werkdag en indeling

- Gebruik de gevraagde datum. Zonder datum geldt vandaag in Davids lokale
  werktijdzone. Zet de kalenderdatum boven het resultaat.
- Gebruik het genoemde project of leid het af uit de opdracht en de werkruimte.
  Houd werk voor verschillende klantprojecten op aparte boekingsregels.
- Geef standaard één omschrijving per project (`regels=1`). Met bijvoorbeeld
  `regels=3` geef je maximaal drie boekingsregels per project en groepeer je
  samenhangend werk. Met `per taak` geef je één regel per Odoo-taak of herkenbaar
  werkonderdeel. Splits ook als de projectafspraken om aparte boekingen vragen.

## Stel vast wat er die dag is gedaan

Begin met het huidige gesprek en de bekende projectcontext. Raadpleeg waar
nodig beschikbare gesprekken over dat project, gedateerde projectnotities,
taakupdates, Git-wijzigingen of relevante correspondentie. Lees gericht rond
de gekozen dag. Oudere informatie mag context geven voor een activiteit die
op de gevraagde dag aantoonbaar is uitgevoerd.

Neem alleen werk van of namens David op dat tot die dag en dat project te
herleiden is. Beschrijf ook uitgevoerd onderzoek, overleg of voorbereiding.
Behandel plannen en werk van andere dagen als context. Voeg verschillende
sporen van hetzelfde werk samen. Een commit- of mailtijdstip helpt met de
datering, maar zegt op zichzelf niets over de bestede tijd.

## Schrijf de boekingsregel

Geef de omschrijving direct in de chat, als één korte zin per regel. Noem de
concrete activiteit en het resultaat of de stand die die dag is bereikt.
Gebruik een taaknaam als die bekend en nodig is voor de indeling. Vermeld uren
alleen als David ze opgeeft of ze uit een betrouwbare registratie blijken.
Zet een wezenlijk ontbrekend feit kort onder de omschrijvingen. Lever een
concept om te kopiëren en laat de registratie aan David.

## Voorbeelden

- `$urenstaat` geeft één omschrijving voor de huidige werkdag, bijvoorbeeld
  “Leveranciersprijslijst opgeschoond en de import op staging gecontroleerd.”
- Bij `$urenstaat gisteren per taak` krijgt elk werkonderdeel een eigen regel.

  - **Prijslijstimport** · Ontbrekende artikelcodes in de leverancierslijst gecontroleerd.
  - **Voorraadkoppeling** · Voorraadinstellingen op staging getest.
