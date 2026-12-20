# -*- coding: utf-8 -*-
"""دفعة الترجمة الثانية (تكملة): اليونانية والبولندية."""

DATA = {}

DATA["el"] = {
    "ui": {
        "skip": "Μετάβαση στο κύριο περιεχόμενο",
        "nav": "Κύριο μενού",
        "lang_nav": "Επιλογή γλώσσας",
        "lang_current": "Τρέχουσα γλώσσα",
        "footer_note": "Μια εισαγωγή στην τεχνολογία για τυφλούς στην Αίγυπτο. Χωρίς φόρμες και χωρίς παρακολούθηση επισκεπτών.",
        "footer_contact": "Γράψτε μας με email",
        "brand_tagline": "Τεχνολογία για τυφλούς στην Αίγυπτο",
        "nav_home": "Αρχική",
        "nav_about": "Σχετικά με τον ιστότοπο",
        "nav_chat": "Βοηθός",
        "nav_tools": "Εργαλεία AI",
        "nav_contact": "Επικοινωνία",
        "nav_learn": "Μάθετε προγραμματισμό",
        "nav_source": "Κώδικας έργου",
        "chat_label": "Η ερώτησή σας",
        "chat_send": "Αποστολή ερώτησης",
        "chat_answer_heading": "Απάντηση",
        "chat_empty": "Γράψτε πρώτα μια ερώτηση.",
        "chat_quota": "Ο βοηθός έφτασε προς το παρόν το όριο δωρεάν χρήσης. Δοκιμάστε αργότερα ή χρησιμοποιήστε τα εργαλεία AI απευθείας από τη σελίδα εργαλείων.",
        "chat_error": "Δεν υπάρχει απάντηση τώρα. Δοκιμάστε ξανά σε λίγο.",
        "chat_limit_note": "Έως 20 μηνύματα την ώρα. Οι συνομιλίες δεν αποθηκεύονται.",
        "chat_tools_link": "Εργαλεία AI",
        "contact_name": "Το όνομά σας (προαιρετικό)",
        "contact_message": "Το μήνυμά σας",
        "contact_send_mail": "Αποστολή με email",
        "contact_send_wa": "Αποστολή με WhatsApp",
        "contact_form_note": "Το μήνυμά σας δεν αποθηκεύεται στον διακομιστή: η φόρμα ετοιμάζει ένα έτοιμο μήνυμα στο email ή στο WhatsApp σας και το στέλνετε εσείς.",
        "contact_empty": "Γράψτε πρώτα το μήνυμα.",
        "contact_ready": "Το μήνυμά σας είναι έτοιμο",
        "logo_alt": "Λογότυπο:",
        "tools_open": "Άνοιγμα",
        "task_heading": "Ζητήστε μια εργασία",
    },
    "pages": {
        "home": {
            "title": "Τεχνολογία για τυφλούς της Αιγύπτου",
            "desc": "Μια εισαγωγή στην τεχνολογία για τυφλούς στην Αίγυπτο: αναγνώστες οθόνης, braille, προσβάσιμο ψηφιακό περιεχόμενο και εργαλεία μελέτης και εργασίας.",
            "body": """
<h1>Τεχνολογία για τυφλούς στην Αίγυπτο</h1>
<p class="lead">Ο ιστότοπος παρουσιάζει την τεχνολογία για τυφλούς στην Αίγυπτο: τα εργαλεία και τα προγράμματα στα οποία στηρίζονται οι τυφλοί για ανάγνωση, γραφή, μελέτη και εργασία, και πώς το ψηφιακό περιεχόμενο γίνεται χρησιμοποιήσιμο γι' αυτούς.</p>
<h2>Τι καλύπτει ο ιστότοπος</h2>
<ul>
  <li>Αναγνώστες οθόνης σε υπολογιστή και τηλέφωνο, όπως το NVDA, και η χρήση τους στην ανάγνωση, τη γραφή και την περιήγηση.</li>
  <li>Braille: ανάγνωση με την αφή, ηλεκτρονικές οθόνες braille και εκτύπωση braille.</li>
  <li>Προσβάσιμο ψηφιακό περιεχόμενο: ιστότοποι, έγγραφα, βιβλία και εξετάσεις.</li>
  <li>Καθημερινά εργαλεία μελέτης και εργασίας που χρησιμοποιούν οι τυφλοί στην Αίγυπτο.</li>
</ul>
<h2>Για ποιους</h2>
<p>Για τυφλούς και άτομα με μειωμένη όραση, και για όσους τους διδάσκουν ή συνεργάζονται μαζί τους: εκπαιδευτικούς, γονείς και προγραμματιστές που θέλουν οι ιστότοποι και τα προγράμματά τους να λειτουργούν με αναγνώστη οθόνης.</p>
<h2>Περιεχόμενο</h2>
<p>Ο ιστότοπος είναι στην αρχή του και το περιεχόμενο θα προστίθεται σταδιακά. Διαθέσιμες σελίδες: <a href="{about}">Σχετικά με τον ιστότοπο</a> και <a href="{contact}">Επικοινωνία</a>.</p>
""",
        },
        "about": {
            "title": "Σχετικά με τον ιστότοπο — Τεχνολογία για τυφλούς της Αιγύπτου",
            "desc": "Τι επιδιώκει ο ιστότοπος, σε ποιους απευθύνεται και πώς χτίστηκε για αναγνώστες οθόνης κατά WCAG 2.2 επίπεδο AA.",
            "body": """
<h1>Σχετικά με τον ιστότοπο</h1>
<p class="lead">Στόχος του ιστότοπου είναι να είναι μια απλή πηγή για την τεχνολογία των τυφλών στην Αίγυπτο: ποια εργαλεία υπάρχουν, πώς τα χρησιμοποιούν οι τυφλοί στη μελέτη, την εργασία και την καθημερινότητα, και πώς χτίζεται ψηφιακό περιεχόμενο που μπορεί να διαβάσει ένας αναγνώστης οθόνης.</p>
<h2>Σε ποιους απευθύνεται</h2>
<ul>
  <li>Σε τυφλούς και άτομα με μειωμένη όραση που θέλουν να μάθουν ποια εργαλεία υπάρχουν και πώς χρησιμοποιούνται.</li>
  <li>Σε εκπαιδευτικούς και γονείς που συνοδεύουν έναν τυφλό μαθητή.</li>
  <li>Σε προγραμματιστές και δημιουργούς περιεχομένου που θέλουν σελίδες και έγγραφα που λειτουργούν με αναγνώστη οθόνης.</li>
</ul>
<h2>Πώς χτίστηκε</h2>
<p>Ο ιστότοπος είναι γραμμένος σε HTML και μορφοποιημένος με CSS. Το περιεχόμενο είναι διαθέσιμο σε τριάντα γλώσσες και κάθε σελίδα δηλώνει τη γλώσσα και την κατεύθυνση γραφής της, μαζί με δεξιά-προς-αριστερά για αραβικά, εβραϊκά, περσικά και ουρντού. Τηρήθηκαν τα εξής:</p>
<ul>
  <li>Ιεραρχημένες επικεφαλίδες και εναλλακτικό κείμενο για κάθε εικόνα.</li>
  <li>Κανένας πίνακας σε καμία σελίδα· οι πληροφορίες δίνονται με επικεφαλίδες και λίστες.</li>
  <li>Υψηλή αντίθεση κειμένου και φόντου και μέγεθος γραμμάτων που μεγαλώνει με τις ρυθμίσεις του προγράμματος περιήγησης.</li>
  <li>Πλήρης χρήση με πληκτρολόγιο, σύνδεσμος μετάβασης στο περιεχόμενο και εμφανής δείκτης εστίασης.</li>
  <li>Σεβασμός στη ρύθμιση του συστήματος για μείωση κίνησης και στη σκοτεινή λειτουργία.</li>
  <li>Σαφή ονόματα για συνδέσμους και κουμπιά και σύνδεση κάθε γλωσσικής έκδοσης με τις άλλες.</li>
</ul>
<p>Αυτά ακολουθούν τις Οδηγίες Προσβασιμότητας Περιεχομένου Ιστού, WCAG 2.2, επίπεδο AA.</p>
<h2>Αρχές</h2>
<ul>
  <li>Δεν υπάρχουν φόρμες συλλογής δεδομένων ούτε εργαλεία παρακολούθησης ή ανάλυσης επισκεπτών.</li>
  <li>Δεν εμφανίζονται διαφημίσεις.</li>
  <li>Το περιεχόμενο γράφεται σε απλή γλώσσα και ενημερώνεται σταδιακά.</li>
</ul>
<p>Για οποιοδήποτε σχόλιο για τον ιστότοπο ή την προσβασιμότητά του, η σελίδα <a href="{contact}">Επικοινωνία</a> είναι ο ταχύτερος δρόμος.</p>
""",
        },
        "chat": {
            "title": "Βοηθός — Τεχνολογία για τυφλούς της Αιγύπτου",
            "desc": "Ένας βοηθός που απαντά στα αραβικά και στα αγγλικά για την τεχνολογία των τυφλών στην Αίγυπτο.",
            "body": """
<h1>Βοηθός</h1>
<p class="lead">Ρωτήστε για την τεχνολογία των τυφλών στην Αίγυπτο: αναγνώστες οθόνης, braille, προσβασιμότητα περιεχομένου και εργαλεία μελέτης και εργασίας. Ο βοηθός απαντά στα αραβικά και στα αγγλικά.</p>
{chat_form}
<p class="note">Ούτε η ερώτηση ούτε η απάντηση αποθηκεύονται στον διακομιστή· η ερώτηση στέλνεται στον πάροχο του μοντέλου για να εμφανιστεί η απάντηση. Το όριο είναι <strong>{limit}</strong> μηνύματα την ώρα και όταν εξαντληθεί το δωρεάν όριο εμφανίζεται σαφές μήνυμα με εναλλακτικούς συνδέσμους.</p>
""",
        },
        "tools": {
            "title": "Εργαλεία AI — Τεχνολογία για τυφλούς της Αιγύπτου",
            "desc": "Επίσημοι σύνδεσμοι σε μοντέλα και πράκτορες AI που χρησιμοποιούνται απευθείας στο πρόγραμμα περιήγησης.",
            "body": """
<h1>Εργαλεία AI</h1>
<p class="lead">Μοντέλα και πράκτορες AI που χρησιμοποιούνται απευθείας στο πρόγραμμα περιήγησης, με τους επίσημους συνδέσμους τους, για όσους θέλουν να πάνε πιο πέρα από τον βοηθό αυτού του ιστότοπου.</p>
<h2>Μοντέλα και πράκτορες</h2>
{tools_list}
<p>Πρόκειται για επίσημους συνδέσμους στους ιστότοπους των ίδιων των μοντέλων. Κάθε ιστότοπος έχει δικό του λογαριασμό και όρους, και μερικοί ζητούν εγγραφή ή πληρωμή για τα ισχυρότερα μοντέλα.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Επικοινωνία — Τεχνολογία για τυφλούς της Αιγύπτου",
            "desc": "Τρόποι επικοινωνίας με τον ιστότοπο: WhatsApp, Telegram, email και φόρμα μηνύματος.",
            "body": """
<h1>Επικοινωνία</h1>
<p class="lead">Για κάθε ερώτηση ή σχόλιο σχετικά με τον ιστότοπο ή το περιεχόμενό του, διαλέξτε ό,τι σας βολεύει.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Μήνυμα στο WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Μήνυμα στο Telegram</a></p>
<h2>Email</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Φόρμα μηνύματος</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Η σελίδα δεν βρέθηκε — Τεχνολογία για τυφλούς της Αιγύπτου",
            "desc": "Η σελίδα που ζητήσατε δεν υπάρχει σε αυτόν τον ιστότοπο.",
            "body": """
<h1>Η σελίδα δεν βρέθηκε</h1>
<p class="lead">Ο σύνδεσμος που ανοίξατε δεν οδηγεί σε σελίδα αυτού του ιστότοπου.</p>
<p>Επιστρέψτε στην <a href="{home}">αρχική</a>, διαβάστε <a href="{about}">Σχετικά με τον ιστότοπο</a> ή χρησιμοποιήστε τη σελίδα <a href="{contact}">Επικοινωνία</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Μάθετε προγραμματισμό",
        "title": "Μάθετε προγραμματισμό — Τεχνολογία για τυφλούς της Αιγύπτου",
        "desc": "Σύντομα παραδείγματα σε διάφορες γλώσσες προγραμματισμού με σύντομη εξήγηση, σε μπλοκ κειμένου που διαβάζει αναγνώστης οθόνης.",
        "intro": "Σύντομα παραδείγματα σε διάφορες γλώσσες, όλα κάνουν το ίδιο: εμφανίζουν έναν χαιρετισμό. Διαβάστε το παράδειγμα και δοκιμάστε το σε επεξεργαστή ή τερματικό.",
        "note": "Το απλούστερο πλήρες πρόγραμμα σε αυτή τη γλώσσα.",
        "compare": "Όλα τα παραδείγματα κάνουν την ίδια δουλειά· αλλάζει η μορφή. Οι Python και JavaScript δεν χρειάζονται δήλωση τύπων, οι HTML και CSS χτίζουν και διαμορφώνουν σελίδα αντί να υπολογίζουν, και οι C++, Rust και Go μεταγλωττίζονται σε εκτελέσιμο πριν τρέξουν.",
    },
    "source": {
        "nav": "Κώδικας έργου",
        "title": "Κώδικας έργου — Τεχνολογία για τυφλούς της Αιγύπτου",
        "desc": "Ο κώδικας του ιστότοπου είναι ανοιχτός: αποθετήριο GitHub και δομή του έργου: εφαρμογή Flask, μεταφράσεις σε SQLite και σενάριο build.",
        "intro": "Ο κώδικας αυτού του ιστότοπου είναι ανοιχτός και μπορεί να διαβαστεί και να ξαναχρησιμοποιηθεί. Το έργο είναι γραμμένο σε Python και τρέχει σε δύο εκδόσεις από την ίδια πηγή: εφαρμογή Flask στο PythonAnywhere και στατικές σελίδες στο GitHub Pages.",
        "repo_line": "Αποθετήριο στο GitHub:",
        "structure_title": "Δομή του έργου",
        "items": [
            ("Εφαρμογή Flask", "Το flask_app.py περιέχει τις διαδρομές: σελίδες, βοηθό, φόρμα επικοινωνίας, sitemap και robots."),
            ("Περιεχόμενο και μεταφράσεις", "Όλα τα κείμενα βρίσκονται σε βάση SQLite (site.db) που χτίζεται από το translations.py και διαβάζεται μέσω του db.py."),
            ("Γεννήτρια σελίδων", "Το renderer.py χτίζει το HTML για κάθε σελίδα και γλώσσα: τίτλο, περιγραφή, hreflang, πλοήγηση και δομημένα δεδομένα."),
            ("Σενάριο build", "Το build.py χτίζει τη στατική έκδοση για το GitHub Pages από την ίδια βάση, χωρίς εξωτερικά εργαλεία."),
        ],
        "f_wp": "Ιστότοπος WordPress",
        "f_repo": "Αποθετήριο GitHub",
        "f_app": "Έκδοση PythonAnywhere",
    },
}

DATA["pl"] = {
    "ui": {
        "skip": "Przejdź do treści głównej",
        "nav": "Menu główne",
        "lang_nav": "Wybierz język",
        "lang_current": "Bieżący język",
        "footer_note": "Wprowadzenie do technologii dla niewidomych w Egipcie. Bez formularzy i bez śledzenia odwiedzających.",
        "footer_contact": "Napisz do nas e-mailem",
        "brand_tagline": "Technologia dla niewidomych w Egipcie",
        "nav_home": "Strona główna",
        "nav_about": "O stronie",
        "nav_chat": "Asystent",
        "nav_tools": "Narzędzia AI",
        "nav_contact": "Kontakt",
        "nav_learn": "Nauka programowania",
        "nav_source": "Kod projektu",
        "chat_label": "Twoje pytanie",
        "chat_send": "Wyślij pytanie",
        "chat_answer_heading": "Odpowiedź",
        "chat_empty": "Najpierw napisz pytanie.",
        "chat_quota": "Asystent osiągnął teraz limit darmowego użycia. Spróbuj później lub skorzystaj z narzędzi AI bezpośrednio na stronie narzędzi.",
        "chat_error": "Teraz brak odpowiedzi. Spróbuj ponownie za chwilę.",
        "chat_limit_note": "Do 20 wiadomości na godzinę. Rozmowy nie są zapisywane.",
        "chat_tools_link": "Narzędzia AI",
        "contact_name": "Twoje imię (opcjonalnie)",
        "contact_message": "Twoja wiadomość",
        "contact_send_mail": "Wyślij e-mailem",
        "contact_send_wa": "Wyślij przez WhatsApp",
        "contact_form_note": "Wiadomość nie jest zapisywana na serwerze: formularz przygotowuje gotową wiadomość w Twoim e-mailu lub WhatsApp, a wysyłasz ją sam.",
        "contact_empty": "Najpierw napisz wiadomość.",
        "contact_ready": "Twoja wiadomość jest gotowa",
        "logo_alt": "Logo:",
        "tools_open": "Otwórz",
        "task_heading": "Poproś o zadanie",
    },
    "pages": {
        "home": {
            "title": "Technologia dla niewidomych w Egipcie",
            "desc": "Wprowadzenie do technologii dla niewidomych w Egipcie: czytniki ekranu, braille, dostępne treści cyfrowe oraz narzędzia do nauki i pracy.",
            "body": """
<h1>Technologia dla niewidomych w Egipcie</h1>
<p class="lead">Ta strona przybliża technologię dla niewidomych w Egipcie: narzędzia i programy, na których niewidomi opierają się przy czytaniu, pisaniu, nauce i pracy, oraz sposoby, dzięki którym treści cyfrowe stają się dla nich użyteczne.</p>
<h2>Co obejmuje strona</h2>
<ul>
  <li>Czytniki ekranu na komputerze i telefonie, takie jak NVDA, i ich użycie przy czytaniu, pisaniu i przeglądaniu.</li>
  <li>Braille: czytanie dotykiem, elektroniczne monitory brajlowskie i druk brajlem.</li>
  <li>Dostępne treści cyfrowe: strony, dokumenty, książki i egzaminy.</li>
  <li>Codzienne narzędzia do nauki i pracy używane przez niewidomych w Egipcie.</li>
</ul>
<h2>Dla kogo</h2>
<p>Dla niewidomych i słabowidzących oraz dla tych, którzy ich uczą lub z nimi pracują: nauczycieli, rodziców i programistów, którzy chcą, by ich strony i programy działały z czytnikiem ekranu.</p>
<h2>Treść</h2>
<p>Strona jest na początku drogi, a treści będą dodawane stopniowo. Dostępne strony: <a href="{about}">O stronie</a> i <a href="{contact}">Kontakt</a>.</p>
""",
        },
        "about": {
            "title": "O stronie — Technologia dla niewidomych w Egipcie",
            "desc": "Cel strony, dla kogo jest i jak została zbudowana, by działać z czytnikami ekranu zgodnie z WCAG 2.2 na poziomie AA.",
            "body": """
<h1>O stronie</h1>
<p class="lead">Celem tej strony jest być prostym źródłem o technologii dla niewidomych w Egipcie: jakie narzędzia istnieją, jak niewidomi używają ich w nauce, pracy i codziennym życiu oraz jak budować treści cyfrowe, które czyta czytnik ekranu.</p>
<h2>Dla kogo jest napisana</h2>
<ul>
  <li>Dla niewidomych i słabowidzących, którzy chcą wiedzieć, jakie narzędzia istnieją i jak ich używać.</li>
  <li>Dla nauczycieli i rodziców towarzyszących niewidomemu uczniowi.</li>
  <li>Dla programistów i twórców treści, którzy chcą, by ich strony i dokumenty działały z czytnikiem ekranu.</li>
</ul>
<h2>Jak strona została zbudowana</h2>
<p>Strona jest napisana w HTML i ostylowana w CSS. Treść jest dostępna w trzydziestu językach, a każda strona podaje swój język i kierunek pisma, także od prawej do lewej dla arabskiego, hebrajskiego, perskiego i urdu. Uwzględniono:</p>
<ul>
  <li>Nagłówki w kolejności i tekst alternatywny dla każdego obrazu.</li>
  <li>Brak tabel na każdej stronie; informacje są w nagłówkach i listach.</li>
  <li>Wysoki kontrast tekstu i tła oraz rozmiar pisma rosnący wraz z ustawieniami przeglądarki.</li>
  <li>Pełną obsługę klawiaturą, link pomijający do treści i wyraźny wskaźnik fokusu.</li>
  <li>Poszanowanie systemowego ustawienia ograniczenia ruchu i trybu ciemnego.</li>
  <li>Jasne nazwy linków i przycisków oraz powiązanie każdej wersji językowej z pozostałymi.</li>
</ul>
<p>Te zasady są zgodne z Wytycznymi dotyczącymi dostępności treści internetowych, WCAG 2.2, poziom AA.</p>
<h2>Zasady</h2>
<ul>
  <li>Brak formularzy zbierających dane i brak narzędzi śledzenia lub analizy odwiedzających.</li>
  <li>Brak reklam.</li>
  <li>Treść pisana prostym językiem i uzupełniana stopniowo.</li>
</ul>
<p>Wszelkie uwagi o stronie lub jej dostępności najszybciej przekażesz przez stronę <a href="{contact}">Kontakt</a>.</p>
""",
        },
        "chat": {
            "title": "Asystent — Technologia dla niewidomych w Egipcie",
            "desc": "Asystent, który odpowiada po arabsku i po angielsku na pytania o technologię dla niewidomych w Egipcie.",
            "body": """
<h1>Asystent</h1>
<p class="lead">Zapytaj o technologię dla niewidomych w Egipcie: czytniki ekranu, braille, dostępność treści oraz narzędzia do nauki i pracy. Asystent odpowiada po arabsku i po angielsku.</p>
{chat_form}
<p class="note">Ani pytanie, ani odpowiedź nie są zapisywane na serwerze; pytanie trafia do dostawcy modelu, aby pokazać odpowiedź. Limit to <strong>{limit}</strong> wiadomości na godzinę, a po wyczerpaniu darmowego limitu pojawia się jasny komunikat z linkami zastępczymi.</p>
""",
        },
        "tools": {
            "title": "Narzędzia AI — Technologia dla niewidomych w Egipcie",
            "desc": "Oficjalne linki do modeli i agentów AI, których można używać bezpośrednio w przeglądarce.",
            "body": """
<h1>Narzędzia AI</h1>
<p class="lead">Modele i agenci AI, których można używać bezpośrednio w przeglądarce, wraz z oficjalnymi linkami, dla tych, którzy chcą wyjść poza asystenta tej strony.</p>
<h2>Modele i agenci</h2>
{tools_list}
<p>To oficjalne linki do stron samych modeli. Każda strona ma własne konto i zasady, a niektóre wymagają rejestracji lub płatności za najmocniejsze modele.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Kontakt — Technologia dla niewidomych w Egipcie",
            "desc": "Sposoby kontaktu ze stroną: WhatsApp, Telegram, e-mail i formularz wiadomości.",
            "body": """
<h1>Kontakt</h1>
<p class="lead">W każdej sprawie dotyczącej strony lub jej treści wybierz najwygodniejszą drogę.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Wiadomość przez WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Wiadomość przez Telegram</a></p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Formularz wiadomości</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Nie znaleziono strony — Technologia dla niewidomych w Egipcie",
            "desc": "Żądanej strony nie ma na tej stronie internetowej.",
            "body": """
<h1>Nie znaleziono strony</h1>
<p class="lead">Otwarty link nie prowadzi do żadnej strony tej witryny.</p>
<p>Wróć na <a href="{home}">stronę główną</a>, przeczytaj <a href="{about}">O stronie</a> lub skorzystaj ze strony <a href="{contact}">Kontakt</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Nauka programowania",
        "title": "Nauka programowania — Technologia dla niewidomych w Egipcie",
        "desc": "Krótkie przykłady w różnych językach programowania z zwięzłym objaśnieniem, w blokach tekstowych czytelnych dla czytnika ekranu.",
        "intro": "Krótkie przykłady w różnych językach, wszystkie robią to samo: wypisują powitanie. Przeczytaj przykład i wypróbuj go w edytorze lub terminalu.",
        "note": "Najprostszy pełny program w tym języku.",
        "compare": "Wszystkie przykłady wykonują tę samą pracę; różni się forma. Python i JavaScript nie wymagają deklarowania typów, HTML i CSS budują i ozdabiają stronę, a nie liczą, a C++, Rust i Go są kompilowane do pliku wykonywalnego przed uruchomieniem.",
    },
    "source": {
        "nav": "Kod projektu",
        "title": "Kod projektu — Technologia dla niewidomych w Egipcie",
        "desc": "Kod strony jest otwarty: repozytorium GitHub i budowa projektu: aplikacja Flask, tłumaczenia w SQLite i skrypt budujący.",
        "intro": "Kod tej strony jest otwarty i można go czytać oraz używać ponownie. Projekt jest napisany w Pythonie i działa w dwóch wersjach z jednego źródła: aplikacja Flask na PythonAnywhere i statyczne strony na GitHub Pages.",
        "repo_line": "Repozytorium na GitHubie:",
        "structure_title": "Budowa projektu",
        "items": [
            ("Aplikacja Flask", "flask_app.py zawiera trasy: strony, asystent, formularz kontaktu, sitemap i robots."),
            ("Treść i tłumaczenia", "Wszystkie teksty są w bazie SQLite (site.db) tworzonej z translations.py i czytanej przez db.py."),
            ("Generator stron", "renderer.py buduje HTML dla każdej strony i języka: tytuł, opis, hreflang, nawigację i dane strukturalne."),
            ("Skrypt budujący", "build.py buduje wersję statyczną dla GitHub Pages z tej samej bazy, bez zewnętrznych narzędzi."),
        ],
        "f_wp": "Strona WordPress",
        "f_repo": "Repozytorium GitHub",
        "f_app": "Wersja PythonAnywhere",
    },
}
