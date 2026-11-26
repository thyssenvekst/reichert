#!/usr/bin/env python3
"""Erzeugt die statischen Seiten der Website Till Reichert aus gemeinsamen Bausteinen.
Aufruf im Projektordner: python3 -I _werkzeuge/build.py
Quellen aller Angaben: README.md (a-wie-anwalt.de, abgerufen 26.11.2026)."""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = "https://www.a-wie-anwalt.de/"

TEL, TEL_T = "+498970099803", "089 700 99-803"
FAX_T = "089 700 99-804"
MOB, MOB_T = "+491715222239", "0171 52 22 239"
MAIL = "reichert@a-wie-anwalt.de"
ADR = "Karlsplatz 4<br>80335 München"
OSM = "https://www.openstreetmap.org/search?query=Karlsplatz%204%2C%2080335%20M%C3%BCnchen"

GEBIETE = [  # Datei, Titel, Kurztext, Schwerpunkt
    ("mietrecht.html", "Mietrecht", "Betriebskosten, Schönheitsreparaturen, Mängel, Abmahnung und Räumung.", True),
    ("wohnungseigentumsrecht.html", "Wohnungseigentumsrecht", "Eigentümergemeinschaft, Verwaltung, Bau- und Handwerkermängel.", True),
    ("verwaltung.html", "Vermögens- und Hausverwaltung", "Vermögensverwaltung sowie Haus- und WEG-Verwaltung.", False),
    ("erbrecht.html", "Erbrecht und Testamente", "Erbberatung und Gestaltung von Testamenten.", False),
    ("arbeitsrecht.html", "Arbeitsrecht", "Für Arbeitnehmer, Arbeitgeber, Gründer, Familienbetriebe und Freiberufler.", False),
    ("familienrecht.html", "Familienrecht", "Persönliche Beratung in familienrechtlichen Fragen.", False),
    ("strafverteidigung.html", "Strafverteidigung und Ordnungswidrigkeiten", "Notruf Strafsachen, rund um die Uhr erreichbar.", False),
]


def pfeil():
    return '<span class="pfeil" aria-hidden="true"></span>'


def head(datei, titel, desc, extra=""):
    canon = DOMAIN + ("" if datei == "index.html" else datei)
    return f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{titel}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canon}">
  <meta name="theme-color" content="#17241f">
  <meta property="og:title" content="{titel}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:url" content="{canon}">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/fonts.css">
  <link rel="stylesheet" href="assets/css/site.css">
  <script>document.documentElement.classList.add("js")</script>{extra}
</head>
<body>
  <a class="skip" href="#inhalt">Zum Inhalt springen</a>
"""


def kopf(current):
    def a(h, t, cls=""):
        cur = ' aria-current="page"' if h == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{h}"{cur}{c}>{t}</a>'

    in_gebiet = any(current == g[0] for g in GEBIETE)
    haupt = "".join(a(g[0], g[1], "haupt") for g in GEBIETE if g[3])
    weitere = "".join(a(g[0], g[1]) for g in GEBIETE if not g[3])
    return f"""
  <div class="notruf">
    <div class="wrap">
      <p style="margin:0"><span class="notruf__label">Notruf Strafsachen</span>In dringenden Fällen jederzeit erreichbar: <a href="tel:{MOB}">{MOB_T}</a></p>
      <p class="notruf__zeiten" style="margin:0">Bürozeiten Mo, Mi, Fr 9:00–12:30 Uhr · Karlsplatz 4, München</p>
    </div>
  </div>
  <header class="kopf">
    <div class="wrap kopf__innen">
      <a class="marke" href="index.html" aria-label="Till Reichert, Rechtsanwalt – zur Startseite">
        <span class="marke__name">Till Reichert</span>
        <span class="marke__beruf">Rechtsanwalt · Fachanwalt für Miet- und Wohnungseigentumsrecht</span>
      </a>
      <button class="menue-knopf" type="button" aria-expanded="false" aria-controls="nav"><span class="menue-knopf__text">Menü</span><span aria-hidden="true"></span></button>
      <nav class="nav" id="nav" aria-label="Hauptnavigation">
        <ul>
          <li>{a("kanzlei.html", "Kanzlei")}</li>
          <li>{a("mietrecht.html", "Mietrecht")}</li>
          <li>{a("wohnungseigentumsrecht.html", "Wohnungseigentum")}</li>
          <li class="nav__gruppe{' ist-aktiv' if in_gebiet else ''}">
            <button class="nav__knopf" type="button" aria-expanded="false" aria-controls="rechtsgebiete-menue">Rechtsgebiete</button>
            <div class="nav__menue" id="rechtsgebiete-menue">
              <p class="haupt">Schwerpunkt</p>{haupt}
              <p class="weiter">Weitere Tätigkeitsschwerpunkte</p>{weitere}
            </div>
          </li>
          <li>{a("kontakt.html", "Kontakt")}</li>
        </ul>
        <a class="nav__tel" href="tel:{TEL}">{TEL_T}</a>
      </nav>
    </div>
  </header>
"""


def fuss():
    links = "".join(f'<li><a href="{g[0]}">{g[1]}</a></li>' for g in GEBIETE)
    return f"""
  <footer class="fuss">
    <div class="wrap">
      <div class="fuss__oben">
        <div>
          <p class="fuss__marke">Till Reichert</p>
          <p>Rechtsanwalt<br>Fachanwalt für Miet- und Wohnungseigentumsrecht</p>
        </div>
        <div>
          <h2>Kanzlei</h2>
          <address>{ADR}</address>
          <p style="margin-top:12px">Mo, Mi, Fr 9:00–12:30 Uhr<br>und nach Vereinbarung</p>
        </div>
        <div>
          <h2>Kontakt</h2>
          <ul>
            <li><a href="tel:{TEL}">Tel. {TEL_T}</a></li>
            <li>Fax {FAX_T}</li>
            <li><a href="tel:{MOB}">Mobil {MOB_T}</a></li>
            <li><a href="mailto:{MAIL}">{MAIL}</a></li>
          </ul>
        </div>
        <div>
          <h2>Rechtsgebiete</h2>
          <ul>{links}</ul>
        </div>
      </div>
      <div class="fuss__unten">
        <p style="margin:0">© Till Reichert, Rechtsanwalt · A-Wie-Anwalt</p>
        <ul>
          <li><a href="kanzlei.html">Kanzlei</a></li>
          <li><a href="kontakt.html">Kontakt &amp; Anfahrt</a></li>
          <li><a href="impressum.html">Impressum</a></li>
          <li><a href="datenschutz.html">Datenschutz</a></li>
        </ul>
      </div>
    </div>
  </footer>
  <nav class="schnell" aria-label="Schnellkontakt">
    <a href="tel:{TEL}">Anrufen</a>
    <a href="mailto:{MAIL}">E-Mail schreiben</a>
  </nav>
  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def seite(datei, titel, desc, inhalt, extra=""):
    html = head(datei, titel, desc, extra) + kopf(datei) + f'\n  <main id="inhalt">\n{inhalt}\n  </main>\n' + fuss()
    (ROOT / datei).write_text(html, encoding="utf-8")


