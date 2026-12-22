"""Export the Ominull demo from a sibling checkout. Run with Python 3.10+.

Changes to the upstream revision require reviewing all outgoing browser actions.
No files from a running hub or its settings are used.
"""

import json
import re
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE.parent / "ominull"
REV = "8c9810acaac10b64d64b46b4f7cde5eba8adc0ec"
WEB = "hub/pkg/server/web/"
OUT = BASE / "docs" / "console"


def read(path):
    return subprocess.check_output(["git", "-C", str(SOURCE), "show", f"{REV}:{path}"])


def save(path, content):
    target = OUT / path
    target.parent.mkdir(exist_ok=True, parents=True)
    if isinstance(content, str):
        content = content.encode()
    target.write_bytes(content)


def replace_section(text, start, end, replacement=""):
    left = text.index(start)
    right = text.index(end, left + len(start))
    return text[:left] + replacement + text[right:]


def render_page():
    page = read(WEB + "index.html").decode()
    page = replace_section(
        page,
        "<title>",
        "</head>",
        """<title>Ominull · Interactive demo</title>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src 'none'; worker-src blob:; form-action 'none'; base-uri 'none'">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#0a1215">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="app.css">
<link rel="stylesheet" href="topology.css">
<link rel="stylesheet" href="traffic.css">
<link rel="stylesheet" href="demo.css">
""",
    )
    page = page.replace(
        "<body>",
        """<body>
<div class="demo-nav">
  <a href="../#work">← Portfolio</a>
  <strong>Ominull <span>demo</span></strong>
  <span>Synthetic fleet</span>
</div>
<noscript>Enable JavaScript to explore the synthetic fleet.</noscript>""",
    )
    page = replace_section(page, '    <a class="rail-btn"', "    <span class=\"rail-group\">Settings")
    page = replace_section(page, '      <button class="btn-avatar"', "    </header>")
    page = replace_section(page, '    <a id="connection-status"', '    <div class="strip"')
    page = page.replace('app.min.js?v={{HUB_VERSION}}', 'app.js')
    if "{{" in page or 'href="/' in page:
        raise ValueError("Unexpected live routes or unresolved placeholders in HTML")
    return page


def demo_only():
    script = read(WEB + "app.js").decode()
    version = read("VERSION").decode().strip()
    script = replace_section(
        script, "  var CFG =", "  var THEMES =",
        f'''  var HUB_VERSION = "{version}";
  var OPERATOR = "Demo visitor";
  var ROLE = "auditor";
  var IS_ADMIN = false;
  var READ_ONLY = true;

''',
    )
    script = replace_section(
        script, "  function readStore(", "  /* ----------------------------------------------------------- addressing",
        """  // Demo preferences are private to this page and reset on reload.
  var preferences = new Map();
  function readStore(k, fallback) { return preferences.has(k) ? preferences.get(k) : fallback; }
  function writeStore(k, value) { preferences.set(k, value); }

""",
    )
    script = script.replace("demo: false,", "demo: true,")
    script = script.replace('"vendor/topology-graph.js",', '"vendor/topology-graph.js", "layout-data.js",')
    script = script.replace("version: CFG.version", "version: HUB_VERSION")
    script = replace_section(
        script, "  function request(path, method, body)", "  function arrayOf(v)",
        """  function request(path, method, body) {
    return demoResponse(path, method, body);
  }

""",
    )
    # All console links are constructed here. Keep in-page actions and local exports only.
    script = script.replace(
        '        else if (k === "on") {',
        '''        else if (k === "href" && v !== "#" && !String(v).startsWith("blob:")) {
          el.hidden = true;
        }
        else if (k === "on") {''',
    )
    script = replace_section(script, '      menu.appendChild(menuItem("Timeline"', '      menu.appendChild(menuItem("Copy IP address"')
    script = replace_section(script, "  function openAccountPop()", "  function spanWords(")
    script = replace_section(
        script, "  function openInstallerSheet(", "  var BASELINE_SCOPES =",
        """  function unavailable() { toast("This action needs a connected hub.", "warn"); }
  var openInstallerSheet = unavailable;

""",
    )
    script = replace_section(script, "  function terminalPage(", "  function terminateMechanism(", "  var launchTerminalShell = unavailable, reattachTerminal = unavailable;\n")
    script = replace_section(script, "  function launchRemoteScreen(", "  function closeTerminalSession(", "  var launchRemoteScreen = unavailable;\n")
    script = script.replace('if (job.id) location.assign("/console/jobs?id=" + encodeURIComponent(job.id));', 'if (job.id) unavailable();')
    script = replace_section(script, '    items.push({ group: "Act", label: "Install an agent"', '    items.push({ group: "Act", label: "Refresh now"')
    script = replace_section(script, '    items.push({\n      group: "Theme", label: state.demo', '    return items;')
    script = replace_section(script, '    var title = navigator.onLine', '    health.setAttribute("title"', '    var title = "Synthetic fleet";\n')
    script = replace_section(script, '    var freshness = $("connection-status")', '\n  }')
    script = replace_section(
        script,
        '    var params = new URLSearchParams(window.location.search);',
        '    applyTheme(readStore(',
        '    if (location.protocol === "file:") document.querySelector(".demo-nav a").setAttribute("href", "../index.html#work");\n',
    )
    script = replace_section(script, '    var avatarBtn = $("user-avatar-btn");', '    Array.prototype.forEach.call(document.querySelectorAll(".rail-btn[data-section]")')
    script = replace_section(script, '    if (state.demo) toast(', '    /* A hidden tab')
    if re.search(r"fetch\(|WebSocket|XMLHttpRequest|EventSource|sendBeacon|serviceWorker|state\.demo\s*=|location\.(href|assign)|localStorage|sessionStorage|window\.open|type: \"password\"", script):
        raise ValueError("Unexpected live browser feature in console")
    return script


