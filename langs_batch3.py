# -*- coding: utf-8 -*-
"""دفعة الترجمة الثالثة: السويدية والأوكرانية."""

DATA = {}

DATA["sv"] = {
    "ui": {
        "skip": "Hoppa till huvudinnehållet",
        "nav": "Huvudmeny",
        "lang_nav": "Välj språk",
        "lang_current": "Aktuellt språk",
        "footer_note": "En introduktion till teknik för blinda i Egypten. Inga formulär och ingen spårning av besökare.",
        "footer_contact": "Kontakta oss via e-post",
        "brand_tagline": "Teknik för blinda i Egypten",
        "nav_home": "Start",
        "nav_about": "Om webbplatsen",
        "nav_chat": "Assistent",
        "nav_tools": "AI-verktyg",
        "nav_contact": "Kontakt",
        "nav_learn": "Lär dig programmera",
        "nav_source": "Projektets kod",
        "chat_label": "Din fråga",
        "chat_send": "Skicka frågan",
        "chat_answer_heading": "Svar",
        "chat_empty": "Skriv en fråga först.",
        "chat_quota": "Assistenten har nått sin kostnadsfria gräns för tillfället. Försök igen om en stund eller använd AI-verktygen direkt från verktygssidan.",
        "chat_error": "Inget svar just nu. Försök igen om en stund.",
        "chat_limit_note": "Högst 20 meddelanden i timmen. Samtalen sparas inte.",
        "chat_tools_link": "AI-verktyg",
        "contact_name": "Ditt namn (valfritt)",
        "contact_message": "Ditt meddelande",
        "contact_send_mail": "Skicka med e-post",
        "contact_send_wa": "Skicka på WhatsApp",
        "contact_form_note": "Ditt meddelande sparas inte på webbplatsens server: formuläret förbereder ett färdigt meddelande i din e-post eller WhatsApp och du skickar det själv.",
        "contact_empty": "Skriv meddelandet först.",
        "contact_ready": "Ditt meddelande är klart",
        "logo_alt": "Logotyp:",
        "tools_open": "Öppna",
        "task_heading": "Be om en uppgift",
    },
    "pages": {
        "home": {
            "title": "Teknik för blinda i Egypten",
            "desc": "En introduktion till teknik för blinda i Egypten: skärmläsare, punktskrift, tillgängligt digitalt innehåll och vardagliga verktyg för studier och arbete.",
            "body": """
<h1>Teknik för blinda i Egypten</h1>
<p class="lead">Den här webbplatsen presenterar teknik för blinda i Egypten: de verktyg och program som blinda använder för att läsa, skriva, studera och arbeta, och hur digitalt innehåll kan göras användbart för dem.</p>
<h2>Vad webbplatsen tar upp</h2>
<ul>
  <li>Skärmläsare på dator och telefon, som NVDA, och hur de används för att läsa, skriva och surfa.</li>
  <li>Punktskrift: att läsa med fingrarna, elektroniska punktskriftsdisplayer och punktskriftsutskrift.</li>
  <li>Tillgängligt digitalt innehåll: webbplatser, dokument, böcker och prov.</li>
  <li>Vardagliga verktyg för studier och arbete som blinda i Egypten använder.</li>
</ul>
<h2>För vem</h2>
<p>För blinda och personer med nedsatt syn, och för dem som undervisar dem eller arbetar med dem: lärare, föräldrar och utvecklare som vill att deras webbplatser och program ska fungera med en skärmläsare.</p>
<h2>Innehåll</h2>
<p>Webbplatsen är i början och innehållet läggs till efter hand. Sidor som finns nu: <a href="{about}">Om webbplatsen</a> och <a href="{contact}">Kontakt</a>.</p>
""",
        },
        "about": {
            "title": "Om webbplatsen — Teknik för blinda i Egypten",
            "desc": "Vad webbplatsen vill göra, för vem den är gjord och hur den byggdes för att fungera med skärmläsare enligt WCAG 2.2 nivå AA.",
            "body": """
<h1>Om webbplatsen</h1>
<p class="lead">Webbplatsen vill vara en enkel källa om teknik för blinda i Egypten: vilka verktyg som finns, hur blinda använder dem i studier, arbete och vardag, och hur digitalt innehåll kan byggas så att en skärmläsare kan läsa det.</p>
<h2>För vem den är gjord</h2>
<ul>
  <li>Blinda och personer med nedsatt syn som vill veta vilka verktyg som finns och hur de används.</li>
  <li>Lärare och föräldrar som följer en blind elev.</li>
  <li>Utvecklare och innehållsskapare som vill ha webbplatser och dokument som fungerar med en skärmläsare.</li>
</ul>
<h2>Hur webbplatsen byggdes</h2>
<p>Webbplatsen är skriven i HTML och formgiven med CSS. Innehållet finns på trettio språk och varje sida anger sitt eget språk och sin riktning, även höger till vänster för arabiska, hebreiska, persiska och urdu. Följande har beaktats:</p>
<ul>
  <li>Rubriker i rätt ordning och textalternativ till varje bild.</li>
  <li>Inga tabeller på någon sida; informationen ges som rubriker och listor.</li>
  <li>Stark kontrast mellan text och bakgrund och text som växer med webbläsarens inställningar.</li>
  <li>Full användning med tangentbord, en länk som hoppar till innehållet och en tydlig fokusmarkering.</li>
  <li>Hänsyn till systemets inställning för minskad rörelse och till mörkt läge.</li>
  <li>Tydliga namn på länkar och knappar, och varje språkversion länkad till de andra.</li>
</ul>
<p>Detta följer riktlinjerna för tillgängligt webbinnehåll, WCAG 2.2, nivå AA.</p>
<h2>Principer för innehållet</h2>
<ul>
  <li>Inga formulär som samlar in uppgifter på webbplatsen, och inga verktyg som spårar besökare.</li>
  <li>Ingen reklam visas.</li>
  <li>Innehållet skrivs på enkelt språk och uppdateras efter hand.</li>
</ul>
<p>För synpunkter på webbplatsen eller på dess tillgänglighet är sidan <a href="{contact}">Kontakt</a> den snabbaste vägen.</p>
""",
        },
        "chat": {
            "title": "Assistent — Teknik för blinda i Egypten",
            "desc": "En assistent som svarar på arabiska och engelska om teknik för blinda i Egypten och dess verktyg.",
            "body": """
<h1>Assistent</h1>
<p class="lead">Fråga om teknik för blinda i Egypten: skärmläsare, punktskrift, tillgängligt innehåll och verktyg för studier och arbete. Assistenten svarar på arabiska och engelska.</p>
{chat_form}
<p class="note">Varken frågan eller svaret sparas på webbplatsens server; frågan skickas till modellens leverantör för att svaret ska visas. Gränsen är <strong>{limit}</strong> meddelanden i timmen, och när den kostnadsfria kvoten tar slut visas ett tydligt besked med alternativa länkar.</p>
""",
        },
        "tools": {
            "title": "AI-verktyg — Teknik för blinda i Egypten",
            "desc": "Officiella länkar till AI-modeller och agenter som kan användas direkt i webbläsaren.",
            "body": """
<h1>AI-verktyg</h1>
<p class="lead">AI-modeller och agenter som du kan använda direkt i webbläsaren, med deras officiella länkar, för den som vill gå längre än webbplatsens assistent.</p>
<h2>Modeller och agenter</h2>
{tools_list}
<p>Det här är officiella länkar till modellernas egna webbplatser. Varje webbplats har sitt eget konto och sina egna villkor, och några kräver registrering eller betalning för de starkaste modellerna.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Kontakt — Teknik för blinda i Egypten",
            "desc": "Sätt att kontakta webbplatsen: WhatsApp, Telegram, e-post och ett meddelandeformulär.",
            "body": """
<h1>Kontakt</h1>
<p class="lead">För varje fråga eller synpunkt om webbplatsen eller dess innehåll, välj det som passar dig.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Skicka meddelande på WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Skicka meddelande på Telegram</a></p>
<h2>E-post</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Meddelandeformulär</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Sidan hittades inte — Teknik för blinda i Egypten",
            "desc": "Sidan du bad om finns inte på den här webbplatsen.",
            "body": """
<h1>Sidan hittades inte</h1>
<p class="lead">Länken du öppnade leder inte till någon sida på den här webbplatsen.</p>
<p>Du kan gå tillbaka till <a href="{home}">startsidan</a>, läsa <a href="{about}">Om webbplatsen</a> eller använda sidan <a href="{contact}">Kontakt</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Lär dig programmera",
        "title": "Lär dig programmera — Teknik för blinda i Egypten",
        "desc": "Korta exempel i olika programspråk med en kort förklaring, som textblock som fungerar med skärmläsare.",
        "intro": "Korta exempel i olika språk, alla gör samma sak: skriver ut en hälsning. Läs exemplet och prova det sedan i en editor eller terminal.",
        "note": "Det enklaste fullständiga programmet i det här språket.",
        "compare": "Alla exempel gör samma sak; skillnaden är formen. Python och JavaScript behöver inga typdeklarationer, HTML och CSS bygger och formger en sida i stället för att räkna, och C++, Rust och Go kompileras till en körbar fil innan de körs.",
    },
    "source": {
        "nav": "Projektets kod",
        "title": "Projektets kod — Teknik för blinda i Egypten",
        "desc": "Webbplatsens kod är öppen: GitHub-förråd och projektets uppbyggnad: en Flask-app, översättningar i SQLite och ett byggskript.",
        "intro": "Koden till den här webbplatsen är öppen och går att läsa och återanvända. Projektet är skrivet i Python och körs i två versioner från samma källa: en Flask-app på PythonAnywhere och statiska sidor på GitHub Pages.",
        "repo_line": "Förråd på GitHub:",
        "structure_title": "Projektets uppbyggnad",
        "items": [
            ("Flask-appen", "flask_app.py innehåller vägarna: sidor, assistenten, kontaktformuläret, sitemap och robots."),
            ("Innehåll och översättningar", "All text ligger i en SQLite-databas (site.db) som byggs från translations.py och läses via db.py."),
            ("Sidgeneratorn", "renderer.py bygger HTML för varje sida och språk: titel, beskrivning, hreflang, navigering och strukturerad data."),
            ("Byggskriptet", "build.py bygger den statiska versionen för GitHub Pages från samma databas, utan externa verktyg."),
        ],
        "f_wp": "WordPress-webbplats",
        "f_repo": "GitHub-förråd",
        "f_app": "PythonAnywhere-version",
    },
}