def kontaktband(titel="Sprechen Sie mit uns.", text=None):
    text = text or "Am schnellsten erreichen Sie die Kanzlei telefonisch zu den Bürozeiten. Termine für ein persönliches Gespräch vereinbaren wir gern auch außerhalb dieser Zeiten."
    return f"""
    <section class="abschnitt dunkel kontaktband" aria-labelledby="kb-titel">
      <div class="wrap">
        <div class="kontaktband__intro zeigen">
          <p class="overline"><span class="marke-linie"></span>Kontakt</p>
          <h2 id="kb-titel">{titel}</h2>
          <p>{text}</p>
        </div>
        <dl class="wege zeigen">
          <div class="weg"><dt>Telefon</dt><dd><a href="tel:{TEL}">{TEL_T}</a><small>Mo, Mi, Fr 9:00–12:30 Uhr</small></dd></div>
          <div class="weg"><dt>E-Mail</dt><dd><a href="mailto:{MAIL}">{MAIL}</a><small>Schildern Sie kurz Ihr Anliegen</small></dd></div>
          <div class="weg"><dt>Kanzlei</dt><dd>{ADR}<small><a href="kontakt.html">Anfahrt und Sprechzeiten</a></small></dd></div>
          <div class="weg"><dt>Notruf Strafsachen</dt><dd><a href="tel:{MOB}">{MOB_T}</a><small>In dringenden Fällen jederzeit</small></dd></div>
        </dl>
      </div>
    </section>"""


PLAN = """<svg viewBox="0 0 400 330" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true" focusable="false">
  <g stroke-linecap="square">
    <path class="plan-linie" pathLength="1" d="M20 20H380V300H20Z"/>
    <path class="plan-linie" pathLength="1" d="M180 20V140M180 180V300M20 160H120M150 160H180M180 120H300M330 120H380M260 120V200M260 232V300"/>
    <path class="plan-linie" pathLength="1" d="M60 16H150M60 24H150M240 16H340M240 24H340M384 180V260M376 180V260M16 210V270M24 210V270"/>
  </g>
  <path class="plan-linie" pathLength="1" d="M150 160V190M120 160A30 30 0 0 0 150 190M180 180H210M180 140A40 40 0 0 1 210 180M330 120V150M300 120A30 30 0 0 0 330 150M260 232H290M260 200A32 32 0 0 1 290 232" opacity=".6"/>
  <path d="M20 318H380M20 312V324M180 312V324M380 312V324" opacity=".5"/>
</svg>"""


def unterseite(datei, overline, h1, lead, body, seitenleiste_extra=""):
    cur = ' aria-current="page"'
    pfad = f'<p class="pfad"><a href="index.html">Start</a><span>/</span>{overline}</p>'
    rand = "".join(
        f'<li><a href="{g[0]}"{cur if g[0] == datei else ""}>{g[1]}</a></li>' for g in GEBIETE
    )
    return f"""
    <header class="seitenkopf">
      <div class="wrap">
        <div>
          {pfad}
          <h1>{h1}</h1>
          <p class="seitenkopf__lead">{lead}</p>
        </div>
        <div class="seitenkopf__info">
          <strong>Direkter Kontakt</strong>
          <a href="tel:{TEL}">{TEL_T}</a><br>
          <a href="mailto:{MAIL}">{MAIL}</a>
        </div>
      </div>
    </header>
    <div class="wrap">
      <div class="inhalt">
        <aside class="inhalt__rand"><nav aria-label="Rechtsgebiete"><p>Rechtsgebiete</p><ul>{rand}</ul></nav></aside>
        <article class="text">
{body}
        </article>
        <aside class="seitenleiste">
          <div class="karte">
            <strong>Termin vereinbaren</strong>
            <a href="tel:{TEL}">{TEL_T}</a>
            <a href="mailto:{MAIL}">E-Mail schreiben</a>
            <p>Bürozeiten Mo, Mi, Fr 9:00–12:30 Uhr, Sprechzeiten nach Vereinbarung.</p>{seitenleiste_extra}
          </div>
        </aside>
      </div>
    </div>"""


def weiter(*dateien):
    m = {g[0]: g for g in GEBIETE}
    m["kanzlei.html"] = ("kanzlei.html", "Kanzlei und Person", "", False)
    m["kontakt.html"] = ("kontakt.html", "Kontakt und Anfahrt", "", False)
    items = "".join(
        f'<a href="{d}"><span>{"Schwerpunkt" if m[d][3] else "Weiterlesen"}</span><strong>{m[d][1]}</strong>{pfeil()}</a>'
        for d in dateien
    )
    return f"""
    <section class="abschnitt abschnitt--elfenbein" aria-label="Weiterführende Seiten">
      <div class="wrap"><div class="weiter-grid">{items}</div></div>
    </section>"""


KOOP = """<div class="hinweis"><strong>Fachübergreifend</strong>Berührt Ihr Anliegen weitere Rechtsgebiete, arbeitet die Kanzlei mit Rechtsanwälten anderer Fachgebiete zusammen. Sie behalten einen Ansprechpartner, der die Beratung abstimmt.</div>"""


