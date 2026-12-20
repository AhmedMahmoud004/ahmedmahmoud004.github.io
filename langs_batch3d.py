# -*- coding: utf-8 -*-
"""دفعة الترجمة الثالثة (تكملة): الفيتنامية."""

DATA = {}

DATA["vi"] = {
    "ui": {
        "skip": "Chuyển đến nội dung chính",
        "nav": "Menu chính",
        "lang_nav": "Chọn ngôn ngữ",
        "lang_current": "Ngôn ngữ hiện tại",
        "footer_note": "Giới thiệu về công nghệ cho người khiếm thị ở Ai Cập. Không có biểu mẫu và không theo dõi khách truy cập.",
        "footer_contact": "Liên hệ với chúng tôi qua email",
        "brand_tagline": "Công nghệ cho người khiếm thị ở Ai Cập",
        "nav_home": "Trang đầu",
        "nav_about": "Giới thiệu trang",
        "nav_chat": "Trợ lý",
        "nav_tools": "Công cụ AI",
        "nav_contact": "Liên hệ",
        "nav_learn": "Học lập trình",
        "nav_source": "Mã nguồn dự án",
        "chat_label": "Câu hỏi của bạn",
        "chat_send": "Gửi câu hỏi",
        "chat_answer_heading": "Trả lời",
        "chat_empty": "Hãy viết câu hỏi trước.",
        "chat_quota": "Trợ lý đã dùng hết hạn mức miễn phí hiện tại. Hãy thử lại sau ít phút, hoặc dùng trực tiếp các công cụ AI ở trang công cụ.",
        "chat_error": "Hiện chưa có câu trả lời. Vui lòng thử lại sau giây lát.",
        "chat_limit_note": "Tối đa 20 tin nhắn mỗi giờ. Các cuộc trò chuyện không được lưu.",
        "chat_tools_link": "Công cụ AI",
        "contact_name": "Tên của bạn (không bắt buộc)",
        "contact_message": "Tin nhắn của bạn",
        "contact_send_mail": "Gửi qua email",
        "contact_send_wa": "Gửi qua WhatsApp",
        "contact_form_note": "Tin nhắn của bạn không được lưu trên máy chủ của trang: biểu mẫu chỉ soạn sẵn một tin nhắn trong email hoặc WhatsApp của bạn và bạn tự gửi đi.",
        "contact_empty": "Hãy viết tin nhắn trước.",
        "contact_ready": "Tin nhắn của bạn đã sẵn sàng",
        "logo_alt": "Biểu trưng:",
        "tools_open": "Mở",
        "task_heading": "Yêu cầu một việc",
    },
    "pages": {
        "home": {
            "title": "Công nghệ cho người khiếm thị Ai Cập",
            "desc": "Giới thiệu về công nghệ cho người khiếm thị ở Ai Cập: trình đọc màn hình, chữ nổi Braille, nội dung số dễ tiếp cận và công cụ hằng ngày cho học tập và công việc.",
            "body": """
<h1>Công nghệ cho người khiếm thị ở Ai Cập</h1>
<p class="lead">Trang này giới thiệu về công nghệ cho người khiếm thị ở Ai Cập: những công cụ và chương trình mà người khiếm thị dựa vào để đọc, viết, học và làm việc, và cách làm cho nội dung số trở nên dùng được với họ.</p>
<h2>Trang này đề cập những gì</h2>
<ul>
  <li>Trình đọc màn hình trên máy tính và điện thoại, như NVDA, và cách dùng chúng để đọc, viết và duyệt web.</li>
  <li>Chữ nổi Braille: đọc bằng tay, màn hình Braille điện tử và in chữ nổi.</li>
  <li>Nội dung số dễ tiếp cận: trang web, tài liệu, sách và bài thi.</li>
  <li>Công cụ học tập và làm việc hằng ngày mà người khiếm thị ở Ai Cập sử dụng.</li>
</ul>
<h2>Dành cho ai</h2>
<p>Dành cho người khiếm thị và người nhìn kém, và cho những ai dạy họ hoặc làm việc với họ: giáo viên, phụ huynh và lập trình viên muốn trang web và chương trình của mình chạy được với trình đọc màn hình.</p>
<h2>Nội dung</h2>
<p>Trang mới ở bước đầu và nội dung sẽ được thêm dần. Các trang hiện có: <a href="{about}">Giới thiệu trang</a> và <a href="{contact}">Liên hệ</a>.</p>
""",
        },
        "about": {
            "title": "Giới thiệu trang — Công nghệ cho người khiếm thị Ai Cập",
            "desc": "Trang hướng tới điều gì, dành cho ai và được xây dựng thế nào để chạy với trình đọc màn hình theo WCAG 2.2 mức AA.",
            "body": """
<h1>Giới thiệu trang</h1>
<p class="lead">Mục tiêu của trang là một nguồn tham khảo đơn giản về công nghệ cho người khiếm thị ở Ai Cập: có những công cụ nào, người khiếm thị dùng chúng thế nào trong học tập, công việc và sinh hoạt, và làm sao xây dựng nội dung số để trình đọc màn hình đọc được.</p>
<h2>Dành cho ai</h2>
<ul>
  <li>Người khiếm thị và người nhìn kém muốn biết có công cụ nào và dùng ra sao.</li>
  <li>Giáo viên và phụ huynh đồng hành cùng một học sinh khiếm thị.</li>
  <li>Lập trình viên và người làm nội dung muốn trang web và tài liệu chạy được với trình đọc màn hình.</li>
</ul>
<h2>Trang được xây dựng thế nào</h2>
<p>Trang viết bằng HTML và trình bày bằng CSS. Nội dung có bằng ba mươi ngôn ngữ, và mỗi trang tự khai báo ngôn ngữ và chiều chữ của mình, kể cả chiều phải sang trái cho tiếng Ả Rập, Do Thái, Ba Tư và Urdu. Đã lưu ý những điểm sau:</p>
<ul>
  <li>Tiêu đề theo thứ tự và văn bản thay thế cho mọi hình ảnh.</li>
  <li>Không có bảng ở bất kỳ trang nào; thông tin trình bày bằng tiêu đề và danh sách.</li>
  <li>Độ tương phản cao giữa chữ và nền, chữ lớn lên theo thiết lập của trình duyệt.</li>
  <li>Dùng được hoàn toàn bằng bàn phím, có liên kết bỏ qua đến nội dung và dấu tiêu điểm rõ ràng.</li>
  <li>Tôn trọng thiết lập giảm chuyển động của hệ điều hành và chế độ tối.</li>
  <li>Tên liên kết và nút rõ ràng, và mỗi bản ngôn ngữ được liên kết với các bản khác.</li>
</ul>
<p>Những điều này theo Hướng dẫn về khả năng tiếp cận nội dung web, WCAG 2.2, mức AA.</p>
<h2>Nguyên tắc nội dung</h2>
<ul>
  <li>Không có biểu mẫu thu thập dữ liệu trên trang, và không có công cụ theo dõi khách truy cập.</li>
  <li>Không hiển thị quảng cáo.</li>
  <li>Nội dung viết bằng ngôn ngữ đơn giản và cập nhật dần.</li>
</ul>
<p>Mọi góp ý về trang hoặc về khả năng tiếp cận của trang, <a href="{contact}">Liên hệ</a> là đường nhanh nhất.</p>
""",
        },
        "chat": {
            "title": "Trợ lý — Công nghệ cho người khiếm thị Ai Cập",
            "desc": "Trợ lý trả lời bằng tiếng Ả Rập và tiếng Anh về công nghệ cho người khiếm thị ở Ai Cập và các công cụ của nó.",
            "body": """
<h1>Trợ lý</h1>
<p class="lead">Hãy hỏi về công nghệ cho người khiếm thị ở Ai Cập: trình đọc màn hình, chữ nổi Braille, nội dung dễ tiếp cận và công cụ học tập, làm việc. Trợ lý trả lời bằng tiếng Ả Rập và tiếng Anh.</p>
{chat_form}
<p class="note">Câu hỏi và câu trả lời đều không được lưu trên máy chủ của trang; câu hỏi được gửi đến nhà cung cấp mô hình để hiển thị câu trả lời. Giới hạn là <strong>{limit}</strong> tin nhắn mỗi giờ, và khi hết hạn mức miễn phí sẽ hiện thông báo rõ ràng kèm liên kết thay thế.</p>
""",
        },
        "tools": {
            "title": "Công cụ AI — Công nghệ cho người khiếm thị Ai Cập",
            "desc": "Liên kết chính thức đến các mô hình và tác nhân AI có thể dùng trực tiếp trong trình duyệt.",
            "body": """
<h1>Công cụ AI</h1>
<p class="lead">Các mô hình và tác nhân AI có thể dùng trực tiếp trong trình duyệt, kèm liên kết chính thức, cho ai muốn đi xa hơn trợ lý của trang này.</p>
<h2>Mô hình và tác nhân</h2>
{tools_list}
<p>Đây là liên kết chính thức đến chính trang của các mô hình. Mỗi trang có tài khoản và điều khoản riêng, và một số cần đăng ký hoặc trả phí để dùng các mô hình mạnh nhất.</p>
<h2>{task_heading}</h2>
{chat_form}
""",
        },
        "contact": {
            "title": "Liên hệ — Công nghệ cho người khiếm thị Ai Cập",
            "desc": "Các cách liên hệ với trang: WhatsApp, Telegram, email và một biểu mẫu tin nhắn.",
            "body": """
<h1>Liên hệ</h1>
<p class="lead">Với mọi câu hỏi hay góp ý về trang hoặc nội dung của trang, hãy chọn cách thuận tiện cho bạn.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Nhắn qua WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Nhắn qua Telegram</a></p>
<h2>Email</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Biểu mẫu tin nhắn</h2>
{contact_form}
""",
        },
        "notfound": {
            "title": "Không tìm thấy trang — Công nghệ cho người khiếm thị Ai Cập",
            "desc": "Trang bạn yêu cầu không có trên trang này.",
            "body": """
<h1>Không tìm thấy trang</h1>
<p class="lead">Liên kết bạn mở không dẫn đến trang nào của trang web này.</p>
<p>Bạn có thể về <a href="{home}">trang đầu</a>, đọc <a href="{about}">Giới thiệu trang</a>, hoặc dùng trang <a href="{contact}">Liên hệ</a>.</p>
""",
        },
    },
    "learn": {
        "nav": "Học lập trình",
        "title": "Học lập trình — Công nghệ cho người khiếm thị Ai Cập",
        "desc": "Ví dụ ngắn bằng nhiều ngôn ngữ lập trình kèm giải thích gọn, trong các khối chữ chạy được với trình đọc màn hình.",
        "intro": "Ví dụ ngắn bằng nhiều ngôn ngữ, tất cả làm cùng một việc: in một lời chào. Hãy đọc ví dụ rồi thử trong trình soạn thảo hoặc dòng lệnh.",
        "note": "Chương trình hoàn chỉnh đơn giản nhất bằng ngôn ngữ này.",
        "compare": "Mọi ví dụ làm cùng một việc; khác nhau ở hình thức. Python và JavaScript không cần khai báo kiểu, HTML và CSS dựng và trang trí trang chứ không tính toán, còn C++, Rust và Go được biên dịch thành tệp chạy được trước khi chạy.",
    },
    "source": {
        "nav": "Mã nguồn dự án",
        "title": "Mã nguồn dự án — Công nghệ cho người khiếm thị Ai Cập",
        "desc": "Mã của trang là mở: kho GitHub và cấu trúc dự án: ứng dụng Flask, bản dịch trong SQLite và một script biên dịch.",
        "intro": "Mã của trang này là mở, có thể đọc và dùng lại. Dự án viết bằng Python và chạy hai phiên bản từ cùng một nguồn: ứng dụng Flask trên PythonAnywhere và các trang tĩnh trên GitHub Pages.",
        "repo_line": "Kho trên GitHub:",
        "structure_title": "Cấu trúc dự án",
        "items": [
            ("Ứng dụng Flask", "flask_app.py chứa các tuyến: trang, trợ lý, biểu mẫu liên hệ, sitemap và robots."),
            ("Nội dung và bản dịch", "Mọi văn bản nằm trong cơ sở dữ liệu SQLite (site.db) dựng từ translations.py và đọc qua db.py."),
            ("Bộ dựng trang", "renderer.py dựng HTML cho mọi trang và ngôn ngữ: tiêu đề, mô tả, hreflang, điều hướng và dữ liệu có cấu trúc."),
            ("Script biên dịch", "build.py dựng bản tĩnh cho GitHub Pages từ cùng cơ sở dữ liệu, không cần công cụ ngoài."),
        ],
        "f_wp": "Trang WordPress",
        "f_repo": "Kho GitHub",
        "f_app": "Bản PythonAnywhere",
    },
}
