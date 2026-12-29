"""Generate NUCLEARES_Compact_Manual.pdf from NUCLEARES_Compact_Manual.md.

Requires:
  - Python package: markdown (pip install markdown)
  - Google Chrome or Microsoft Edge installed locally
"""

import pathlib
import re
import subprocess
import tempfile

import markdown

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
MD_PATH = BASE_DIR / "NUCLEARES_Compact_Manual.md"
PDF_PATH = BASE_DIR / "NUCLEARES_Compact_Manual.pdf"

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def convert_latex_to_html(text: str) -> str:
    """Convert the manual's inline and display LaTeX math to clean HTML/Unicode."""
    # Display equation in Chapter 10 (I-135 -> Xe-135 -> Cs-135 decay chain)
    display_eq_html = (
        '<div class="math-display">'
        '<sup>235</sup>U + <i>n</i> &nbsp;&longrightarrow;&nbsp; &hellip; &nbsp;&longrightarrow;&nbsp; '
        '<sup>135</sup>I '
        '<span class="arrow-stack"><span class="arrow-top"><i>t</i><sub>1/2</sub> = 6.57 h</span>'
        '<span class="arrow-sym">&mdash;&rarr;</span></span> '
        '<sup>135</sup>Xe '
        '<span class="arrow-stack"><span class="arrow-top"><i>t</i><sub>1/2</sub> = 9.14 h</span>'
        '<span class="arrow-sym">&mdash;&rarr;</span></span> '
        '<sup>135</sup>Cs'
        '</div>'
    )
    text = re.sub(r'\$\$.*?\$\$', display_eq_html, text, flags=re.S)

    # Inline math expressions (exact mappings first, then clean general fallback)
    replacements = {
        r'\text{UO}_2': 'UO<sub>2</sub>',
        r'^{235}\text{U}': '<sup>235</sup>U',
        r'^{238}\text{U}': '<sup>238</sup>U',
        r'^{135}\text{I}': '<sup>135</sup>I',
        r'^{135}\text{Xe}': '<sup>135</sup>Xe',
        r'^{136}\text{Xe}': '<sup>136</sup>Xe',
        r'^{135}\text{Cs}': '<sup>135</sup>Cs',
        r'^{10}\text{B}': '<sup>10</sup>B',
        r'\text{H}_2\text{O}': 'H<sub>2</sub>O',
        r'\text{H}_3\text{BO}_3': 'H<sub>3</sub>BO<sub>3</sub>',
        r'\text{H}_2': 'H<sub>2</sub>',
        r'\text{NaOH}': 'NaOH',
        r'\text{LiOH}': 'LiOH',
        r'k_\text{eff} < 1': '<i>k</i><sub>eff</sub> &lt; 1',
        r'k_\text{eff} = 1': '<i>k</i><sub>eff</sub> = 1',
        r'k_\text{eff} > 1': '<i>k</i><sub>eff</sub> &gt; 1',
        r'k_\text{eff}': '<i>k</i><sub>eff</sub>',
        r'\rho': '&rho;',
        r'10^{-14}': '10<sup>&minus;14</sup>',
        r'\text{GWd/tU}': 'GWd/tU',
        r'T_\text{sat}(P) - T_\text{water}': '<i>T</i><sub>sat</sub>(<i>P</i>) &minus; <i>T</i><sub>water</sub>',
        r'T_\text{sat} > T_\text{water}': '<i>T</i><sub>sat</sub> &gt; <i>T</i><sub>water</sub>',
        r'T_\text{sat}': '<i>T</i><sub>sat</sub>',
        r'\Delta T \approx 25\text{–}35\text{ °C}': '&Delta;<i>T</i> &approx; 25–35 °C',
        r'\eta_\text{Carnot} = 1 - T_\text{cold} / T_\text{hot}': '&eta;<sub>Carnot</sub> = 1 &minus; <i>T</i><sub>cold</sub> / <i>T</i><sub>hot</sub>',
        r'P_\text{loss} = I^2 R': '<i>P</i><sub>loss</sub> = <i>I</i><sup>2</sup><i>R</i>',
        r'I = P / V': '<i>I</i> = <i>P</i> / <i>V</i>',
        r't_{1/2} = 9.14\text{ h}': '<i>t</i><sub>1/2</sub> = 9.14 h',
        r'2 \times (\text{delivery\%} - 100) / 150': '2 &times; (delivery% &minus; 100) / 150',
    }

    def replace_inline(match: re.Match) -> str:
        inner = match.group(1)
        if inner in replacements:
            return replacements[inner]
        s = inner
        s = re.sub(r'\\text\{([^}]*)\}', r'\1', s)
        s = s.replace(r'\times', '&times;').replace(r'\approx', '&approx;')
        s = s.replace(r'\Delta', '&Delta;').replace(r'\eta', '&eta;')
        s = s.replace(r'\%', '%')
        return f'<span class="math-inline">{s}</span>'

    text = re.sub(r'(?<!\$)\$(?!\$)([^\$\n]+?)(?<!\$)\$(?!\$)', replace_inline, text)
    return text