# ---------------------------------------------------------------- Startseite
def startseite():
    register = "".join(
        f'<li><a href="{g[0]}"><span class="register__nr">{i:02d}</span><span class="register__titel">{g[1]}</span><span class="register__text">{g[2]}</span>{pfeil()}</a></li>'
        for i, g in enumerate(GEBIETE, 1) if not g[3]
    )
    ld = f"""
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"LegalService","name":"Rechtsanwalt Till Reichert – A-Wie-Anwalt","url":"{DOMAIN}","telephone":"+49 89 70099803","faxNumber":"+49 89 70099804","email":"{MAIL}","address":{{"@type":"PostalAddress","streetAddress":"Karlsplatz 4","postalCode":"80335","addressLocality":"München","addressCountry":"DE"}},"openingHoursSpecification":[{{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Wednesday","Friday"],"opens":"09:00","closes":"12:30"}}],"knowsAbout":["Mietrecht","Wohnungseigentumsrecht","Arbeitsrecht","Familienrecht","Erbrecht","Strafverteidigung"]}}</script>"""
    body = f"""
    <section class="hero dunkel">
      <div class="wrap">
        <div>
          <p class="overline"><span class="marke-linie"></span>Till Reichert · München</p>
          <h1>Fachanwalt für Miet- und <em>Wohnungs&shy;eigentums&shy;recht</em> am Karlsplatz.</h1>
          <p class="hero__lead">Persönliche und fachübergreifende Beratung in Miet- und Wohnungsfragen – mit besonderer Kompetenz für Wohnungsunternehmen und Hausverwaltungen. Daneben Arbeits-, Familien- und Erbrecht, Strafverteidigung sowie Vermögens- und Hausverwaltung.</p>
          <div class="hero__aktionen">
            <a class="knopf" href="tel:{TEL}">Anrufen: {TEL_T}</a>
            <a class="knopf knopf--linie" href="mailto:{MAIL}">E-Mail schreiben</a>
          </div>
        </div>
        <div class="hero__plan">
          {PLAN}
          <dl class="schild">
            <dt>Kanzlei</dt><dd>Karlsplatz 4, 80335 München</dd>
            <dt>Büro</dt><dd>Mo, Mi, Fr 9:00–12:30 Uhr und nach Vereinbarung</dd>
          </dl>
        </div>
      </div>
    </section>

    <section class="abschnitt" aria-labelledby="schwerpunkt">
      <div class="wrap">
        <div class="kopfzeile zeigen">
          <div>
            <p class="overline"><span class="marke-linie"></span>Schwerpunkt</p>
            <h2 id="schwerpunkt">Miete und Wohnungs&shy;eigentum</h2>
          </div>
          <p>Als Fachanwalt für Miet- und Wohnungseigentumsrecht kennt Till Reichert die rechtlichen und die praktischen Seiten: Er betreut ein kommunales Wohnungsunternehmen und berät für die Landeshauptstadt München in Miet- und Wohnungsfragen.</p>
        </div>
        <div class="fach">
          <div class="fach__teil zeigen">
            <p class="fach__nr">01</p>
            <h3>Mietrecht</h3>
            <p>Juristisch fundierte und praktische Lösungen für Vermieter, Wohnungsunternehmen und Hausverwaltungen.</p>
            <ul>
              <li>Betriebskostenabrechnung</li>
              <li>Schönheitsreparaturen</li>
              <li>Mängel in der Bauausführung und bei Handwerkerleistungen</li>
              <li>Abmahnung, Räumungsklage und Zwangsräumung</li>
            </ul>
            <a class="textlink" href="mietrecht.html">Zum Mietrecht {pfeil()}</a>
          </div>
          <div class="fach__teil zeigen">
            <p class="fach__nr">02</p>
            <h3>Wohnungs&shy;eigentums&shy;recht</h3>
            <p>Beratung rund um Eigentümergemeinschaft und Verwaltung – mit Blick auf die Anforderungen, die Hausverwalter im Alltag haben.</p>
            <ul>
              <li>Fragen der Eigentümergemeinschaft</li>
              <li>Haus- und WEG-Verwaltung</li>
              <li>Mängel am Gemeinschaftseigentum</li>
              <li>Vernetzung mit Architekten, Sachverständigen und Technikern</li>
            </ul>
            <a class="textlink" href="wohnungseigentumsrecht.html">Zum Wohnungseigentumsrecht {pfeil()}</a>
          </div>
        </div>
      </div>
    </section>

    <section class="abschnitt dunkel" aria-labelledby="weitere">
      <div class="wrap">
        <div class="kopfzeile zeigen">
          <div>
            <p class="overline"><span class="marke-linie"></span>Weitere Tätigkeitsschwerpunkte</p>
            <h2 id="weitere">Ein Ansprechpartner für mehr als ein Rechtsgebiet</h2>
          </div>
          <p>Rechtliche Fragen kommen selten einzeln. Neben dem Miet- und Wohnungseigentumsrecht betreut die Kanzlei diese Gebiete – und arbeitet, wo nötig, mit Rechtsanwälten anderer Fachgebiete zusammen.</p>
        </div>
        <ol class="register zeigen" start="3">{register}</ol>
      </div>
    </section>

    <section class="abschnitt abschnitt--elfenbein" aria-labelledby="person">
      <div class="wrap person">
        <div class="monogramm zeigen" aria-hidden="true">
          <span class="monogramm__buchst">T<span>R</span></span>
          <p class="monogramm__zeile"><strong>Till Reichert</strong>Rechtsanwalt · Fachanwalt für Miet- und Wohnungseigentumsrecht</p>
        </div>
        <div class="zeigen">
          <p class="overline"><span class="marke-linie"></span>Die Kanzlei</p>
          <h2 id="person">Persönlich beraten. Fachübergreifend gedacht.</h2>
          <div class="person__text">
            <p>Die Stärke der Kanzlei ist die persönliche und fachübergreifende Beratung. In Kooperation mit Rechtsanwälten aus anderen Fachgebieten bietet sie eine umfassende Beratung an, die auf die jeweilige Situation abgestellt ist.</p>
            <p>Mit der Kanzlei sind außerdem Architekten, Sachverständige und Techniker vernetzt. Gerade bei Mängeln an Gebäuden und bei Handwerkerleistungen fließt so fachübergreifendes Wissen in die Beratung ein.</p>
          </div>
          <p style="margin-top:32px"><a class="textlink" href="kanzlei.html">Kanzlei und Person {pfeil()}</a></p>
        </div>
      </div>
    </section>
{kontaktband()}"""
    seite("index.html", "Till Reichert – Rechtsanwalt, Fachanwalt für Miet- und WEG-Recht in München",
          "Rechtsanwalt Till Reichert, Fachanwalt für Miet- und Wohnungseigentumsrecht, Karlsplatz 4, München. Persönliche und fachübergreifende Beratung.",
          body, ld)


