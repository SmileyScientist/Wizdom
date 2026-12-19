"""Browser adapter; all gameplay rules live in engine.py."""
import json
from js import document, window
from pyodide.ffi import create_proxy
from engine import Run, SKILLS, IMPLEMENTED, unlocked
from chapters.prioritization import SCENES, TITLE

ROOT = document.getElementById('game')
KEY = 'wizdom.progress.v1'
try:
    saved = json.loads(window.localStorage.getItem(KEY) or '[]')
    mastered = set(x for x in saved if isinstance(x, str) and x in IMPLEMENTED) if isinstance(saved, list) else set()
except Exception:
    mastered = set()
run = Run()
feedback = ''
phase = 'hall'
notice = ''

def render():
    if phase == 'hall':
        doors = ''
        for skill, name in [('prioritization', TITLE), ('time_estimation', 'Time Estimation'), ('time_management', 'Time Management')]:
            available = unlocked(skill, mastered)
            status = 'Mastered · replay anytime' if skill in mastered else 'Ready to explore' if skill in IMPLEMENTED and available else 'Coming later' if available else 'Requires prioritization and time estimation'
            action = '<button data-action="start">Enter the door</button>' if skill in IMPLEMENTED and available else ''
            doors += f'<article class="door"><h3>{name}</h3><p>{status}</p>{action}</article>'
        ROOT.innerHTML = f'<h2>The Hall of Doors</h2><p>Welcome, hidden one. You are a wizard living among mortals. Your guardian angel has revealed a hall where every door holds a practical spell.</p><div class="doors">{doors}</div><p>{notice}</p>'
    elif phase == 'question':
        i = len(run.answers)
        title, prompt, options = SCENES[i]
        buttons = ''.join(f'<button data-action="choice" data-choice="{j}">{option[0]}</button>' for j, option in enumerate(options))
        ROOT.innerHTML = f'<p>Trial {i+1} of {len(SCENES)}</p><h2>{title}</h2><p>{prompt}</p><div class="choices">{buttons}</div><button class="secondary" data-action="hall">Return to hall</button>'
    elif phase == 'feedback':
        ROOT.innerHTML = f'<h2>Your guardian’s guidance</h2><p>{feedback}</p><button data-action="next">Continue</button>'
    else:
        result = 'Spell mastered!' if run.mastered else 'Keep practicing'
        ROOT.innerHTML = f'<h2>{result}</h2><p>Score: {run.score} / {2*len(SCENES)}</p><p>Prioritize meaningful commitments, distinguish urgency from importance, protect your health, and communicate boundaries.</p><p>{notice}</p><button data-action="start">Practice again</button> <button class="secondary" data-action="hall">Return to hall</button>'
    heading = ROOT.querySelector('h2')
    if heading:
        heading.setAttribute('tabindex', '-1')
        heading.focus()

def handle(event):
    global run, phase, feedback, notice
    button = event.target.closest('button[data-action]')
    if not button:
        return
    action = button.getAttribute('data-action')
    if action == 'start' and phase in ('hall', 'result'):
        run = Run(); phase = 'question'
    elif action == 'choice' and phase == 'question':
        feedback = run.choose(int(button.getAttribute('data-choice'))); phase = 'feedback'
    elif action == 'next' and phase == 'feedback':
        phase = 'result' if run.finished else 'question'
        if run.mastered:
            mastered.add('prioritization')
            try:
                window.localStorage.setItem(KEY, json.dumps(sorted(mastered)))
            except Exception:
                notice = 'Progress is available for this session only; browser storage is unavailable.'
    elif action == 'hall':
        phase = 'hall'
    else:
        return
    render()

# Retain the proxy for the lifetime of the page; delegate clicks to the stable root.
click_proxy = create_proxy(handle)
ROOT.addEventListener('click', click_proxy)
render()
