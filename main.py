"""Browser interface for the interactive day."""
import json
from js import document, window
from pyodide.ffi import create_proxy
from chapters.day import Day, ACTIONS

ROOT = document.getElementById("game")
KEY = "wizdom.progress.v2"
try:
    mastered = bool(json.loads(window.localStorage.getItem(KEY) or "false"))
except Exception:
    mastered = False
day = Day()
phase = "hall"

# SVG room is original vector artwork, with HTML buttons layered over objects.
ROOM = """<svg viewBox="0 0 800 480" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<defs><linearGradient id="wall" x2="0" y2="1"><stop stop-color="#393054"/><stop offset="1" stop-color="#211d38"/></linearGradient><linearGradient id="floor" x2="0" y2="1"><stop stop-color="#765044"/><stop offset="1" stop-color="#392c39"/></linearGradient><radialGradient id="light"><stop stop-color="#ffd78a" stop-opacity=".35"/><stop offset="1" stop-color="#ffd78a" stop-opacity="0"/></radialGradient></defs>
<rect width="800" height="480" fill="#15172a"/><path d="M25 20H775V300H25Z" fill="url(#wall)" stroke="#75658e" stroke-width="4"/><path d="M25 300H775L800 480H0Z" fill="url(#floor)"/>
<g stroke="#b28a70" opacity=".3" fill="none"><path d="M0 350H800M0 410H800M160 300L100 480M320 300L300 480M480 300L500 480M640 300L700 480"/></g>
<rect x="315" y="35" width="170" height="165" rx="80" fill="#171b33" stroke="#a78d72" stroke-width="9"/><path d="M327 130Q375 82 408 127T473 113V187H327Z" fill="#657c82"/><circle cx="432" cy="79" r="24" fill="#f8d08a"/><path d="M400 40V194M321 119H479" stroke="#a78d72" stroke-width="5"/>
<ellipse cx="400" cy="290" rx="240" ry="220" fill="url(#light)"/>
<g stroke="#241d35" stroke-width="5"><rect x="48" y="207" width="207" height="116" rx="12" fill="#795d9b"/><rect x="48" y="196" width="65" height="124" rx="12" fill="#a99acb"/><rect x="60" y="211" width="55" height="44" rx="10" fill="#eee0d1"/><path d="M122 208H246V305H122Z" fill="#536d89"/><path d="M57 322V343M246 322V343" stroke="#b68a69" stroke-width="9"/>
<rect x="540" y="225" width="205" height="24" rx="5" fill="#bd9269"/><path d="M555 248V338M730 248V338" stroke="#9e775b" stroke-width="14"/><path d="M568 219L606 203L642 219L606 232Z" fill="#f2dcb2"/><path d="M606 203V232" stroke="#9e775b" stroke-width="2"/><rect x="671" y="185" width="16" height="39" fill="#e4b979"/><path d="M679 183Q662 165 679 149Q696 165 679 183" fill="#ffd38a" stroke="none"/>
<rect x="66" y="52" width="150" height="104" rx="8" fill="#765044"/><path d="M66 104H216" stroke="#c79c75"/><path d="M84 99V66H104V99M111 99V60H134V99M141 99V72H159V99M168 99V64H192V99" stroke="#b7a5d6" stroke-width="9"/>
<rect x="570" y="45" width="132" height="120" rx="8" fill="#674b57"/><path d="M636 52V160" stroke="#b18a75"/><circle cx="620" cy="108" r="5" fill="#efcb84"/><circle cx="652" cy="108" r="5" fill="#efcb84"/>
<ellipse cx="390" cy="386" rx="150" ry="55" fill="#68517c" stroke="#a98fc4"/><ellipse cx="390" cy="386" rx="120" ry="40" fill="none" stroke="#a98fc4" stroke-width="2"/>
<ellipse cx="322" cy="260" rx="58" ry="20" fill="#bd9269"/><path d="M285 270V320M359 270V320" stroke="#9e775b" stroke-width="9"/><ellipse cx="322" cy="255" rx="25" ry="9" fill="#f5e3b6"/><circle cx="322" cy="251" r="10" fill="#dc9d54"/>
<path d="M442 267L469 230L496 267L469 296Z" fill="#8bd9e2" stroke="#d6f5f5"/><path d="M451 300H487L500 316H438Z" fill="#b28a70"/>
</g><g fill="#ffe6a5"><circle cx="268" cy="89" r="3"/><circle cx="517" cy="114" r="3"/><circle cx="286" cy="175" r="2"/></g>
</svg>"""