# ---------------------------------------------------------------- Kanzlei
def kanzlei():
    body = f"""
    <header class="seitenkopf">
      <div class="wrap">
        <div>
          <p class="pfad"><a href="index.html">Start</a><span>/</span>Kanzlei</p>
          <h1>Kanzlei und Person</h1>
          <p class="seitenkopf__lead">Rechtsanwalt Till Reichert, Fachanwalt für Miet- und Wohnungseigentumsrecht, berät am Karlsplatz in München – persönlich und fachübergreifend.</p>
        </div>
        <div class="seitenkopf__info"><strong>Direkter Kontakt</strong><a href="tel:{TEL}">{TEL_T}</a><br><a href="mailto:{MAIL}">{MAIL}</a></div>
      </div>
    </header>
    <section class="abschnitt">
      <div class="wrap person">
        <div class="monogramm" aria-hidden="true">
          <span class="monogramm__buchst">T<span>R</span></span>
          <p class="monogramm__zeile"><strong>Till Reichert</strong>Rechtsanwalt · Fachanwalt für Miet- und Wohnungseigentumsrecht</p>
        </div>
        <div class="text">
          <p class="overline"><span class="marke-linie"></span>Zur Person</p>
          <h2>Till Reichert</h2>
          <p class="einstieg">Rechtsanwalt und Fachanwalt für Miet- und Wohnungseigentumsrecht.</p>
          <ul class="liste">
            <li>Betreuung eines kommunalen Wohnungsunternehmens – daher vertraut mit den praktischen Anforderungen an Hausverwalter</li>
            <li>Anwaltliche Beratung in Miet- und Wohnungsfragen für die Landeshauptstadt München, Sozialreferat, Amt für Wohnung und Migration</li>
            <li>Mitglied im Verein Münchener Rechtsanwälte zur schnellen Hilfe in Strafsachen</li>
          </ul>
          <h2>Die Kanzlei</h2>
          <p>Die Stärke der Kanzlei ist die persönliche und fachübergreifende Beratung. Sie sprechen mit dem Anwalt, der Ihre Sache bearbeitet.</p>
          <p>In Kooperation mit Rechtsanwälten aus anderen Fachgebieten bietet die Kanzlei eine umfassende Beratung an. So ist eine fundierte und fachübergreifende Beratung gewährleistet, die auf die jeweilige Situation abgestellt ist. Mit der Kanzlei sind zudem Architekten, Sachverständige und Techniker vernetzt.</p>
          <h2>Für die Wohnungswirtschaft</h2>
          <p>Für die Immobilienwirtschaft bietet die Kanzlei besondere Vergütungsmodelle an – von Fallpauschalen für standardisierte Angelegenheiten bis zu Jahres- und Monatspauschalen. Die Einzelheiten finden Sie auf der Seite <a href="mietrecht.html#verguetung">Mietrecht</a>.</p>
          <h2>Bürozeiten</h2>
          <table class="zeiten">
            <tr><th scope="row">Montag, Mittwoch, Freitag</th><td>9:00–12:30 Uhr</td></tr>
            <tr><th scope="row">Sprechzeiten</th><td>nach Vereinbarung</td></tr>
          </table>
        </div>
      </div>
    </section>
{weiter("mietrecht.html", "wohnungseigentumsrecht.html", "kontakt.html")}
{kontaktband()}"""
    seite("kanzlei.html", "Kanzlei und Person – Rechtsanwalt Till Reichert, München",
          "Rechtsanwalt Till Reichert, Fachanwalt für Miet- und Wohnungseigentumsrecht: persönliche und fachübergreifende Beratung am Karlsplatz in München.", body)


# ---------------------------------------------------------------- Mietrecht
def mietrecht():
    body = f"""
          <p class="einstieg">Als Fachanwalt für Miet- und Wohnungseigentumsrecht ist Rechtsanwalt Reichert Experte für die spezifischen Probleme im Mietrecht.</p>
          <p>Er betreut ein kommunales Wohnungsunternehmen und kennt daher auch die praktischen Anforderungen an Hausverwalter. Von Mängeln in der Bauausführung und bei Handwerkerleistungen bis zu Fragen der Schönheitsreparaturen und der Betriebskostenabrechnung bietet er juristisch fundierte und praktische Lösungen.</p>
          <p>Rechtsanwalt Reichert gibt anwaltliche Beratung in Miet- und Wohnungsfragen für die Landeshauptstadt München, Sozialreferat, Amt für Wohnung und Migration.</p>
          <h2>Typische Themen</h2>
          <ul class="liste">
            <li>Betriebskostenabrechnung</li>
            <li>Schönheitsreparaturen</li>
            <li>Mängel in der Bauausführung und bei Handwerkerleistungen</li>
            <li>Abmahnung, Räumungsklage und Zwangsräumung</li>
            <li>Soziale Brennpunkte und liquiditätsschwache Mieter</li>
          </ul>
          <h2>Kompetenz für Wohnungsunternehmen</h2>
          <p>Die Kanzlei bietet Wohnungsunternehmen umfassende Kompetenz. Mit ihr sind Architekten, Sachverständige und Techniker vernetzt. Dieses fachübergreifende Wissen hilft gerade dort, wo es schwierig wird – bei sozialen Brennpunkten und liquiditätsschwachen Mietern.</p>
          <h2 id="verguetung">Vergütungsmodelle für die Immobilienwirtschaft</h2>
          <p>Für die Immobilienwirtschaft bietet die Kanzlei spezielle Vergütungsmodelle unter Berücksichtigung von § 5 RDG. Dem RVG und dem RDG (Mindestvergütungsgebot) wird dabei Rechnung getragen.</p>
          <div class="modelle">
            <div class="modell"><h3>Fallpauschalen</h3><p>Für standardisierte Angelegenheiten aus der Wohnungswirtschaft, meist Abmahnungen, Räumungsklage und Zwangsräumung. Wiederkehrende mietrechtliche Unstimmigkeiten können bei bestimmten Fallzahlen zu einem auszuhandelnden Preis vereinbart werden.</p></div>
            <div class="modell"><h3>Jahrespauschalen</h3><p>Für Rechtsdienstleistungen im operativen Bereich. Neben allen mietrechtlichen Angelegenheiten können auch die mit der Wohnungswirtschaft einhergehenden wettbewerbs-, handels-, versicherungs- und arbeitsrechtlichen Angelegenheiten umfasst sein. Der Preis richtet sich nach Qualität und Anzahl der Einheiten im Bestand. Durch kurze Kündigungsfristen bleiben Sie flexibel.</p></div>
            <div class="modell"><h3>Zeithonorare</h3><p>Mit degressivem Stundensatz: Mit steigender Zahl der abgerufenen Stunden sinkt der Stundenpreis.</p></div>
            <div class="modell"><h3>Monatspauschalen</h3><p>Für Rechtsdienste jeglicher Art, kalkuliert auf Basis der Anzahl der zu beratenden Mitarbeiter und der im Bestand erzielten Jahresnettomiete.</p></div>
            <div class="modell"><h3>Erfolgshonorare</h3><p>Möglich, soweit die gesetzlichen Voraussetzungen erfüllt sind.</p></div>
          </div>
          {KOOP}"""
    inhalt = unterseite("mietrecht.html", "Mietrecht", "Mietrecht",
                        "Juristisch fundierte und praktische Lösungen – von der Betriebskostenabrechnung bis zur Räumung. Mit besonderen Vergütungsmodellen für die Wohnungswirtschaft.", body)
    seite("mietrecht.html", "Mietrecht – Fachanwalt Till Reichert, München",
          "Fachanwalt für Mietrecht in München: Betriebskosten, Schönheitsreparaturen, Mängel, Abmahnung, Räumung. Vergütungsmodelle für die Wohnungswirtschaft.",
          inhalt + weiter("wohnungseigentumsrecht.html", "verwaltung.html", "kontakt.html") + kontaktband())