def rewrite_image_urls(html: str) -> str:
    """Convert relative image src paths to absolute file:/// URLs."""
    def repl(match: re.Match) -> str:
        src = match.group(1)
        if src.startswith(("http://", "https://", "file://", "data:")):
            return match.group(0)
        abs_path = (BASE_DIR / src).resolve()
        return f'src="{abs_path.as_uri()}"'
    return re.sub(r'src="([^"]+)"', repl, html)


def wrap_figures(html: str) -> str:
    """Wrap image + immediate italic caption (same paragraph or next paragraph) in a figure block."""
    same_p = re.compile(
        r'<p><img([^>]+)>\s*(?:<br\s*/?>)?\s*<em>(.*?)</em></p>',
        flags=re.S
    )
    html = same_p.sub(
        r'<figure class="manual-figure"><img\1><figcaption>\2</figcaption></figure>',
        html
    )
    sep_p = re.compile(
        r'<p><img([^>]+)></p>\s*<p><em>(.*?)</em></p>',
        flags=re.S
    )
    html = sep_p.sub(
        r'<figure class="manual-figure"><img\1><figcaption>\2</figcaption></figure>',
        html
    )
    html = re.sub(
        r'<p><img([^>]+)></p>',
        r'<figure class="manual-figure"><img\1></figure>',
        html
    )
    return html


def normalize_markdown_lists(md_text: str) -> str:
    """Ensure a blank line exists before lists that directly follow a prose line."""
    lines = md_text.splitlines()
    out = []
    for i, line in enumerate(lines):
        if i > 0:
            prev = lines[i - 1].strip()
            curr = line.lstrip()
            is_list_item = bool(re.match(r'^(\d+\.\s+|[-*]\s+)', curr))
            prev_is_list = bool(re.match(r'^(\d+\.\s+|[-*]\s+)', prev))
            if is_list_item and prev and not prev_is_list and not prev.startswith('>') and not prev.startswith('#'):
                out.append("")
        out.append(line)
    return "\n".join(out)