OBJECTS = [
 ("rest", "Bed", "🛏", 19, 61), ("breakfast", "Breakfast", "🍞", 40, 58),
 ("work", "Spell desk", "📖", 81, 59), ("scroll", "Crystal", "🔮", 59, 60),
 ("chore", "Cupboard", "🧹", 80, 24), ("walk", "Outside", "🌿", 50, 23),
 ("friend", "Visit friend", "🤝", 20, 85), ("message", "Send note", "✉", 79, 85)
]

def meter(label, value, color):
    return f'<div class="meter"><span>{label} <b>{value}/10</b></span><div class="track"><i style="width:{value*10}%;background:{color}"></i></div></div>'

def render():
    if phase == "hall":
        ROOT.innerHTML = f'<section class="hall"><div class="sigil">✧</div><h2>Hall of Doors</h2><p class="whisper">Your guardian awaits.</p><button class="portal" data-action="start"><span>✦</span>Little Big Choices<small>{"Mastered · play again" if mastered else "Enter your first adventure"}</small></button><div class="locked">🔒 Time Estimation &nbsp; · &nbsp; 🔒 Time Management</div></section>'
    elif phase == "day":
        objects = ""
        for key, label, icon, x, y in OBJECTS:
            disabled = "" if day.available(key) else "disabled"
            cost = ACTIONS[key][1] * 30
            objects += f'<button class="object" style="left:{x}%;top:{y}%" data-action="{key}" {disabled}><span>{icon}</span><b>{label}</b><small>{cost}m</small></button>'
        ROOT.innerHTML = f'<div class="hud"><div class="clock">☀ {day.clock}<small>Day ends 14:00</small></div>{meter("Health",day.health,"#ed8795")}{meter("Energy",day.energy,"#83d7c6")}</div><div class="quests"><span class="{"complete" if day.delivered else ""}">{"✓" if day.delivered else "◇"} Guild spell {day.work}/2 · noon</span><span class="{"complete" if day.friend else ""}">{"✓" if day.friend else "◇"} Check on friend</span></div><div class="room">{ROOM}{objects}</div><div class="guide"><span class="angel">✧</span><p>{day.note}</p></div><div class="controls"><button data-action="hall" class="secondary">Exit</button><button data-action="finish" class="secondary">End day</button></div>'
    else:
        checks = [(day.delivered,"Guild spell delivered"),(day.friend,"Friend cared for"),(day.health>=6,"Health protected"),(day.energy>=3,"Energy preserved")]
        rows = "".join(f'<div class="result-row"><span>{"✓" if ok else "○"}</span>{label}</div>' for ok,label in checks)
        ROOT.innerHTML = f'<section class="hall"><div class="sigil">{"✦" if day.mastered else "☾"}</div><h2>{"Spell unlocked!" if day.mastered else "Day complete"}</h2><p class="whisper">{"Little Big Choices" if day.mastered else "Try a different rhythm tomorrow."}</p><div class="results">{rows}</div><button data-action="start">Play another day</button> <button data-action="hall" class="secondary">Hall of Doors</button></section>'

def handle(event):
    global day, phase, mastered
    button = event.target.closest("button[data-action]")
    if not button or button.disabled:
        return
    action = button.getAttribute("data-action")
    if action == "start":
        day = Day(); phase = "day"
    elif action == "hall":
        phase = "hall"
    elif phase == "day":
        if action == "finish":
            day.finish()
        elif day.available(action):
            day.act(action)
        if day.finished:
            phase = "result"
            if day.mastered:
                mastered = True
                try:
                    window.localStorage.setItem(KEY, "true")
                except Exception:
                    pass
    render()
    # Restore keyboard focus after rebuilding the scene.
    target = ROOT.querySelector(f'button[data-action="{action}"]:not([disabled])')
    if not target:
        target = ROOT.querySelector("button:not([disabled])")
    if target:
        target.focus()

click_proxy = create_proxy(handle)
ROOT.addEventListener("click", click_proxy)
render()