def weg():
    body = f"""
          <p class="einstieg">Wohnungseigentum verbindet Eigentum mit Gemeinschaft – und damit mit Abstimmungen, Verwaltung und gemeinsamer Verantwortung für das Gebäude.</p>
          <p>Till Reichert ist Fachanwalt für Miet- und Wohnungseigentumsrecht. Aus der Betreuung eines kommunalen Wohnungsunternehmens kennt er die praktischen Anforderungen an Hausverwalter. Haus- und WEG-Verwaltung gehören zu den Tätigkeitsschwerpunkten der Kanzlei.</p>
          <h2>Themen</h2>
          <ul class="liste">
            <li>Fragen der Wohnungseigentümergemeinschaft</li>
            <li>Haus- und WEG-Verwaltung und die praktischen Anforderungen an Hausverwalter</li>
            <li>Mängel in der Bauausführung und bei Handwerkerleistungen</li>
            <li>Vermietete Eigentumswohnungen – an der Schnittstelle zum <a href="mietrecht.html">Mietrecht</a></li>
          </ul>
          <h2>Technik und Recht zusammen</h2>
          <p>Mit der Kanzlei sind Architekten, Sachverständige und Techniker vernetzt. Wo es um den Zustand eines Gebäudes geht, fließt dieses fachübergreifende Wissen in die rechtliche Beratung ein.</p>
          <h2>Der Fachanwaltstitel</h2>
          <p>Die Bezeichnung „Fachanwalt für Miet- und Wohnungseigentumsrecht“ verleiht die Rechtsanwaltskammer. Sie setzt nach der Fachanwaltsordnung besondere theoretische Kenntnisse und praktische Erfahrungen in diesem Rechtsgebiet voraus und verpflichtet zu regelmäßiger Fortbildung.</p>
          {KOOP}"""
    inhalt = unterseite("wohnungseigentumsrecht.html", "Wohnungseigentumsrecht", "Wohnungs&shy;eigentums&shy;recht",
                        "Beratung für Eigentümer und Verwaltungen – mit Blick auf die Praxis der Haus- und WEG-Verwaltung.", body)
    seite("wohnungseigentumsrecht.html", "Wohnungseigentumsrecht (WEG) – Fachanwalt Till Reichert, München",
          "Fachanwalt für Wohnungseigentumsrecht in München: Eigentümergemeinschaft, Haus- und WEG-Verwaltung, Mängel am Gebäude.",
          inhalt + weiter("mietrecht.html", "verwaltung.html", "kanzlei.html") + kontaktband())


def verwaltung():
    body = f"""
          <p class="einstieg">Vermögensverwaltung sowie Haus- und WEG-Verwaltung gehören zu den Tätigkeitsschwerpunkten der Kanzlei.</p>
          <p>Aus der Betreuung eines kommunalen Wohnungsunternehmens kennt Rechtsanwalt Reichert die praktischen Anforderungen an Hausverwalter. Dieses Wissen verbindet er mit seiner Spezialisierung als Fachanwalt für Miet- und Wohnungseigentumsrecht.</p>
          <h2>Schwerpunkte</h2>
          <ul class="liste">
            <li>Vermögensverwaltung</li>
            <li>Hausverwaltung</li>
            <li>WEG-Verwaltung</li>
          </ul>
          <h2>Für Verwaltungen und Bestandshalter</h2>
          <p>Für die Wohnungswirtschaft bietet die Kanzlei Vergütungsmodelle wie Jahres- und Monatspauschalen an. Neben mietrechtlichen Angelegenheiten können dabei auch die mit der Wohnungswirtschaft einhergehenden wettbewerbs-, handels-, versicherungs- und arbeitsrechtlichen Angelegenheiten umfasst sein. <a href="mietrecht.html#verguetung">Zu den Vergütungsmodellen</a></p>
          {KOOP}"""
    inhalt = unterseite("verwaltung.html", "Vermögens- und Hausverwaltung", "Vermögens- und Haus&shy;verwaltung",
                        "Vermögensverwaltung sowie Haus- und WEG-Verwaltung – verbunden mit fachanwaltlicher Kompetenz im Miet- und Wohnungseigentumsrecht.", body)
    seite("verwaltung.html", "Vermögensverwaltung und Hausverwaltung – Till Reichert, München",
          "Vermögensverwaltung sowie Haus- und WEG-Verwaltung als Tätigkeitsschwerpunkte von Rechtsanwalt Till Reichert, München.",
          inhalt + weiter("wohnungseigentumsrecht.html", "mietrecht.html", "kontakt.html") + kontaktband())


def erbrecht():
    body = f"""
          <p class="einstieg">Erbberatung und Testamente gehören zu den Tätigkeitsschwerpunkten der Kanzlei.</p>
          <p>Ob Sie Ihren Nachlass regeln möchten oder selbst Erbe geworden sind: Am Anfang steht ein persönliches Gespräch, in dem Ihre Situation und Ihre Ziele im Mittelpunkt stehen.</p>
          <h2>Schwerpunkte</h2>
          <ul class="liste">
            <li>Erbberatung</li>
            <li>Testamente</li>
          </ul>
          <h2>Für das erste Gespräch</h2>
          <p>Hilfreich sind, soweit vorhanden:</p>
          <ul class="liste">
            <li>bestehende Testamente oder Erbverträge</li>
            <li>eine Übersicht über Vermögen und Immobilien</li>
            <li>Schreiben des Nachlassgerichts oder anderer Beteiligter</li>
          </ul>
          <p>Gehören Immobilien zum Nachlass, kommt die Erfahrung der Kanzlei im <a href="mietrecht.html">Mietrecht</a> und im <a href="wohnungseigentumsrecht.html">Wohnungseigentumsrecht</a> hinzu.</p>
          {KOOP}"""
    inhalt = unterseite("erbrecht.html", "Erbrecht und Testamente", "Erbrecht und Testamente",
                        "Persönliche Erbberatung und Beratung zu Testamenten – am Karlsplatz in München.", body)
    seite("erbrecht.html", "Erbrecht und Testamente – Rechtsanwalt Till Reichert, München",
          "Erbberatung und Testamente: persönliche und fachübergreifende Beratung bei Rechtsanwalt Till Reichert, Karlsplatz 4, München.",
          inhalt + weiter("familienrecht.html", "verwaltung.html", "kontakt.html") + kontaktband())


