# MOVA Pet für Home Assistant

[English](README.en.md) · [MIT-Lizenz](LICENSE) · [Versionshinweise](CHANGELOG.md)

MOVA Pet ist eine inoffizielle Home-Assistant-Integration für MOVA-Katzentoiletten und Futterautomaten. Sie liest das MOVAhome-Konto und zeigt Tierprofile, Gerätewerte und den lokal gespeicherten Verlauf in einem eigenen Dashboard an.

![Echte Home-Assistant-Aufnahme von Sarabis Tierprofil und Statistik](docs/screenshots/tiere.png)

Live-Aufnahme vom 10. Dezember 2026 aus der Entwicklung. In 1.0.0 befindet sich die Gerätezuordnung im Einstellungen-Popup und der Verlauf im Reiter **Tiere**.

## Unterstützte Geräte

| Modell | Funktionen und Prüfstand |
| --- | --- |
| **LB10 Air** · `mova.litterbox.q2507` | Im Praxistest. Toilettenbesuche, Urin/Kot, Körpergewicht, Reinigung und verfügbare Wartungsdaten. |
| **LR10 Prime** · `mova.litterbox.q2504w` | Lesepfad aus Referenzdaten. Praxistest mit diesem Modell steht aus. |
| **NutriPal 10 Ultra** · `mova.feeder.q2503` | Im Praxistest. Napfgewicht, Futterausgaben, Mahlzeitenerkennung am Napf und optionale Live-Kamera. |
| **PF10 Pro und weitere Modelle** | Für PF10 Pro fehlen die bestätigte Cloud-Modellkennung und Sensorzuordnungen. Erkannte Modelle der MOVA-Cloud-Familien `mova.feeder.*` und `mova.litterbox.*` werden im Geräteinventar für Administratoren angezeigt. |

Die Zuordnung von Toilettenbesuchen erfolgt über die MOVA-Tier-ID. Der bisherige Praxistest fand mit **einer Katze** statt. Die aus dem Napfgewicht ermittelte Futteraufnahme wird am Futterautomaten ausgewiesen. Eine lokale Gerätezuordnung allein ordnet die gemessene Mahlzeit keiner einzelnen Katze zu.

## Installation

Voraussetzung ist Home Assistant **2026.12.1** oder neuer und ein MOVAhome-Konto, in dem deine Geräte bereits hinzugefügt sind. Europa wurde praktisch getestet. USA und China sind auswählbar und warten auf einen Praxistest.

### Marketplace

1. Öffne [MOVA Pet im Home Assistant Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Hallowed86&repository=ha-mova-pet&category=integration) oder füge unter **Einstellungen → Marketplace → Benutzerdefinierte Repositories** `Hallowed86/ha-mova-pet` als **Integration** hinzu.
2. Installiere MOVA Pet. Starte Home Assistant neu, falls er dazu auffordert.
3. Öffne **Einstellungen → Geräte & Dienste → Integration hinzufügen** und wähle **Mova Pet**.
4. Wähle den Server deines MOVAhome-Kontos und melde dich mit deiner MOVAhome-E-Mail-Adresse und deinem Passwort an.

### Manuell

