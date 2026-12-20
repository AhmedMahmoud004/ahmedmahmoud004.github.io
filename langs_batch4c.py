# -*- coding: utf-8 -*-
"""دفعة الترجمة الرابعة (تكملة): الرومانية."""

DATA = {}

DATA["ro"] = {
    "ui": {
        "skip": "Sari la conținutul principal",
        "nav": "Meniul principal",
        "lang_nav": "Alegeți limba",
        "lang_current": "Limba curentă",
        "footer_note": "O introducere în tehnologia pentru nevăzători din Egipt. Fără formulare și fără urmărirea vizitatorilor.",
        "footer_contact": "Scrieți-ne prin e-mail",
        "brand_tagline": "Tehnologie pentru nevăzătorii din Egipt",
        "nav_home": "Prima pagină",
        "nav_about": "Despre site",
        "nav_chat": "Asistent",
        "nav_tools": "Instrumente AI",
        "nav_contact": "Contact",
        "nav_learn": "Învață programare",
        "nav_source": "Codul proiectului",
        "chat_label": "Întrebarea dvs.",
        "chat_send": "Trimite întrebarea",
        "chat_answer_heading": "Răspuns",
        "chat_empty": "Scrieți mai întâi o întrebare.",
        "chat_quota": "Asistentul a atins limita de utilizare gratuită pentru moment. Încercați mai târziu sau folosiți instrumentele AI direct din pagina de instrumente.",
        "chat_error": "Momentan nu există răspuns. Încercați din nou în câteva clipe.",
        "chat_limit_note": "Până la 20 de mesaje pe oră. Conversațiile nu sunt stocate.",
        "chat_tools_link": "Instrumente AI",
        "contact_name": "Numele dvs. (opțional)",
        "contact_message": "Mesajul dvs.",
        "contact_send_mail": "Trimite prin e-mail",
        "contact_send_wa": "Trimite pe WhatsApp",
        "contact_form_note": "Mesajul dvs. nu este stocat pe serverul site-ului: formularul pregătește un mesaj în e-mailul sau în WhatsApp-ul dvs., iar dvs. îl trimiteți.",
        "contact_empty": "Scrieți mai întâi mesajul.",
        "contact_ready": "Mesajul dvs. este gata",
        "logo_alt": "Siglă:",
        "tools_open": "Deschide",
        "task_heading": "Cereți o sarcină",
    },
    "pages": {
        "home": {
            "title": "Tehnologie pentru nevăzătorii din Egipt",
            "desc": "O introducere în tehnologia pentru nevăzători din Egipt: cititoare de ecran, braille, conținut digital accesibil și instrumente zilnice pentru studiu și muncă.",
            "body": """
<h1>Tehnologie pentru nevăzătorii din Egipt</h1>
<p class="lead">Acest site prezintă tehnologia pentru nevăzători din Egipt: instrumentele și programele pe care se bazează nevăzătorii pentru a citi, a scrie, a învăța și a lucra, și felul în care conținutul digital poate fi făcut utilizabil pentru ei.</p>
<h2>Ce acoperă site-ul</h2>
<ul>
  <li>Cititoare de ecran pe calculator și telefon, precum NVDA, și modul în care sunt folosite pentru citit, scris și navigare.</li>
  <li>Braille: cititul prin atingere, afișaje braille electronice și tipărirea în braille.</li>
  <li>Conținut digital accesibil: site-uri, documente, cărți și examene.</li>
  <li>Instrumente zilnice pentru studiu și muncă folosite de nevăzătorii din Egipt.</li>
</ul>
<h2>Pentru cine</h2>
<p>Pentru nevăzători și persoane cu vedere redusă, și pentru cei care îi învață sau lucrează cu ei: profesori, părinți și dezvoltatori care vor ca site-urile și programele lor să funcționeze cu un cititor de ecran.</p>
<h2>Conținut</h2>
<p>Site-ul este la început, iar conținutul va fi adăugat treptat. Pagini disponibile acum: <a href="{about}">Despre site</a> și <a href="{contact}">Contact</a>.</p>
""",
        },
        "about": {
            "title": "Despre site — Tehnologie pentru nevăzătorii din Egipt",
            "desc": "Ce își propune site-ul, pentru cine este și cum a fost construit să funcționeze cu cititoare de ecran, conform WCAG 2.2 nivel AA.",
            "body": """
<h1>Despre site</h1>
<p class="lead">Scopul site-ului este să fie o sursă simplă de informații despre tehnologia pentru nevăzători din Egipt: ce instrumente există, cum le folosesc nevăzătorii în studiu, muncă și viața de zi cu zi, și cum se construiește conținut digital pe care un cititor de ecran îl poate citi.</p>
<h2>Pentru cine este</h2>
<ul>
  <li>Pentru nevăzători și persoane cu vedere redusă care vor să știe ce instrumente există și cum se folosesc.</li>
  <li>Pentru profesori și părinți care însoțesc un elev nevăzător.</li>
  <li>Pentru dezvoltatori și creatori de conținut care vor site-uri și documente care funcționează cu un cititor de ecran.</li>
</ul>
<h2>Cum a fost construit site-ul</h2>
<p>Site-ul este scris în HTML și stilizat cu CSS. Conținutul este disponibil în treizeci de limbi, iar fiecare pagină își declară limba și direcția de scriere, inclusiv de la dreapta la stânga pentru arabă, ebraică, persană și urdu. Au fost respectate următoarele:</p>
<ul>
  <li>Titluri în ordine și text alternativ pentru fiecare imagine.</li>
  <li>Nicio pagină nu conține tabele; informația este prezentată ca titluri și liste.</li>
  <li>Contrast puternic între text și fundal și text care crește odată cu setările browserului.</li>
  <li>Utilizare completă de la tastatură, un link care sare la conținut și un indicator de focalizare clar.</li>
  <li>Respectarea setării sistemului de reducere a mișcării și a modului întunecat.</li>
  <li>Nume clare pentru linkuri și butoane, iar fiecare versiune de limbă este legată de celelalte.</li>
</ul>
<p>Acestea urmează Ghidul pentru accesibilitatea conținutului web, WCAG 2.2, nivel AA.</p>
<h2>Principiile conținutului</h2>
<ul>
  <li>Nu există formulare care colectează date pe site și nici instrumente de urmărire a vizitatorilor.</li>
  <li>Nu este afișată publicitate.</li>
  <li>Conținutul este scris într-un limbaj simplu și actualizat treptat.</li>
</ul>
<p>Pentru orice observație despre site sau despre accesibilitatea lui, pagina <a href="{contact}">Contact</a> este calea cea mai rapidă.</p>
""",
        },
        "chat": {
            "title": "Asistent — Tehnologie pentru nevăzătorii din Egipt",
            "desc": "Un asistent care răspunde în arabă și engleză despre tehnologia pentru nevăzători din Egipt și instrumentele ei.",
            "body": """
<h1>Asistent</h1>
<p class="lead">Întrebați despre tehnologia pentru nevăzători din Egipt: cititoare de ecran, braille, conținut accesibil și instrumente pentru studiu și muncă. Asistentul răspunde în arabă și engleză.</p>
{chat_form}
<p class="note">Nici întrebarea, nici răspunsul nu sunt stocate pe serverul site-ului; întrebarea este trimisă furnizorului modelului pentru a afișa răspunsul. Limita este de <strong>{limit}</strong> mesaje pe oră, iar când cota gratuită se termină apare un mesaj clar cu linkuri alternative.</p>
""",
        },
        "tools": {
            "title": "Instrumente AI — Tehnologie pentru nevăzătorii din Egipt",
            "desc": "Linkuri oficiale către modele și agenți AI care pot fi folosiți direct în browser.",
            "body": """
<h1>Instrumente AI</h1>
<p class="lead">Modele și agenți AI care pot fi folosiți direct în browser, cu linkurile lor oficiale, pentru cine vrea să meargă dincolo de asistentul acestui site.</p>
<h2>Modele și agenți</h2>
{tools_list}
<p>Acestea sunt linkuri oficiale către site-urile modelelor înseși. Fiecare site are propriul cont și propriile condiții, iar unele cer înregistrare sau plată pentru cele mai puternice modele.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Contact — Tehnologie pentru nevăzătorii din Egipt",
            "desc": "Modalități de contact cu site-ul: WhatsApp, Telegram, e-mail și un formular de mesaj.",
            "body": """
<h1>Contact</h1>
<p class="lead">Pentru orice întrebare sau observație despre site sau despre conținutul lui, alegeți ce vă este mai comod.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Trimiteți mesaj pe WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Trimiteți mesaj pe Telegram</a></p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Formular de mesaj</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Pagina nu a fost găsită — Tehnologie pentru nevăzătorii din Egipt",
            "desc": "Pagina cerută nu există pe acest site.",
            "body": """
<h1>Pagina nu a fost găsită</h1>
<p class="lead">Linkul pe care l-ați deschis nu duce către nicio pagină a acestui site.</p>
<p>Puteți reveni la <a href="{home}">prima pagină</a>, puteți citi <a href="{about}">Despre site</a> sau puteți folosi pagina <a href="{contact}">Contact</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Învață programare",
        "title": "Învață programare — Tehnologie pentru nevăzătorii din Egipt",
        "desc": "Exemple scurte în diferite limbaje de programare, cu o explicație scurtă, în blocuri de text care funcționează cu un cititor de ecran.",
        "intro": "Exemple scurte în diferite limbaje, toate făcând același lucru: afișează un salut. Citiți exemplul, apoi încercați-l într-un editor sau într-un terminal.",
        "note": "Cel mai simplu program complet în acest limbaj.",
        "compare": "Toate exemplele fac aceeași treabă; diferă forma. Python și JavaScript nu cer declararea tipurilor, HTML și CSS construiesc și stilizează o pagină în loc să calculeze, iar C++, Rust și Go sunt compilate într-un fișier executabil înainte de rulare.",
    },
    "source": {
        "nav": "Codul proiectului",
        "title": "Codul proiectului — Tehnologie pentru nevăzătorii din Egipt",
        "desc": "Codul site-ului este deschis: depozitul GitHub și structura proiectului: o aplicație Flask, traduceri în SQLite și un script de build.",
        "intro": "Codul acestui site este deschis și poate fi citit și refolosit. Proiectul este scris în Python și rulează în două versiuni din aceeași sursă: o aplicație Flask pe PythonAnywhere și pagini statice pe GitHub Pages.",
        "repo_line": "Depozit pe GitHub:",
        "structure_title": "Structura proiectului",
        "items": [
            ("Aplicația Flask", "flask_app.py conține rutele: pagini, asistentul, formularul de contact, sitemap și robots."),
            ("Conținut și traduceri", "Tot textul stă într-o bază de date SQLite (site.db) construită din translations.py și citită prin db.py."),
            ("Generatorul de pagini", "renderer.py construiește HTML-ul pentru fiecare pagină și limbă: titlu, descriere, hreflang, navigare și date structurate."),
            ("Scriptul de build", "build.py construiește versiunea statică pentru GitHub Pages din aceeași bază de date, fără instrumente externe."),
        ],
        "f_wp": "Site WordPress",
        "f_repo": "Depozit GitHub",
        "f_app": "Versiunea PythonAnywhere",
    },
}
