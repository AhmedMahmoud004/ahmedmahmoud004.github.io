# -*- coding: utf-8 -*-
"""دفعة الترجمة الأولى: الألمانية والبرتغالية — نصوص كاملة لكل الصفحات."""

DATA = {}

DATA["de"] = {
    "ui": {
        "skip": "Zum Hauptinhalt springen",
        "nav": "Hauptmenü",
        "lang_nav": "Sprache wählen",
        "lang_current": "Aktuelle Sprache",
        "footer_note": "Eine Einführung in die Blindentechnologie in Ägypten. Keine Formulare, kein Besucher-Tracking.",
        "footer_contact": "Schreiben Sie uns per E-Mail",
        "brand_tagline": "Blindentechnologie in Ägypten",
        "nav_home": "Startseite",
        "nav_about": "Über die Website",
        "nav_chat": "Assistent",
        "nav_tools": "KI-Werkzeuge",
        "nav_contact": "Kontakt",
        "nav_learn": "Programmieren lernen",
        "nav_source": "Quellcode",
        "chat_label": "Ihre Frage",
        "chat_send": "Frage senden",
        "chat_answer_heading": "Antwort",
        "chat_empty": "Schreiben Sie zuerst eine Frage.",
        "chat_quota": "Der Assistent hat vorerst sein kostenloses Kontingent erreicht. Versuchen Sie es später erneut oder nutzen Sie die KI-Werkzeuge direkt auf der Werkzeugseite.",
        "chat_error": "Im Moment keine Antwort. Bitte versuchen Sie es gleich noch einmal.",
        "chat_limit_note": "Bis zu 20 Nachrichten pro Stunde. Gespräche werden nicht gespeichert.",
        "chat_tools_link": "KI-Werkzeuge",
        "contact_name": "Ihr Name (optional)",
        "contact_message": "Ihre Nachricht",
        "contact_send_mail": "Per E-Mail senden",
        "contact_send_wa": "Über WhatsApp senden",
        "contact_form_note": "Ihre Nachricht wird nicht auf dem Server gespeichert: Das Formular bereitet eine fertige Nachricht in Ihrer E-Mail oder in WhatsApp vor, und Sie senden sie selbst.",
        "contact_empty": "Schreiben Sie zuerst die Nachricht.",
        "contact_ready": "Ihre Nachricht ist fertig",
        "logo_alt": "Logo:",
        "tools_open": "Öffnen",
        "task_heading": "Eine Aufgabe stellen",
    },
    "pages": {
        "home": {
            "title": "Blindentechnologie in Ägypten — Technologie für blinde Ägypter",
            "desc": "Eine Einführung in die Blindentechnologie in Ägypten: Screenreader, Braille, barrierefreie digitale Inhalte und Alltagswerkzeuge für Studium und Beruf.",
            "body": """
<h1>Blindentechnologie in Ägypten</h1>
<p class="lead">Diese Website stellt Blindentechnologie in Ägypten vor: die Werkzeuge und Programme, auf die sich blinde Menschen beim Lesen, Schreiben, Studieren und Arbeiten stützen, und wie digitale Inhalte für sie nutzbar werden.</p>
<h2>Was die Website behandelt</h2>
<ul>
  <li>Screenreader am Computer und am Telefon, etwa NVDA, und ihr Einsatz beim Lesen, Schreiben und Surfen.</li>
  <li>Braille: Lesen mit den Fingern, elektronische Braillezeilen und Brailledruck.</li>
  <li>Barrierefreie digitale Inhalte: Websites, Dokumente, Bücher und Prüfungen.</li>
  <li>Alltagswerkzeuge für Studium und Beruf, die blinde Menschen in Ägypten nutzen.</li>
</ul>
<h2>Für wen</h2>
<p>Für blinde und sehbehinderte Menschen und für alle, die sie unterrichten oder mit ihnen arbeiten: Lehrkräfte, Eltern und Entwickler, deren Websites und Programme mit einem Screenreader funktionieren sollen.</p>
<h2>Inhalt</h2>
<p>Die Website steht am Anfang, Inhalte kommen nach und nach dazu. Verfügbar sind jetzt: <a href="{about}">Über die Website</a> und <a href="{contact}">Kontakt</a>.</p>
""",
        },
        "about": {
            "title": "Über die Website — Technologie für blinde Ägypter",
            "desc": "Was die Website will, für wen sie gedacht ist und wie sie für Screenreader nach WCAG 2.2 Stufe AA gebaut wurde.",
            "body": """
<h1>Über die Website</h1>
<p class="lead">Diese Website möchte eine einfache Quelle zur Blindentechnologie in Ägypten sein: welche Werkzeuge es gibt, wie blinde Menschen sie im Studium, im Beruf und im Alltag nutzen und wie digitale Inhalte gebaut werden, die ein Screenreader lesen kann.</p>
<h2>Für wen sie geschrieben ist</h2>
<ul>
  <li>Für blinde und sehbehinderte Menschen, die wissen wollen, welche Werkzeuge es gibt und wie man sie benutzt.</li>
  <li>Für Lehrkräfte und Eltern, die ein blindes Kind begleiten.</li>
  <li>Für Entwickler und Inhaltsersteller, deren Seiten und Dokumente mit einem Screenreader funktionieren sollen.</li>
</ul>
<h2>Wie die Website gebaut ist</h2>
<p>Die Website ist in HTML geschrieben und mit CSS gestaltet. Die Inhalte gibt es in dreißig Sprachen, jede Seite nennt ihre Sprache und Leserichtung, auch rechts nach links für Arabisch, Hebräisch, Persisch und Urdu. Beachtet wurden:</p>
<ul>
  <li>Geordnete Überschriften und eine Textalternative für jedes Bild.</li>
  <li>Keine Tabellen auf keiner Seite; Informationen stehen in Überschriften und Listen.</li>
  <li>Hoher Kontrast zwischen Text und Hintergrund, Schriftgrößen, die mit den Browsereinstellungen wachsen.</li>
  <li>Volle Bedienung per Tastatur, mit Sprunglink zum Inhalt und deutlich sichtbarem Fokus.</li>
  <li>Respekt für die Systemeinstellung „Bewegung reduzieren“ und für einen dunklen Modus.</li>
  <li>Klare Namen für Links und Schaltflächen, jede Sprachfassung mit den anderen verknüpft.</li>
</ul>
<p>Diese Punkte folgen den Web Content Accessibility Guidelines, WCAG 2.2, Stufe AA.</p>
<h2>Grundsätze</h2>
<ul>
  <li>Keine Formulare zur Datensammlung, keine Werkzeuge zum Verfolgen oder Auswerten von Besuchern.</li>
  <li>Keine Werbung.</li>
  <li>Inhalte in klarer Sprache, nach und nach ergänzt.</li>
</ul>
<p>Für Hinweise zur Website oder zur Barrierefreiheit ist die Seite <a href="{contact}">Kontakt</a> der schnellste Weg.</p>
""",
        },
        "chat": {
            "title": "Assistent — Technologie für blinde Ägypter",
            "desc": "Ein Assistent, der auf Arabisch und Englisch Fragen zur Blindentechnologie in Ägypten beantwortet.",
            "body": """
<h1>Assistent</h1>
<p class="lead">Fragen Sie zur Blindentechnologie in Ägypten: Screenreader, Braille, Barrierefreiheit von Inhalten, Werkzeuge für Studium und Beruf. Der Assistent antwortet auf Arabisch und Englisch.</p>
{chat_form}
<p class="note">Weder Ihre Frage noch die Antwort werden auf dem Server gespeichert; die Frage geht an den Anbieter des Modells, damit die Antwort erscheint. Erlaubt sind <strong>{limit}</strong> Nachrichten pro Stunde; ist das kostenlose Kontingent erschöpft, erscheint ein klarer Hinweis mit Alternativlinks.</p>
""",
        },
        "tools": {
            "title": "KI-Werkzeuge — Technologie für blinde Ägypter",
            "desc": "Offizielle Links zu KI-Modellen und Agenten, die sich direkt im Browser nutzen lassen.",
            "body": """
<h1>KI-Werkzeuge</h1>
<p class="lead">KI-Modelle und Agenten, die sich direkt im Browser nutzen lassen, mit ihren offiziellen Links, für alle, die über den Assistenten dieser Website hinausgehen wollen.</p>
<h2>Modelle und Agenten</h2>
{tools_list}
<p>Das sind offizielle Links zu den Websites der Modelle selbst. Jede Website hat ein eigenes Konto und eigene Bedingungen; manche verlangen für die stärksten Modelle eine Anmeldung oder Zahlung.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Kontakt — Technologie für blinde Ägypter",
            "desc": "Wege zum Kontakt mit der Website: WhatsApp, Telegram, E-Mail und ein Nachrichtenformular.",
            "body": """
<h1>Kontakt</h1>
<p class="lead">Für Fragen und Hinweise zur Website oder zu ihren Inhalten wählen Sie, was Ihnen am besten passt.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Nachricht über WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Nachricht über Telegram</a></p>
<h2>E-Mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Nachrichtenformular</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Seite nicht gefunden — Technologie für blinde Ägypter",
            "desc": "Die angeforderte Seite gibt es auf dieser Website nicht.",
            "body": """
<h1>Seite nicht gefunden</h1>
<p class="lead">Der geöffnete Link führt zu keiner Seite dieser Website.</p>
<p>Zurück zur <a href="{home}">Startseite</a>, zu <a href="{about}">Über die Website</a> oder zur Seite <a href="{contact}">Kontakt</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Programmieren lernen",
        "title": "Programmieren lernen — Technologie für blinde Ägypter",
        "desc": "Kurze Beispiele in verschiedenen Programmiersprachen mit knapper Erklärung, als Textblöcke, die ein Screenreader lesen kann.",
        "intro": "Kurze Beispiele in verschiedenen Programmiersprachen, alle tun dasselbe: Sie geben einen Gruß aus. Lesen Sie das Beispiel und probieren Sie es in einem Editor oder im Terminal.",
        "note": "Das einfachste vollständige Programm in dieser Sprache.",
        "compare": "Alle Beispiele erledigen dieselbe Aufgabe; anders ist die Form. Python und JavaScript brauchen keine Typangaben, HTML und CSS bauen und gestalten eine Seite statt zu rechnen, und C++, Rust und Go werden vor dem Start in eine ausführbare Datei übersetzt.",
    },
    "source": {
        "nav": "Quellcode",
        "title": "Quellcode — Technologie für blinde Ägypter",
        "desc": "Der Code der Website ist offen: GitHub-Repository und Aufbau des Projekts: Flask-App, Übersetzungen in SQLite und Build-Skript.",
        "intro": "Der Code dieser Website ist offen und darf gelesen und weiterverwendet werden. Das Projekt ist in Python geschrieben und läuft in zwei Fassungen aus derselben Quelle: eine Flask-App auf PythonAnywhere und statische Seiten auf GitHub Pages.",
        "repo_line": "Repository auf GitHub:",
        "structure_title": "Aufbau des Projekts",
        "items": [
            ("Flask-App", "flask_app.py enthält die Routen: Seiten, Assistent, Kontaktformular, sitemap und robots."),
            ("Inhalte und Übersetzungen", "Alle Texte liegen in einer SQLite-Datenbank (site.db), die aus translations.py entsteht und über db.py gelesen wird."),
            ("Seitengenerator", "renderer.py baut das HTML für jede Seite und jede Sprache: Titel, Beschreibung, hreflang, Navigation und strukturierte Daten."),
            ("Build-Skript", "build.py erzeugt die statische Fassung für GitHub Pages aus derselben Datenbank, ohne externe Werkzeuge."),
        ],
        "f_wp": "WordPress-Website",
        "f_repo": "GitHub-Repository",
        "f_app": "PythonAnywhere-Fassung",
    },
}

DATA["pt"] = {
    "ui": {
        "skip": "Ir para o conteúdo principal",
        "nav": "Menu principal",
        "lang_nav": "Escolher idioma",
        "lang_current": "Idioma atual",
        "footer_note": "Uma introdução à tecnologia para cegos no Egito. Sem formulários e sem rastreamento de visitantes.",
        "footer_contact": "Escreva-nos por e-mail",
        "brand_tagline": "Tecnologia para cegos no Egito",
        "nav_home": "Início",
        "nav_about": "Sobre o site",
        "nav_chat": "Assistente",
        "nav_tools": "Ferramentas de IA",
        "nav_contact": "Contato",
        "nav_learn": "Aprender programação",
        "nav_source": "Código do projeto",
        "chat_label": "A sua pergunta",
        "chat_send": "Enviar pergunta",
        "chat_answer_heading": "Resposta",
        "chat_empty": "Escreva primeiro uma pergunta.",
        "chat_quota": "O assistente atingiu por agora o limite de uso gratuito. Tente mais tarde ou use as ferramentas de IA diretamente na página de ferramentas.",
        "chat_error": "Sem resposta neste momento. Tente novamente daqui a pouco.",
        "chat_limit_note": "Até 20 mensagens por hora. As conversas não são guardadas.",
        "chat_tools_link": "Ferramentas de IA",
        "contact_name": "O seu nome (opcional)",
        "contact_message": "A sua mensagem",
        "contact_send_mail": "Enviar por e-mail",
        "contact_send_wa": "Enviar pelo WhatsApp",
        "contact_form_note": "A sua mensagem não é guardada no servidor do site: o formulário prepara uma mensagem pronta no seu e-mail ou no WhatsApp, e é você que a envia.",
        "contact_empty": "Escreva primeiro a mensagem.",
        "contact_ready": "A sua mensagem está pronta",
        "logo_alt": "Logotipo:",
        "tools_open": "Abrir",
        "task_heading": "Pedir uma tarefa",
    },
    "pages": {
        "home": {
            "title": "Tecnologia para cegos no Egito — Tecnologia para cegos egípcios",
            "desc": "Uma introdução à tecnologia para cegos no Egito: leitores de ecrã, braille, conteúdos digitais acessíveis e ferramentas de estudo e trabalho.",
            "body": """
<h1>Tecnologia para cegos no Egito</h1>
<p class="lead">Este site apresenta a tecnologia para cegos no Egito: as ferramentas e os programas em que as pessoas cegas se apoiam para ler, escrever, estudar e trabalhar, e a forma como os conteúdos digitais podem tornar-se utilizáveis para elas.</p>
<h2>O que o site cobre</h2>
<ul>
  <li>Leitores de ecrã no computador e no telemóvel, como o NVDA, e o seu uso na leitura, na escrita e na navegação.</li>
  <li>Braille: leitura pelo tato, linhas braille eletrónicas e impressão em braille.</li>
  <li>Conteúdos digitais acessíveis: sites, documentos, livros e exames.</li>
  <li>Ferramentas do dia a dia para estudar e trabalhar usadas por pessoas cegas no Egito.</li>
</ul>
<h2>Para quem</h2>
<p>Para pessoas cegas e com baixa visão, e para quem as ensina ou trabalha com elas: professores, famílias e programadores que querem sites e programas que funcionem com um leitor de ecrã.</p>
<h2>Conteúdo</h2>
<p>O site está no início e o conteúdo será acrescentado aos poucos. Páginas disponíveis: <a href="{about}">Sobre o site</a> e <a href="{contact}">Contato</a>.</p>
""",
        },
        "about": {
            "title": "Sobre o site — Tecnologia para cegos egípcios",
            "desc": "O que o site pretende, para quem é e como foi construído para funcionar com leitores de ecrã, segundo as WCAG 2.2 nível AA.",
            "body": """
<h1>Sobre o site</h1>
<p class="lead">O objetivo deste site é ser uma referência simples sobre a tecnologia para cegos no Egito: que ferramentas existem, como as pessoas cegas as usam nos estudos, no trabalho e na vida diária, e como construir conteúdos digitais que um leitor de ecrã consiga ler.</p>
<h2>Para quem foi escrito</h2>
<ul>
  <li>Para pessoas cegas e com baixa visão que querem saber que ferramentas existem e como usá-las.</li>
  <li>Para professores e famílias que acompanham um estudante cego.</li>
  <li>Para programadores e criadores de conteúdo que querem sites e documentos que funcionem com um leitor de ecrã.</li>
</ul>
<h2>Como o site foi construído</h2>
<p>O site é escrito em HTML e estilizado com CSS. O conteúdo está disponível em trinta idiomas e cada página declara o seu idioma e o seu sentido de leitura, incluindo da direita para a esquerda no árabe, hebraico, persa e urdu. Foram observados estes pontos:</p>
<ul>
  <li>Títulos em ordem hierárquica e alternativa textual para cada imagem.</li>
  <li>Nenhuma tabela em nenhuma página; a informação aparece em títulos e listas.</li>
  <li>Contraste elevado entre texto e fundo e tamanho de letra que cresce com as definições do navegador.</li>
  <li>Utilização completa por teclado, com ligação para saltar para o conteúdo e foco bem visível.</li>
  <li>Respeito pela definição do sistema para reduzir movimento e pelo modo escuro.</li>
  <li>Nomes claros para ligações e botões, e cada versão linguística ligada às restantes.</li>
</ul>
<p>Estes pontos seguem as Diretrizes de Acessibilidade para Conteúdo Web, WCAG 2.2, nível AA.</p>
<h2>Princípios</h2>
<ul>
  <li>Sem formulários que recolham dados e sem ferramentas de rastreamento ou análise de visitantes.</li>
  <li>Sem publicidade.</li>
  <li>Conteúdo em linguagem clara, atualizado aos poucos.</li>
</ul>
<p>Para qualquer observação sobre o site ou a sua acessibilidade, a página <a href="{contact}">Contato</a> é o caminho mais rápido.</p>
""",
        },
        "chat": {
            "title": "Assistente — Tecnologia para cegos egípcios",
            "desc": "Um assistente que responde em árabe e em inglês sobre a tecnologia para cegos no Egito.",
            "body": """
<h1>Assistente</h1>
<p class="lead">Pergunte sobre a tecnologia para cegos no Egito: leitores de ecrã, braille, acessibilidade dos conteúdos e ferramentas de estudo e trabalho. O assistente responde em árabe e em inglês.</p>
{chat_form}
<p class="note">Nem a pergunta nem a resposta ficam guardadas no servidor do site; a pergunta é enviada ao fornecedor do modelo para mostrar a resposta. O limite é de <strong>{limit}</strong> mensagens por hora; quando a quota gratuita termina, aparece uma mensagem clara com ligações alternativas.</p>
""",
        },
        "tools": {
            "title": "Ferramentas de IA — Tecnologia para cegos egípcios",
            "desc": "Ligações oficiais para modelos e agentes de IA que podem ser usados diretamente no navegador.",
            "body": """
<h1>Ferramentas de IA</h1>
<p class="lead">Modelos e agentes de IA que podem ser usados diretamente no navegador, com as suas ligações oficiais, para quem quer ir além do assistente deste site.</p>
<h2>Modelos e agentes</h2>
{tools_list}
<p>São ligações oficiais aos sites dos próprios modelos. Cada site tem a sua conta e as suas condições, e alguns exigem registo ou pagamento para os modelos mais fortes.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Contato — Tecnologia para cegos egípcios",
            "desc": "Formas de contactar o site: WhatsApp, Telegram, e-mail e um formulário de mensagem.",
            "body": """
<h1>Contato</h1>
<p class="lead">Para qualquer pergunta ou observação sobre o site ou o seu conteúdo, escolha o que lhe for mais cómodo.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Mensagem pelo WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Mensagem pelo Telegram</a></p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Formulário de mensagem</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Página não encontrada — Tecnologia para cegos egípcios",
            "desc": "A página pedida não existe neste site.",
            "body": """
<h1>Página não encontrada</h1>
<p class="lead">A ligação que abriu não leva a nenhuma página deste site.</p>
<p>Volte ao <a href="{home}">início</a>, leia <a href="{about}">Sobre o site</a> ou use a página <a href="{contact}">Contato</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Aprender programação",
        "title": "Aprender programação — Tecnologia para cegos egípcios",
        "desc": "Exemplos curtos em várias linguagens de programação com uma explicação breve, em blocos de texto que um leitor de ecrã consegue ler.",
        "intro": "Exemplos curtos em várias linguagens, todos fazem o mesmo: mostram uma saudação. Leia o exemplo e experimente-o num editor ou no terminal.",
        "note": "O programa completo mais simples nesta linguagem.",
        "compare": "Todos os exemplos fazem o mesmo trabalho; muda a forma. Python e JavaScript não precisam de declarar tipos, HTML e CSS constroem e dão estilo a uma página em vez de calcular, e C++, Rust e Go são compilados para um executável antes de correr.",
    },
    "source": {
        "nav": "Código do projeto",
        "title": "Código do projeto — Tecnologia para cegos egípcios",
        "desc": "O código do site é aberto: repositório no GitHub e estrutura do projeto: aplicação Flask, traduções em SQLite e script de construção.",
        "intro": "O código deste site é aberto e pode ser lido e reutilizado. O projeto é escrito em Python e funciona em duas versões a partir da mesma fonte: uma aplicação Flask no PythonAnywhere e páginas estáticas no GitHub Pages.",
        "repo_line": "Repositório no GitHub:",
        "structure_title": "Estrutura do projeto",
        "items": [
            ("Aplicação Flask", "flask_app.py contém as rotas: páginas, assistente, formulário de contacto, sitemap e robots."),
            ("Conteúdo e traduções", "Todos os textos estão numa base SQLite (site.db) criada a partir de translations.py e lida através de db.py."),
            ("Gerador de páginas", "renderer.py constrói o HTML de cada página e idioma: título, descrição, hreflang, navegação e dados estruturados."),
            ("Script de construção", "build.py constrói a versão estática para o GitHub Pages a partir da mesma base, sem ferramentas externas."),
        ],
        "f_wp": "Site WordPress",
        "f_repo": "Repositório no GitHub",
        "f_app": "Versão PythonAnywhere",
    },
}