BANNER = """
.demo-nav {
  height: 44px;
  background: #0a1215;
  color: #f0f5f2;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  padding: 0 clamp(10px, 2vw, 28px);
  font: 500 14px/1.15 var(--f-sans);
  border-bottom: 1px solid #294648;
}
.demo-nav a { color: #88efd1; padding: 10px 0; text-decoration: none; }
.demo-nav a:hover { text-decoration: underline; }
.demo-nav span { color: #b2c2c5; }
.demo-nav strong { font-weight: 600; }
.app { height: calc(100% - 44px); }
@media (max-width: 410px) {
  .demo-nav { font-size: 12px; }
}
"""


def topology():
    # Keep the vendor bundle immutable. A local file cannot start a worker
    # from another file, and a blob worker inherits the page's offline CSP.
    source = read(WEB + "vendor/topology-layout.js").decode()
    save("layout-data.js", "window.OminullLayout = " + json.dumps(source) + ";\n")
    return replace_section(
        read(WEB + "topology.js").decode(), "    worker = new Worker(", "    worker.onmessage",
        """    const url = URL.createObjectURL(new Blob([window.OminullLayout], {type: "text/javascript"}));
    worker = new Worker(url);
    URL.revokeObjectURL(url);
""",
    )


def main():
    page = render_page()
    javascript = demo_only()
    for path in ["LICENSE", "NOTICE"]:
        save(path + ".txt", read(path))
    for path in [
        "icon.svg", "app.css", "topology.css", "traffic.css", "traffic.js",
        "topology-model.js", "vendor/topology-graph.js",
        "fonts/LICENSE.txt", "fonts/plex-sans-var.woff2",
        "fonts/plex-cond-500.woff2", "fonts/plex-cond-600.woff2",
        "fonts/plex-mono-400.woff2", "fonts/plex-mono-500.woff2", "fonts/plex-mono-600.woff2",
        "vendor/LICENSE.cose-base.txt", "vendor/LICENSE.cytoscape-fcose.txt",
        "vendor/LICENSE.cytoscape.txt", "vendor/LICENSE.layout-base.txt",
    ]:
        save(path, read(WEB + path))
    save("index.html", page)
    save("app.js", javascript)
    save("topology.js", topology())
    save("demo.css", BANNER.lstrip())


if __name__ == "__main__":
    main()
