"""Builds assets/skills.svg: skills as labelled bricks, one row per area (python3 scripts/make-skills.py)."""
rows = [
    ("AI / ML",   "#ff7a1a", ["PyTorch", "ONNX", "RAG", "Gemini API", "Gradio"]),
    ("Languages", "#ffb066", ["Python", "Java", "C++", "JavaScript", "TypeScript"]),
    ("Backend",   "#2f9bff", ["Node.js", "Express", "FastAPI", "Flask", "Spring Boot"]),
    ("Frontend",  "#7cc4ff", ["React", "Next.js", "Tailwind CSS"]),
    ("Data/Tools", "#aeb8ca", ["PostgreSQL", "MySQL", "SQLite", "Git", "Figma"]),
]
W, left, top = 800, 150, 30
bh, step, stud, adv, gap = 38, 60, 20, 11.4, 5      # stud = brick width unit
H = top + step * len(rows) + 4
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Skills">',
'''<style>
text{font-family:"Courier New","Liberation Mono",monospace;font-weight:700}
</style>''',
f'<rect width="{W}" height="{H}" rx="12" fill="#161a23"/>']
for r, (label, col, names) in enumerate(rows):
    y = top + r * step
    o.append(f'<text x="28" y="{y+25}" font-size="17" fill="#9aa3b5">{label}</text>')
    x = left
    for n in names:
        tw = len(n) * adv
        n_studs = -(-int(tw + 22) // stud)
        w = n_studs * stud
        studs = ''.join(f'<rect x="{x+s*stud+4}" y="{y-5}" width="12" height="6" rx="1.5" fill="{col}"/><rect x="{x+s*stud+4}" y="{y-2}" width="12" height="2" fill="#000" opacity=".18"/>' for s in range(n_studs))
        o.append(f'<g>{studs}<rect x="{x}" y="{y}" width="{w}" height="{bh}" rx="3" fill="{col}"/>'
                 f'<rect x="{x}" y="{y+bh-5}" width="{w}" height="5" rx="2.5" fill="#000" opacity=".2"/>'
                 f'<text x="{x+w/2}" y="{y+23}" font-size="19" text-anchor="middle" textLength="{tw:.1f}" fill="#161a23">{n}</text></g>')
        x += w + gap
    assert x < W - 20, label
o.append('</svg>')
open('assets/skills.svg', 'w').write('\n'.join(o))
