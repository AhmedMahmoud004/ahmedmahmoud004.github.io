# -*- coding: utf-8 -*-
"""يدقق العناصر التفاعلية في صفحات HTML المنشورة: اسم مقروء وتسمية مجموعة."""
import collections
import glob
import json
import sys
from html.parser import HTMLParser

INTERACTIVE = {"button", "select", "textarea", "summary"}
INPUT_TYPES = {"checkbox", "radio", "text", "search", "file", "submit", "email", "tel", "number", "range", "date", "url", "password", "reset", "button"}


class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.labels_for = collections.defaultdict(str)
        self.elements = []
        self.images = []
        self.capture = None
        self.capture_text = []
        self.legend_depth = []
        self.tag_stack = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("fieldset", "div", "section", "form"):
            self.legend_depth.append({"tag": tag, "legend": False,
                                      "aria": attrs.get("aria-label") or attrs.get("aria-labelledby") or "",
                                      "role": attrs.get("role", "")})
            self.tag_stack.append(tag)
        if tag == "legend" and self.legend_depth:
            for level in reversed(self.legend_depth):
                if level["tag"] == "fieldset":
                    level["legend"] = True
                    break
        if tag == "label" and attrs.get("for"):
            self.capture = ("label", attrs["for"])
            self.capture_text = []
        if tag == "img":
            self.images.append({"src": attrs.get("src", ""), "alt": attrs.get("alt"),
                                "aria_hidden": attrs.get("aria-hidden", ""),
                                "role": attrs.get("role", "")})
        if tag in INTERACTIVE or tag == "input" or tag == "a" or tag == "details":
            kind = tag
            if tag == "input":
                kind = "input[%s]" % attrs.get("type", "text")
            group = None
            for level in reversed(self.legend_depth):
                if level["legend"] or level["aria"] or level["role"] in ("group", "radiogroup", "region", "search"):
                    group = level["tag"] + ("+legend" if level["legend"] else "+aria")
                    break
            self.elements.append({
                "implicit_label": getattr(self, "open_labels", 0) > 0,
                "kind": kind, "tag": tag, "id": attrs.get("id", ""),
                "aria_label": attrs.get("aria-label", ""),
                "aria_labelledby": attrs.get("aria-labelledby", ""),
                "title": attrs.get("title", ""),
                "for_label": "", "text": "", "group": group,
                "href": attrs.get("href", ""), "name": attrs.get("name", ""),
                "aria_current": attrs.get("aria-current", ""),
                "aria_expanded": attrs.get("aria-expanded", ""),
            })
            if tag in ("button", "a", "summary"):
                self.capture = ("text", len(self.elements) - 1)
                self.capture_text = []
        self.stack.append(tag)
        if tag == "label" and not attrs.get("for"):
            self.open_labels = getattr(self, "open_labels", 0) + 1

    def handle_endtag(self, tag):
        if tag in ("fieldset", "div", "section", "form"):
            if getattr(self, "tag_stack", None) and self.tag_stack and self.tag_stack[-1] == tag:
                self.tag_stack.pop()
                if self.legend_depth:
                    self.legend_depth.pop()
        if tag == "label" and getattr(self, "open_labels", 0):
            self.open_labels -= 1
        if tag == "label" and self.capture and self.capture[0] == "label":
            self.labels_for[self.capture[1]] = " ".join("".join(self.capture_text).split())
            self.capture = None
        if tag in ("button", "a", "summary") and self.capture and self.capture[0] == "text":
            index = self.capture[1]
            self.elements[index]["text"] = " ".join("".join(self.capture_text).split())
            self.capture = None
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if self.capture:
            self.capture_text.append(data)


def audit_file(path):
    parser = Audit()
    parser.feed(open(path, encoding="utf-8", errors="replace").read())
    problems = []
    for element in parser.elements:
        if element["tag"] == "a":
            if not element["href"] or element["href"].startswith("#"):
                if not (element["text"] or element["aria_label"] or element["aria_labelledby"] or element["title"]):
                    problems.append(("a بلا اسم", element))
            elif not (element["text"] or element["aria_label"] or element["aria_labelledby"] or element["title"]):
                problems.append(("a بلا اسم", element))
            continue
        if element["tag"] == "details":
            continue
        named = bool(element["aria_label"] or element["aria_labelledby"] or element["title"]
                     or element["text"] or element.get("implicit_label")
                     or parser.labels_for.get(element["id"]))
        if not named:
            problems.append(("%s بلا اسم" % element["kind"], element))
        if element["kind"] in ("input[checkbox]", "input[radio]", "input[file]", "input[text]", "input[search]", "select", "textarea"):
            if not element["group"]:
                problems.append(("%s بلا مجموعة مسمّاة" % element["kind"], element))
    for image in parser.images:
        alt = image["alt"]
        if alt is None:
            if image["aria_hidden"] != "true" and image["role"] not in ("presentation", "none"):
                problems.append(("صورة بلا alt", image))
        elif alt.strip() and __import__("re").search(r"\.(png|jpe?g|gif|svg|webp)$|_|%20", alt, __import__("re").I):
            problems.append(("alt باسم ملف", image))
    return parser.elements, problems


def main(pattern="*.html"):
    files = sorted(glob.glob(pattern)) or sorted(glob.glob("*/*.html"))
    totals = collections.Counter()
    named_missing = collections.Counter()
    group_missing = collections.Counter()
    worst = []
    for path in files:
        elements, problems = audit_file(path)
        for element in elements:
            totals[element["kind"]] += 1
        for reason, element in problems:
            if "مجموعة" in reason:
                group_missing[element["kind"]] += 1
            else:
                named_missing[element["kind"]] += 1
        if problems:
            worst.append((len(problems), path))
    print("ملفات:", len(files))
    print("%-16s %6s %8s %8s" % ("النوع", "العدد", "بلا اسم", "بلا مجموعة"))
    for kind, count in totals.most_common():
        print("%-16s %6d %8d %8d" % (kind, count, named_missing[kind], group_missing[kind]))
    print("إجمالي العناصر:", sum(totals.values()))
    print("بلا اسم:", sum(named_missing.values()), "| بلا مجموعة:", sum(group_missing.values()))
    worst.sort(reverse=True)
    print("أسوأ الملفات:", worst[:5])
    return 0 if not (sum(named_missing.values()) + sum(group_missing.values())) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "*.html"))