def arbeitsrecht():
    body = f"""
          <p class="einstieg">Arbeitsrecht ist mehr als der Streit um tarifliche Zulagen. Es geht um ein Grundrecht. Und das schützt alle, die erwerbstätig sind.</p>
          <p>Deswegen vertritt Till Reichert nicht nur Arbeitgeber oder Arbeitnehmer, sondern zum Beispiel auch:</p>
          <ul class="liste">
            <li>Existenzgründer, die Schwierigkeiten mit Banken und Kammern haben</li>
            <li>Ausländer, denen die Einreise zwecks Arbeitsaufnahme verwehrt wird</li>
            <li>Familienbetriebe, die von Berufsgenossenschaften drangsaliert werden</li>
            <li>Kleingewerbetreibende, die an der Restschuldbefreiung interessiert sind</li>
            <li>Freiberufler, die mit ihrem Standesrecht hadern</li>
          </ul>
          <h2>Für die Wohnungswirtschaft</h2>
          <p>Arbeitsrechtliche Angelegenheiten von Wohnungsunternehmen können in die Jahrespauschalen der Kanzlei einbezogen werden. <a href="mietrecht.html#verguetung">Zu den Vergütungsmodellen</a></p>
          {KOOP}"""
    inhalt = unterseite("arbeitsrecht.html", "Arbeitsrecht", "Arbeitsrecht",
                        "Für alle, die erwerbstätig sind – Arbeitnehmer und Arbeitgeber, Gründer, Familienbetriebe, Kleingewerbetreibende und Freiberufler.", body)
    seite("arbeitsrecht.html", "Arbeitsrecht – Rechtsanwalt Till Reichert, München",
          "Arbeitsrecht in München: Vertretung von Arbeitnehmern, Arbeitgebern, Existenzgründern, Familienbetrieben und Freiberuflern.",
          inhalt + weiter("familienrecht.html", "strafverteidigung.html", "kontakt.html") + kontaktband())


def familienrecht():
    body = f"""
          <p class="einstieg">Familienrecht gehört zu den Tätigkeitsschwerpunkten der Kanzlei.</p>
          <p>Familienrechtliche Fragen sind fast immer auch persönliche Fragen. Deshalb steht am Anfang ein vertrauliches Gespräch, in dem Sie Ihre Lage in Ruhe schildern können.</p>
          <p>Stellt sich nach einer Trennung zugleich die Frage nach der gemeinsamen Wohnung, verbindet die Beratung das Familienrecht mit der Erfahrung der Kanzlei im <a href="mietrecht.html">Mietrecht</a> und <a href="wohnungseigentumsrecht.html">Wohnungseigentumsrecht</a>.</p>
          <h2>Für das erste Gespräch</h2>
          <p>Hilfreich sind, soweit vorhanden:</p>
          <ul class="liste">
            <li>Schreiben der Gegenseite, des Gerichts oder von Behörden</li>
            <li>Eheverträge oder andere Vereinbarungen</li>
            <li>Unterlagen zu Einkommen, Wohnung und Vermögen</li>
          </ul>
          <p>Enthält ein Schreiben eine Frist, melden Sie sich bitte möglichst frühzeitig.</p>
          {KOOP}"""
    inhalt = unterseite("familienrecht.html", "Familienrecht", "Familienrecht",
                        "Persönliche und vertrauliche Beratung in familienrechtlichen Fragen.", body)
    seite("familienrecht.html", "Familienrecht – Rechtsanwalt Till Reichert, München",
          "Familienrecht in München: persönliche und fachübergreifende Beratung bei Rechtsanwalt Till Reichert, Karlsplatz 4.",
          inhalt + weiter("erbrecht.html", "arbeitsrecht.html", "kontakt.html") + kontaktband())


def straf():
    extra = f'\n            <p style="margin-top:20px"><strong>Notruf Strafsachen</strong><a href="tel:{MOB}">{MOB_T}</a>Rund um die Uhr</p>'
    body = f"""
          <div class="hinweis" style="margin-top:0"><strong>Notruf Strafsachen</strong>In dringenden Fällen rund um die Uhr erreichbar: <a href="tel:{MOB}">{MOB_T}</a></div>
          <p class="einstieg">Im Strafverfahren gilt als Faustformel: Je früher ein Verfahren beendet werden kann, desto besser für den Beschuldigten. Je früher Sie einen Strafverteidiger beauftragen, desto höher sind die Erfolgsaussichten.</p>
          <p>Als Mitglied im Verein Münchener Rechtsanwälte zur schnellen Hilfe in Strafsachen bietet die Kanzlei einen Notruf für Strafsachen und steht Ihnen in dringenden Fällen rund um die Uhr zur Verfügung.</p>
          <h2>Strafverteidiger mit Erfahrung</h2>
          <p>Eine erfolgreiche Strafverteidigung hängt von vielen Faktoren ab, am meisten aber von den Fähigkeiten des Strafverteidigers. Die Kanzlei vermittelt Strafverteidiger, die in den besonderen Erfordernissen und Taktiken der Strafverteidigung erfahren sind.</p>
          <p>Ein Strafverteidiger muss individuell entscheiden, welche Strategie für den Beschuldigten die beste ist. Dabei kommt es darauf an, dass er seinem Mandanten gegenüber loyal und vertrauenswürdig ist und ausschließlich dessen Interessen vertritt – gleich, welcher Straftat er beschuldigt wird.</p>
          <p>Gegenüber Polizei, Staatsanwaltschaft und Strafgericht ist ein starkes Auftreten gefragt. Die vermittelten Anwälte wissen, wann sie freundlich auftreten sollten und wann sie auf Konfrontation gehen müssen.</p>
          <h2>Was Sie erwarten können</h2>
          <ul class="liste">
            <li>Umfangreiche juristische und taktische Erfahrung</li>
            <li>Interesse an den Umständen und am Sachverhalt</li>
            <li>Menschenkenntnis und Einfühlungsvermögen</li>
          </ul>
          <h2>Ordnungswidrigkeiten</h2>
          <p>Auch bei Ordnungswidrigkeiten – etwa einem Bußgeldbescheid – berät die Kanzlei. Achten Sie auf die Einspruchsfrist im Bescheid und melden Sie sich frühzeitig.</p>"""
    inhalt = unterseite("strafverteidigung.html", "Strafverteidigung", "Strafverteidigung und Ordnungs&shy;widrigkeiten",
                        "Schnelle Hilfe in Strafsachen: Notruf rund um die Uhr und Vermittlung erfahrener Strafverteidiger.", body, extra)
    seite("strafverteidigung.html", "Strafverteidigung und Ordnungswidrigkeiten – Notruf Strafsachen München",
          "Notruf Strafsachen 0171 52 22 239, rund um die Uhr. Mitglied im Verein Münchener Rechtsanwälte zur schnellen Hilfe in Strafsachen.",
          inhalt + weiter("arbeitsrecht.html", "kanzlei.html", "kontakt.html") + kontaktband())