Lade unter [GitHub Releases](https://github.com/Hallowed86/ha-mova-pet/releases) die Datei `mova-pet-1.0.0.zip` herunter. Entpacke sie, kopiere den Ordner `custom_components/mova_pet` nach `/config/custom_components/` und starte Home Assistant neu. Richte dann **Mova Pet** unter **Geräte & Dienste** ein.

### Bestehende Installation aktualisieren

Aktualisiere über den Marketplace oder ersetze bei manueller Installation den Ordner `/config/custom_components/mova_pet` und starte Home Assistant neu. Behalte den vorhandenen Integrationseintrag und das lokale Archiv, damit Profileinstellungen und Verlauf erhalten bleiben.

## Dashboard nutzen

- **Heute** zeigt die Tagesübersicht mit Tierprofil, Gewicht, Aktivitäten, Mahlzeiten und Gerätezuständen.
- **Tiere** enthält Profile, Gewichtsverlauf und Besuchsstatistik. Der Zeitraumfilter reicht von **Heute** bis **365 Tage**, abhängig davon, welche Daten lokal vorliegen.
- **Geräte** zeigt Modell und verfügbare Messwerte. Beim NutriPal kann hier die native Home-Assistant-Kameraansicht geöffnet werden.
- **Einstellungen** öffnet die Auswahl für Theme, Akzentfarbe, sichtbare Inhalte und Gerätezuordnungen. Browserbezogene Darstellungsoptionen werden pro Browser gespeichert. Der Seitenleisteneintrag ist standardmäßig aktiv und kann in den Integrationsoptionen ausgeblendet werden. Tierprofile und Archivansichten sind für Home-Assistant-Administratoren verfügbar.

Weitere Live-Aufnahmen zeigen den [Verlauf](docs/screenshots/verlauf.png), das [Einstellungen-Popup](docs/screenshots/einstellungen.png) und [Sarabis Gerätezuordnung](docs/screenshots/geraetezuordnung.png).

## Historie und Kamera

Das lokale Archiv wächst mit den erfassten Ereignissen. Der automatische Toilettenimport prüft zusätzlich die **letzten 30 Kalendertage** im Hintergrund, ergänzt fehlende Besuche anhand von Gerät und Zeitpunkt und speichert den Fortschritt. Der Zeitraum gibt an, wie weit die Integration zurückfragt. Wie viel MOVA zurückliefert, hängt von den dort verfügbaren Daten ab.

Die **experimentelle Live-Kamera** des NutriPal nutzt eine separat installierte und funktionsfähige XP2P-Laufzeit aus [homeassistant-dreamelawnmower](https://github.com/EvotecIT/homeassistant-dreamelawnmower). Getestet wurde Home Assistant OS auf ARM64. Das Release enthält keine nativen Kamerabibliotheken. Der Stream startet bei Bedarf über **Live-Kamera öffnen**. **Ereignisfotos sind in Arbeit.**

## Fehler melden

Nenne bei einem [GitHub-Issue](https://github.com/Hallowed86/ha-mova-pet/issues) das Gerätemodell, die Firmware, die Home-Assistant-Version und die Schritte zum Fehler. Ein freiwilliger Diagnoseexport aus **Geräte & Dienste → Mova Pet → Diagnosedaten herunterladen** enthält von MOVA Pet nur technische Statusinformationen. Home Assistant kann eigene Systeminformationen ergänzen. Prüfe den Export vor einem öffentlichen Upload auf persönliche Inhalte.

## Quellen und Lizenz

- [knowald/ha-mova-litterbox](https://github.com/knowald/ha-mova-litterbox) und [cookiebytespt/homeassistant-mova-litter-box](https://github.com/cookiebytespt/homeassistant-mova-litter-box) waren Referenzen für Gerätemodelle und Eigenschaften der Katzentoilette.
- [marcschwaiger/ha-mova-lr10](https://github.com/marcschwaiger/ha-mova-lr10) diente als Referenz für das LR10-Prime-Modell und die lesenden MOVAhome-Routen.
- [EvotecIT/homeassistant-dreamelawnmower](https://github.com/EvotecIT/homeassistant-dreamelawnmower) und [okolbu/ha-dreame-a2-mower](https://github.com/okolbu/ha-dreame-a2-mower) lieferten die Referenzen zur XP2P-Kamera.
- [HomePanel](https://github.com/timmo001/home-panel) und Home-Next dienten als Inspiration für Dashboard und Einstellungen.

Der Projektcode steht unter der [MIT-Lizenz](LICENSE). Die [Drittanbieterhinweise](THIRD_PARTY_NOTICES.md) führen die übernommenen Lizenz- und Urheberhinweise auf.