def main() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    md_text = normalize_markdown_lists(md_text)
    md_text = convert_latex_to_html(md_text)

    def slugify_gfm(value: str, separator: str) -> str:
        value = value.lower()
        value = re.sub(r'<[^>]+>', '', value)
        value = re.sub(r'[^\w\s-]', '', value)
        value = re.sub(r'\s+', separator, value.strip())
        return value

    md = markdown.Markdown(
        extensions=[
            "tables",
            "fenced_code",
            "sane_lists",
            "toc",
        ],
        extension_configs={
            "toc": {
                "slugify": slugify_gfm,
                "permalink": False,
            }
        },
        output_format="html5",
    )
    body_html = md.convert(md_text)
    body_html = rewrite_image_urls(body_html)
    body_html = wrap_figures(body_html)

    body_html = re.sub(
        r'(<h2 id="table-of-contents">Table of Contents</h2>\s*<ol>.*?</ol>)',
        r'<nav class="toc-box">\1</nav>',
        body_html,
        count=1,
        flags=re.S,
    )

    body_html = re.sub(
        r'(<h2 id="\d+-[^"]*">)',
        r'<div class="chapter-break"></div>\1',
        body_html,
    )

    body_html = re.sub(
        r'(<h1 id="[^"]*">.*?</h1>\s*<blockquote>.*?</blockquote>)',
        r'<header class="cover-banner">\1</header>',
        body_html,
        count=1,
        flags=re.S,
    )

    errata_uri = (BASE_DIR / "NUCLEARES_Manual_Errata.md").resolve().as_uri()
    body_html = body_html.replace('href="NUCLEARES_Manual_Errata.md"', f'href="{errata_uri}"')

    css = r"""
    @page {
        size: A4 portrait;
        margin: 15mm 13mm 16mm 13mm;
        @top-left {
            content: "NUCLEARES — Engineering Guide & Operator's Manual";
            font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
            font-size: 7.5pt;
            color: #64748b;
            border-bottom: 0.5pt solid #cbd5e1;
            padding-bottom: 3pt;
            margin-bottom: 6pt;
        }
        @top-right {
            content: "V 2.2.26.229";
            font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
            font-size: 7.5pt;
            font-weight: 600;
            color: #0f766e;
            border-bottom: 0.5pt solid #cbd5e1;
            padding-bottom: 3pt;
            margin-bottom: 6pt;
        }
        @bottom-left {
            content: "Verified through Dec 2026";
            font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
            font-size: 7.5pt;
            color: #94a3b8;
            border-top: 0.5pt solid #cbd5e1;
            padding-top: 3pt;
        }
        @bottom-right {
            content: "Page " counter(page) " of " counter(pages);
            font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
            font-size: 7.5pt;
            font-weight: 600;
            color: #475569;
            border-top: 0.5pt solid #cbd5e1;
            padding-top: 3pt;
        }
    }

    @page :first {
        margin-top: 12mm;
        @top-left { content: none; border: none; }
        @top-right { content: none; border: none; }
    }

    * {
        box-sizing: border-box;
    }

    body {
        font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
        font-size: 8.6pt;
        line-height: 1.40;
        color: #1e293b;
        margin: 0;
        padding: 0;
    }

    .cover-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 60%, #0f766e 100%);
        color: #f8fafc;
        padding: 18pt 20pt 14pt 20pt;
        border-radius: 6pt;
        margin-bottom: 14pt;
    }

    .cover-banner h1 {
        font-size: 19pt;
        line-height: 1.2;
        font-weight: 700;
        margin: 0 0 10pt 0;
        color: #ffffff;
        letter-spacing: -0.01em;
    }

    .cover-banner blockquote {
        background: rgba(255, 255, 255, 0.10);
        border-left: 3pt solid #38bdf8;
        color: #e2e8f0;
        margin: 0;
        padding: 8pt 12pt;
        border-radius: 0 4pt 4pt 0;
        font-size: 8.4pt;
    }

    .cover-banner blockquote a {
        color: #7dd3fc;
        text-decoration: underline;
    }

    .cover-banner blockquote strong {
        color: #ffffff;
    }

    .toc-box {
        background: #f8fafc;
        border: 0.75pt solid #cbd5e1;
        border-left: 3pt solid #0f766e;
        border-radius: 4pt;
        padding: 10pt 14pt 8pt 14pt;
        margin: 10pt 0 14pt 0;
        break-inside: avoid;
    }

    .toc-box h2 {
        margin: 0 0 6pt 0;
        padding: 0 0 4pt 0;
        font-size: 11.5pt;
        color: #0f172a;
        border-bottom: 0.75pt solid #e2e8f0;
    }

    .toc-box ol {
        margin: 0;
        padding-left: 16pt;
        columns: 1;
    }

    .toc-box li {
        margin: 2.2pt 0;
        font-size: 8.6pt;
    }

    .toc-box a {
        color: #0f4c81;
        text-decoration: none;
    }

    .chapter-break {
        height: 12pt;
    }

    h2 {
        font-size: 13.5pt;
        line-height: 1.25;
        font-weight: 700;
        color: #0f172a;
        margin: 0 0 8pt 0;
        padding: 4pt 0 4pt 9pt;
        border-left: 4pt solid #0f766e;
        border-bottom: 1pt solid #cbd5e1;
        background: #f1f5f9;
        border-radius: 0 3pt 0 0;
        break-after: avoid;
        page-break-after: avoid;
    }

    h3 {
        font-size: 10.6pt;
        font-weight: 700;
        color: #0f4c81;
        margin: 11pt 0 4pt 0;
        padding-bottom: 1.5pt;
        border-bottom: 0.5pt solid #e2e8f0;
        break-after: avoid;
        page-break-after: avoid;
    }

    h4 {
        font-size: 9.2pt;
        font-weight: 700;
        color: #334155;
        margin: 8pt 0 3pt 0;
        break-after: avoid;
        page-break-after: avoid;
    }

    p {
        margin: 0 0 5pt 0;
        orphans: 3;
        widows: 3;
    }

    ul, ol {
        margin: 2pt 0 6pt 0;
        padding-left: 16pt;
    }

    li {
        margin: 1.8pt 0;
    }

    li > ul, li > ol {
        margin-top: 1.5pt;
        margin-bottom: 2pt;
    }

    hr {
        border: none;
        border-top: 0.75pt solid #e2e8f0;
        margin: 10pt 0;
    }

    code {
        font-family: "Cascadia Code", "Consolas", "Courier New", monospace;
        font-size: 7.7pt;
        background: #f1f5f9;
        color: #0f172a;
        padding: 0.6pt 2.6pt;
        border-radius: 2.5pt;
        border: 0.4pt solid #e2e8f0;
    }

    pre {
        background: #0f172a;
        color: #e2e8f0;
        padding: 7pt 9pt;
        border-radius: 4pt;
        font-size: 7.5pt;
        line-height: 1.38;
        overflow-x: hidden;
        white-space: pre-wrap;
        break-inside: avoid;
    }

    pre code {
        background: none;
        border: none;
        color: inherit;
        padding: 0;
    }

    blockquote {
        background: #f0f9ff;
        border-left: 3pt solid #0284c7;
        margin: 7pt 0 8pt 0;
        padding: 6pt 10pt;
        border-radius: 0 4pt 4pt 0;
        font-size: 8.3pt;
        color: #1e293b;
        break-inside: avoid;
    }

    blockquote p:last-child,
    blockquote ul:last-child {
        margin-bottom: 0;
    }

    blockquote .manual-figure {
        margin: 5pt 0 3pt 0;
        background: #ffffff;
        border: 0.5pt solid #bae6fd;
    }

    table {
        width: 100%;
        border-collapse: collapse;
        margin: 6pt 0 9pt 0;
        font-size: 7.8pt;
        line-height: 1.32;
    }

    thead {
        display: table-header-group;
    }

    tr {
        break-inside: avoid;
        page-break-inside: avoid;
    }

    th {
        background: #0f172a;
        color: #f8fafc;
        font-weight: 600;
        text-align: left;
        padding: 4.5pt 6pt;
        border: 0.5pt solid #0f172a;
        vertical-align: bottom;
    }

    td {
        padding: 3.8pt 6pt;
        border: 0.5pt solid #cbd5e1;
        vertical-align: top;
    }

    tbody tr:nth-child(even) td {
        background: #f8fafc;
    }

    img {
        max-width: 100%;
        max-height: 225pt;
        width: auto;
        height: auto;
        display: block;
        margin: 0 auto;
        object-fit: contain;
        border-radius: 2pt;
    }

    .manual-figure {
        margin: 6pt 0 7pt 0;
        padding: 4pt;
        background: #f8fafc;
        border: 0.6pt solid #cbd5e1;
        border-radius: 4pt;
        text-align: center;
        overflow: hidden;
        break-inside: avoid;
        page-break-inside: avoid;
    }

    .manual-figure img {
        max-width: 100%;
        max-height: 225pt;
        width: auto;
        height: auto;
        display: block;
        margin: 0 auto;
        object-fit: contain;
        border-radius: 2pt;
    }

    .manual-figure figcaption {
        margin-top: 4pt;
        font-size: 7.5pt;
        line-height: 1.3;
        color: #475569;
        font-style: italic;
        text-align: left;
    }

    .math-display {
        margin: 8pt 0;
        padding: 8pt 12pt;
        background: #f8fafc;
        border: 0.6pt solid #cbd5e1;
        border-radius: 4pt;
        text-align: center;
        font-family: "Cambria Math", "Georgia", "Times New Roman", serif;
        font-size: 11pt;
        color: #0f172a;
        break-inside: avoid;
    }

    .arrow-stack {
        display: inline-flex;
        flex-direction: column;
        align-items: center;
        vertical-align: middle;
        line-height: 1;
        margin: 0 3pt;
    }

    .arrow-top {
        font-size: 7pt;
        color: #334155;
        margin-bottom: 1pt;
    }

    .arrow-sym {
        font-size: 10pt;
        letter-spacing: -0.05em;
    }

    a {
        color: #0369a1;
        text-decoration: none;
    }
    """

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>NUCLEARES — Nuclear Power Engineering Guide &amp; Operator's Manual</title>
<style>{css}</style>
</head>
<body>
{body_html}
</body>
</html>
"""

    browser = next((p for p in CHROME_PATHS if pathlib.Path(p).exists()), None)
    if not browser:
        raise RuntimeError("No Chromium browser (Chrome/Edge) found.")

    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = pathlib.Path(tmpdir) / "NUCLEARES_Compact_Manual.html"
        html_path.write_text(full_html, encoding="utf-8")

        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--allow-file-access-from-files",
            "--no-pdf-header-footer",
            "--run-all-compositor-stages-before-draw",
            f"--print-to-pdf={PDF_PATH}",
            html_path.as_uri(),
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode != 0:
            print("STDERR:", result.stderr)
            raise RuntimeError(f"Browser exited with code {result.returncode}")

    print(f"Generated PDF: {PDF_PATH} ({PDF_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