def kontakt():
    body = f"""
    <header class="seitenkopf">
      <div class="wrap">
        <div>
          <p class="pfad"><a href="index.html">Start</a><span>/</span>Kontakt</p>
          <h1>Kontakt und Anfahrt</h1>
          <p class="seitenkopf__lead">Rufen Sie an, schreiben Sie eine E-Mail oder vereinbaren Sie einen Termin in der Kanzlei am Karlsplatz.</p>
        </div>
        <div class="seitenkopf__info"><strong>Notruf Strafsachen</strong><a href="tel:{MOB}">{MOB_T}</a><br>In dringenden Fällen jederzeit</div>
      </div>
    </header>
    <div class="wrap">
      <div class="kontakt-raster">
        <div>
          <dl class="kontakt-liste">
            <div><dt>Telefon</dt><dd><a href="tel:{TEL}">{TEL_T}</a></dd></div>
            <div><dt>Mobil</dt><dd><a href="tel:{MOB}">{MOB_T}</a><small>auch Notruf Strafsachen</small></dd></div>
            <div><dt>Fax</dt><dd>{FAX_T}</dd></div>
            <div><dt>E-Mail</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
            <div><dt>Anschrift</dt><dd>Rechtsanwalt Till Reichert<br>{ADR}</dd></div>
          </dl>
          <h2 style="font-size:1.75rem;margin:56px 0 8px">Bürozeiten</h2>
          <table class="zeiten">
            <tr><th scope="row">Montag</th><td>9:00–12:30 Uhr</td></tr>
            <tr><th scope="row">Mittwoch</th><td>9:00–12:30 Uhr</td></tr>
            <tr><th scope="row">Freitag</th><td>9:00–12:30 Uhr</td></tr>
            <tr><th scope="row">Sprechzeiten</th><td>nach Vereinbarung</td></tr>
          </table>
        </div>
        <aside class="anfahrt">
          <p class="overline"><span class="marke-linie"></span>Anfahrt</p>
          <h2>Karlsplatz 4</h2>
          <p>Die Kanzlei liegt am Karlsplatz (Stachus) in der Münchner Innenstadt.</p>
          <p>Die Haltestelle Karlsplatz (Stachus) erreichen Sie mit allen S-Bahn-Linien der Stammstrecke, den U-Bahn-Linien U4 und U5 sowie mehreren Tramlinien.</p>
          <a class="knopf knopf--linie" href="{OSM}" rel="noopener" target="_blank">Karte bei OpenStreetMap öffnen {pfeil()}</a>
          <p style="margin-top:16px;font-size:.8125rem">Der Link öffnet eine externe Website.</p>
        </aside>
      </div>
    </div>"""
    seite("kontakt.html", "Kontakt und Anfahrt – Rechtsanwalt Till Reichert, Karlsplatz 4, München",
          "Kontakt: Tel. 089 700 99-803, reichert@a-wie-anwalt.de, Karlsplatz 4, 80335 München. Bürozeiten Mo, Mi, Fr 9:00–12:30 Uhr.", body)


def impressum():
    body = f"""
    <header class="seitenkopf"><div class="wrap"><div><p class="pfad"><a href="index.html">Start</a><span>/</span>Impressum</p><h1>Impressum</h1></div></div></header>
    <div class="wrap"><div class="rechtstext">
      <h2>Angaben gemäß § 5 DDG</h2>
      <address>Rechtsanwalt Till Reichert<br>{ADR}</address>
      <p>Telefon <a href="tel:{TEL}">{TEL_T}</a><br>Fax {FAX_T}<br>Mobil <a href="tel:{MOB}">{MOB_T}</a><br>E-Mail <a href="mailto:{MAIL}">{MAIL}</a></p>
      <h2>Berufsrechtliche Angaben</h2>
      <p>Gesetzliche Berufsbezeichnung: Rechtsanwalt (verliehen in der Bundesrepublik Deutschland). Fachanwalt für Miet- und Wohnungseigentumsrecht.</p>
      <p>Zuständige Kammer: Rechtsanwaltskammer München, Tal 33, 80331 München</p>
      <p>Es gelten insbesondere folgende berufsrechtliche Regelungen: Bundesrechtsanwaltsordnung (BRAO), Berufsordnung für Rechtsanwälte (BORA), Fachanwaltsordnung (FAO), Rechtsanwaltsvergütungsgesetz (RVG) sowie die Berufsregeln der Rechtsanwälte der Europäischen Union (CCBE). Die Regelungen sind auf der Website der Bundesrechtsanwaltskammer unter brak.de abrufbar.</p>
      <h2>Außergerichtliche Streitschlichtung</h2>
      <p>Bei Streitigkeiten zwischen Rechtsanwälten und ihren Auftraggebern besteht auf Antrag die Möglichkeit der außergerichtlichen Streitschlichtung bei der Schlichtungsstelle der Rechtsanwaltschaft bei der Bundesrechtsanwaltskammer (s-d-r.org). Zur Teilnahme an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle ist der Rechtsanwalt nicht verpflichtet.</p>
      <h2>Verantwortlich für den Inhalt</h2>
      <p>Till Reichert, Anschrift wie oben.</p>
      <h2>Haftung für Links</h2>
      <p>Diese Website enthält Links zu externen Websites Dritter, auf deren Inhalte kein Einfluss besteht. Für diese fremden Inhalte ist stets der jeweilige Anbieter verantwortlich.</p>
      <p><a href="datenschutz.html">Zur Datenschutzerklärung</a></p>
    </div></div>"""
    seite("impressum.html", "Impressum – Rechtsanwalt Till Reichert", "Impressum der Website von Rechtsanwalt Till Reichert, Karlsplatz 4, 80335 München.", body)


