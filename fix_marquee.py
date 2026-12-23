p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()
old = "<span class=\"marquee-item\"><span class=\"marquee-circle\"></span>Atendimento Rápido</span>"
new_block = "Atendimento Rápido <span class=\"marquee-circle\"></span>"
# Simpler: replace each occurrence of "<span class=\"marquee-item\"><span class=\"marquee-circle\"></span>" + text + "</span>"
replacements = [
    ("Atendimento Rápido", "Atendimento Rápido "),
    ("Orçamento Grátis", "Orçamento Grátis "),
    ("Emergência 24h", "Emergência 24h "),
    ("Instalação Residencial", "Instalação Residencial "),
    ("Instalação Industrial", "Instalação Industrial "),
    ("Projetos Elétricos", "Projetos Elétricos "),
]
for text in ["Atendimento Rápido", "Orçamento Grátis", "Emergência 24h", "Instalação Residencial", "Instalação Industrial", "Projetos Elétricos"]:
    cnt = h.count("<span class=\"marquee-item\"><span class=\"marquee-circle\"></span>" + text + "</span>")
    if cnt == 0:
        continue
    new_block_text = f"<span class=\"marquee-item\">{text} <span class=\"marquee-circle\"></span></span>"
    # Replace all occurrences of the full span pattern for this text
    h = h.replace(f"<span class=\"marquee-item\"><span class=\"marquee-circle\"></span>{text}</span>", new_block_text)
open(p, "w", encoding="utf-8").write(h)
print("done")