def datenschutz():
    body = f"""
    <header class="seitenkopf"><div class="wrap"><div><p class="pfad"><a href="index.html">Start</a><span>/</span>Datenschutz</p><h1>Datenschutz&shy;erklärung</h1></div></div></header>
    <div class="wrap"><div class="rechtstext">
      <h2>1. Verantwortlicher</h2>
      <address>Rechtsanwalt Till Reichert<br>{ADR}</address>
      <p>Telefon <a href="tel:{TEL}">{TEL_T}</a> · E-Mail <a href="mailto:{MAIL}">{MAIL}</a></p>
      <h2>2. Grundsatz</h2>
      <p>Diese Website verwendet keine Cookies, keine Analyse- oder Trackingdienste, keine Social-Media-Plugins und bindet keine Inhalte externer Anbieter ein. Schriften und alle übrigen Dateien werden vom eigenen Webserver ausgeliefert.</p>
      <h2>3. Bereitstellung der Website und Server-Logfiles</h2>
      <p>Beim Aufruf der Website übermittelt Ihr Browser technisch bedingt Daten an den Webserver: IP-Adresse, Datum und Uhrzeit des Zugriffs, aufgerufene Datei, übertragene Datenmenge, Referrer-URL sowie Browser und Betriebssystem. Diese Daten werden zur Gewährleistung eines reibungslosen Verbindungsaufbaus, zur Sicherheit und Stabilität des Systems sowie zu administrativen Zwecken verarbeitet und nicht mit anderen Daten zusammengeführt. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Die Logfiles werden nach Ablauf der vom Hosting-Dienstleister vorgesehenen Speicherfrist gelöscht.</p>
      <p>Die Website wird bei einem Hosting-Dienstleister betrieben, der die Daten in unserem Auftrag auf Grundlage eines Vertrags zur Auftragsverarbeitung (Art. 28 DSGVO) verarbeitet.</p>
      <h2>4. Kontaktaufnahme</h2>
      <p>Wenn Sie uns per E-Mail, Telefon oder Fax kontaktieren, verarbeiten wir Ihre Angaben zur Bearbeitung Ihres Anliegens und für mögliche Anschlussfragen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, soweit Ihre Anfrage auf ein Mandat gerichtet ist, im Übrigen Art. 6 Abs. 1 lit. f DSGVO. Die Daten werden gelöscht, sobald sie nicht mehr erforderlich sind und keine gesetzlichen, insbesondere berufsrechtlichen Aufbewahrungspflichten entgegenstehen. Bitte beachten Sie, dass unverschlüsselte E-Mails auf dem Übertragungsweg nicht vollständig geschützt sind.</p>
      <h2>5. Weitergabe von Daten</h2>
      <p>Eine Übermittlung Ihrer Daten an Dritte erfolgt nur, wenn Sie eingewilligt haben, sie zur Erfüllung eines Vertragsverhältnisses oder zur Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen erforderlich ist oder eine gesetzliche Verpflichtung besteht.</p>
      <h2>6. Externe Links</h2>
      <p>Die Kontaktseite enthält einen Link zu OpenStreetMap. Erst wenn Sie diesen anklicken, verlassen Sie diese Website; dann gelten die Datenschutzbestimmungen des jeweiligen Anbieters.</p>
      <h2>7. Ihre Rechte</h2>
      <p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen die Verarbeitung (Art. 21 DSGVO). Erteilte Einwilligungen können Sie jederzeit mit Wirkung für die Zukunft widerrufen.</p>
      <p>Sie haben außerdem das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. Zuständig für Rechtsanwälte in Bayern ist das Bayerische Landesamt für Datenschutzaufsicht, Promenade 18, 91522 Ansbach.</p>
    </div></div>"""
    seite("datenschutz.html", "Datenschutzerklärung – Rechtsanwalt Till Reichert", "Datenschutzerklärung der Website von Rechtsanwalt Till Reichert. Keine Cookies, kein Tracking.", body)


def fehler():
    body = f"""
    <header class="seitenkopf"><div class="wrap"><div><p class="pfad"><a href="index.html">Start</a><span>/</span>Seite nicht gefunden</p><h1>Diese Seite gibt es nicht.</h1><p class="seitenkopf__lead">Vielleicht hilft Ihnen einer dieser Wege weiter – oder Sie rufen direkt an: <a href="tel:{TEL}">{TEL_T}</a>.</p><p style="margin-top:32px"><a class="knopf" href="index.html">Zur Startseite</a></p></div></div></header>
{weiter("mietrecht.html", "wohnungseigentumsrecht.html", "kontakt.html")}"""
    seite("404.html", "Seite nicht gefunden – Rechtsanwalt Till Reichert", "Die angeforderte Seite wurde nicht gefunden.", body)


def nebendateien():
    css = ROOT / "assets/css/fonts.css"
    f = ROOT / "assets/fonts"
    b = lambda n: base64.b64encode((f / n).read_bytes()).decode()
    css.write_text(
        "/* Source Serif 4 (Adobe) und Hanken Grotesk (Alfredo Marco Pradil), SIL Open Font License 1.1 – siehe assets/fonts/LICENSE-*.txt.\n"
        "   Als Data-URI eingebettet, damit die Schriften auch beim direkten Öffnen der Dateien (file://) laden. */\n"
        f'@font-face{{font-family:"Source Serif 4";src:url(data:font/woff2;base64,{b("source-serif-4-latin-opsz-normal.woff2")}) format("woff2");font-weight:200 900;font-style:normal;font-display:swap}}\n'
        f'@font-face{{font-family:"Hanken Grotesk";src:url(data:font/woff2;base64,{b("hanken-grotesk-latin-wght-normal.woff2")}) format("woff2");font-weight:100 900;font-style:normal;font-display:swap}}\n',
        encoding="utf-8")
    (ROOT / "assets/img/favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#17241f"/>'
        '<text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#f5f0e6">T<tspan fill="#c99a6c">R</tspan></text></svg>',
        encoding="utf-8")
    seiten = ["", "kanzlei.html"] + [g[0] for g in GEBIETE] + ["kontakt.html", "impressum.html", "datenschutz.html"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{DOMAIN}{s}</loc></url>\n" for s in seiten) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    nebendateien()
    for fn in (startseite, kanzlei, mietrecht, weg, verwaltung, erbrecht, arbeitsrecht, familienrecht, straf, kontakt, impressum, datenschutz, fehler):
        fn()
    print("fertig")
