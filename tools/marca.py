import argparse
import hashlib
import json
import struct
from pathlib import Path
import pymupdf as f

parser = argparse.ArgumentParser(
    description="Gera o manual e as imagens da identidade escolhida."
)
parser.add_argument("marca", choices=("elitro", "nexo"))
slug = parser.parse_args().marca
current = slug == "elitro"
name_brand, version = ("Élitro", "2.0.0") if current else ("Nexo", "1.0.0")
D = f.open()
ink = "#10152B"
blue = "#4934EC"
mint = "#008779"
light = "#C0BAFF"
sea = "#56EDD0"
paper = "#F5F5F9"
white = "#FFFFFF"
gray = "#565D74"


def rgb(h):
    return tuple(bytes.fromhex(h[1:])[i] / 255 for i in range(3))


def box(x, y, w, h, c, r=0):
    p.draw_rect((x, y, x + w, y + h), color=None, fill=rgb(c), radius=r or None)


def tx(x, y, t, s=16, c=ink, b=0):
    p.insert_text(
        (x, y),
        t,
        fontsize=s,
        color=rgb(c),
        fontname="F" + str(b),
        fontfile="C:/Windows/Fonts/" + ["segoeui", "seguisb", "segoeuib"][b] + ".ttf",
    )


def page(c=paper):
    global p
    p = D.new_page(width=1080, height=675)
    box(0, 0, 1080, 675, c)


def art(x, y, w, W, H, paths):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{paths}</svg>'
    a = f.open(stream=svg.encode(), filetype="svg")
    q = f.open(stream=a.convert_to_pdf(), filetype="pdf")
    p.show_pdf_page(f.Rect(x, y, x + w, y + w * H / W), q, 0)


def path(d, c):
    return f'<path fill="{c}" fill-rule="evenodd" d="{d}"/>'


def letters(c, ui):
    ds = [
        "M0 70L22 10Q24 5 30 5H37Q42 5 44 10L66 70H51L46 55H20L15 70ZM24 43H42L33 17Z"
    ]
    pp = "M0 88V21H13V27C24 13 51 19 51 45C51 70 28 79 14 65V88ZM14 46C14 64 37 64 37 46C37 27 14 27 14 46Z"
    ds += [
        pp,
        pp,
        "M0 70V21H13V27Q26 12 41 27C51 14 77 17 77 39V70H63V42C63 28 46 28 46 42V70H32V42C32 28 14 28 14 42V70Z",
        "M0 70V21H14V70ZM0 5Q0 2 3 2H11Q14 2 14 5V12Q14 15 11 15H3Q0 15 0 12Z",
        "M7 8H21V21H34V33H21V52Q21 61 34 58V70Q7 75 7 54V33H0V21H7Z",
        "M49 50H14C15 61 29 64 38 55L47 62C32 80 0 72 0 46C0 12 53 8 49 50ZM14 41H36C35 28 16 28 14 41Z",
    ]
    if ui:
        ds += ["M0 5H14V44C14 64 42 64 42 44V5H56V45C56 81 0 81 0 45Z", "M0 5H14V70H0Z"]
    return "".join(
        f'<g transform="translate({o} 0)">' + path(d, c) + "</g>"
        for o, d in zip([0, 72, 130, 189, 276, 296, 332, 391, 457], ds)
    )


def symbol(a, b):
    if current:
        return path(
            "M45 28C23 28 12 39 12 58Q12 90 45 95V78L30 63V51L45 64ZM55 28C77 28 88 39 88 58Q88 90 55 95V78L70 63V51L55 64Z",
            a,
        ) + path("M24 24L16 6Q33 6 41 14Q50 11 59 14Q67 6 84 6L76 24Q50 16 24 24Z", b)
    return (
        path("M6 88V35Q6 6 35 6H62L44 24H35Q24 24 24 35V70Z", a)
        + path("M94 12V65Q94 94 65 94H38L56 76H65Q76 76 76 65V30Z", a)
        + path("M10 94L32 72V47L73 6H90L68 28V53L27 94Z", b)
    )


def word(x, y, w, c=ink, ui=False):
    art(x, y, w, 471 if ui else 382, 90, letters(c, ui))


def mark(x, y, w, a=blue, b=mint):
    art(x, y, w, 100, 100, symbol(a, b))


public = Path(__file__).resolve().parents[1] / "build"
batch = public / slug / version
brand = batch / "web"
brand.mkdir(exist_ok=True, parents=True)
D.set_metadata(
    dict(title=f"Appmite | Manual de identidade visual {name_brand}", author="Appmite")
)


def lock(x, y, h, a=blue, b=mint, c=ink, ui=False):
    mark(x, y, h, a, b)
    word(x + 1.18 * h, y + 0.196 * h, h * (3.768 if ui else 3.056), c, ui)


rev = (light, sea, white)
page(ink)
lock(183, 245, 169, *rev)
tx(55, 58, "APPMITE     /     IDENTIDADE VISUAL", 14, white, 1)
tx(862, 58, f"VERSÃO     {version[:-2]}     /     2026", 13, light, 1)
tx(55, 622, name_brand, 24, white, 1)
tx(795, 621, "Manual de identidade visual", 16, light)


def save():
    D.subset_fonts()
    D.save(public / f"manual-{slug}.pdf", garbage=4, deflate=True)


def head(n, t, dark=False):
    page(ink if dark else paper)
    a = white if dark else ink
    b = light if dark else blue
    tx(54, 48, f"APPMITE     /     {name_brand.upper()}", 14, b, 2)
    tx(972, 48, "0" + str(n) + "   /   08", 14, b, 1)
    tx(52, 122, t, 46, a, 2)


def lines(x, y, v, s=18, c=gray):
    for i, line in enumerate(v.split("|")):
        tx(x, y + i * s * 1.46, line, s, c)


def note(x, y, t, v):
    tx(x, y, t, 21, ink, 2)
    lines(x, y + 35, v)


head(2, "Uma árvore entre as asas" if current else "Três peças, um nexo")
box(54, 165, 472, 454, white)
for i in range(11):
    for j in range(11):
        box(110 + i * 36, 212 + j * 36, 2, 2, "#C7C9D6")
mark(111, 213, 360)
note(
    576,
    205,
    "01    As asas" if current else "01    A estrutura",
    "As duas asas espelhadas formam o corpo|do besouro. A curva superior acompanha|a base das antenas."
    if current
    else "Dois cantos opostos delimitam o espaço|de uma interface. Uma rotação de 180°|leva um canto ao outro.",
)
note(
    576,
    362,
    "02    A árvore de navegação" if current else "02    A conexão",
    "O espaço entre as asas desenha um Y.|O tronco se divide em dois caminhos, como|os ramos de um menu de navegação."
    if current
    else "A faixa atravessa o centro e se alarga|entre os painéis. O mesmo eixo conecta|as duas extremidades do símbolo.",
)
note(
    576,
    519,
    "03    A assinatura do desenho",
    "Em uma grade de 100 unidades, mantenha|o vão central de 10 e a simetria no eixo 50."
    if current
    else "Na grade de 100 unidades, reserve 6 em|cada borda. Preserve os dois canais vazios.",
)
head(3, "Assinaturas e proporções")
box(54, 164, 596, 241, white)
lock(115, 227, 111)
box(666, 164, 360, 241, white)
mark(791, 198, 110)
word(741, 323, 210)
tx(74, 193, "HORIZONTAL", 12, gray, 2)
tx(686, 193, "VERTICAL", 12, gray, 2)
box(54, 421, 596, 196, ink)
lock(119, 471, 94, *rev, True)
tx(74, 450, "ECOSSISTEMA", 12, light, 2)
lines(
    678,
    452,
    "H é o lado da caixa do símbolo.|Na horizontal, o nome mede 3,06 H|e começa a 0,18 H da caixa.|Na vertical, centralize o nome com|largura de 1,91 H e intervalo de 0,14 H.|Use AppmiteUI para o ecossistema.",
    17,
)
head(4, "Cor e reprodução")
for i, (c, t, fg) in enumerate(
    [
        (blue, "Íris", white),
        (mint, "Jade", white),
        (ink, "Noite", white),
        (light, "Lavanda", ink),
        (sea, "Menta", ink),
        (paper, "Névoa", ink),
    ]
):
    x = 54 + 162 * i
    box(x, 162, 162, 118, c if i != 5 else white)
    if i == 5:
        box(x + 3, 165, 156, 112, c)
    tx(x + 16, 201, t, 20, fg, 1)
    tx(x + 16, 254, c, 16, fg)
for i, (bg, a, b, c, t) in enumerate(
    [
        (white, blue, mint, ink, "Positiva"),
        (ink, *rev, "Negativa"),
        (white, "#000000", "#000000", "#000000", "Preto"),
        ("#000000", white, white, white, "Branco"),
        (white, "#303030", "#777777", "#202020", "Cinza"),
        (ink, white, white, white, "Uma tinta sobre azul"),
    ]
):
    x = 54 + i % 3 * 328
    y = 300 + 148 * (i // 3)
    box(x, y, 316, 136, bg)
    lock(x + 35, y + 22, 58, a, b, c)
    tx(x + 17, y + 116, t, 14, c)
lines(
    54,
    625,
    "Cinza em fundo branco     /     asas #303030     +     antenas #777777     +     nome #202020"
    if current
    else "Cinza em fundo branco     /     cantos #303030     +     faixa #777777     +     nome #202020",
    16,
)
head(5, "Tipografia e linguagem", True)
word(56, 188, 488, white)
tx(58, 366, "DESENHO EXCLUSIVO DA ASSINATURA", 14, sea, 2)
lines(
    58,
    406,
    "O ponto quadrado do i contrasta com as|curvas das asas. Os dois p repetem o mesmo|módulo. Preserve o desenho vetorial e o|espaçamento original."
    if current
    else "O ponto quadrado do i retoma os cantos|suaves do símbolo. Os dois p repetem o|mesmo módulo. Use o desenho vetorial|com o espaçamento original.",
    19,
    white,
)
tx(58, 599, "Appmite    /    AppmiteUI", 22, light, 1)
box(597, 165, 429, 452, white)
tx(630, 209, "INTERFACE    /    SEGOE UI", 14, blue, 2)
tx(629, 280, "Monte sua página", 36, ink, 2)
lines(630, 323, "Escolha a posição do menu e veja|como muda a área de leitura.", 19)
box(630, 389, 186, 48, blue, 0.2)
tx(651, 420, "Comparar layouts", 17, white, 1)
lines(
    630,
    484,
    "Títulos 36/44 Bold   ·   Ações 17/24 Semibold|Texto 19/28 Regular   ·   Medidas em px|Use system-ui como alternativa.",
    15,
)
lines(
    630,
    575,
    "Use verbos diretos. Descreva o efeito|da ação antes de citar o componente.",
    15,
    ink,
)
head(6, "Respiro e redução")
box(54, 164, 591, 290, white)
for x, y, w, h in [
    (100, 236, 496, 1),
    (100, 387, 496, 1),
    (100, 236, 1, 151),
    (596, 236, 1, 151),
]:
    box(x, y, w, h, light)
lock(126, 260, 105)
tx(101, 217, "0,25 H", 14, blue, 1)
box(101, 237, 25, 23, "#E7E4FF")
note(
    54,
    510,
    "Margem de proteção",
    "Reserve ¼ de H em todos os lados da assinatura.|Mantenha textos, bordas e fotos fora desse espaço.",
)
box(661, 164, 365, 290, white)
for x, h in [(693, 16), (758, 24), (827, 32), (914, 64)]:
    mark(x, 280 - h, h)
    tx(x, 312, str(h), 15, gray, 1)
lock(691, 352, 30.22)
tx(838, 375, "128 px", 16, gray)
tx(691, 205, "ESCALA RELATIVA    /    PX", 14, blue, 2)
note(
    661,
    510,
    "Tamanhos mínimos",
    "Use 16 px para o ícone, 128 px para|a assinatura horizontal e 96 px para|a vertical. Confira no dispositivo final.",
)
head(7, "Aplicações digitais")
box(54, 165, 624, 450, "#E4E5F0")
box(86, 205, 560, 369, white, 0.035)
box(86, 246, 560, 1, paper)
mark(103, 217, 16)
tx(127, 230, "Appmite", 13, ink, 1)
tx(606, 230, "×", 17)
lock(111, 271, 33)
tx(461, 293, "Exemplos       Manual", 15, gray, 1)
box(112, 330, 505, 1, paper)
tx(111, 392, "Organize sua página", 34, ink, 2)
lines(
    112,
    435,
    "Combine cabeçalho, menu e conteúdo.|Confira o resultado em telas diferentes.",
    17,
)
box(112, 500, 148, 43, blue, 0.2)
tx(130, 527, "Ver exemplos", 16, white, 1)
box(696, 165, 330, 450, ink)
box(769, 223, 184, 184, "#212844", 0.23)
mark(794, 248, 134, light, sea)
tx(819, 443, "Appmite", 20, white, 1)
lines(
    728,
    511,
    "Para o app, centralize o símbolo|em 73% do lado. Deixe o sistema|aplicar a máscara do ícone.",
    16,
    white,
)
tx(
    54,
    644,
    "Estudo de uso em aba, cabeçalho e tela inicial. As interfaces são ilustrativas.",
    14,
    gray,
)
head(8, "Do plano ao volume")
box(54, 166, 441, 450, ink)
for i in range(9, 0, -1):
    mark(122 + i, 214 + i, 280, "#675BC6", "#128779")
mark(122, 214, 280, light, sea)
tx(93, 569, "ESTUDO DE PROFUNDIDADE", 14, white, 2)
note(
    543,
    202,
    "Volume sugerido",
    "Dê às peças profundidade de 8% de H. Use|um chanfro de até 1% de H e preserve o vão.|Use acabamento acetinado, luz difusa no alto|à esquerda e vista quase frontal.",
)
note(
    543,
    390,
    "Uso cotidiano",
    "Prefira a versão plana para interfaces.|Evite sombras, contornos e degradês. Não|incline as peças nem preencha o recorte.",
)
note(
    543,
    550,
    "Fundos complexos",
    "Sobre fotos, use uma área lisa clara ou escura|que preserve a margem de proteção.",
)
save()


def group(x, y, k, body):
    return f'<g transform="translate({x} {y}) scale({k})">{body}</g>'


def export(folder, name, w, h, body, sizes, opaque=False):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
    (folder / f"{name}.svg").write_bytes(svg.encode())
    with f.open(stream=svg.encode(), filetype="svg") as src:
        for n in sizes:
            height = round(n * h / w)
            pix = src[0].get_pixmap(
                matrix=f.Matrix(n / w, height / h),
                alpha=not opaque,
                clip=f.Rect(0, 0, w, h),
            )
            assert (pix.width, pix.height) == (n, height), (
                name,
                n,
                pix.width,
                pix.height,
            )
            pix.save(folder / f"{name}-{n}.png")


variants = {
    "cor": (blue, mint, ink),
    "reversa": rev,
    "preta": ("#000000",) * 3,
    "branca": (white,) * 3,
    "cinza": ("#303030", "#777777", "#202020"),
}
for key, (a, b, c) in variants.items():
    shape = symbol(a, b)
    export(
        brand,
        slug + "-" + key,
        100,
        100,
        shape,
        [16, 24, 32, 48, 64, 128, 256, 512, 1024, 2048, 4096],
    )
    for ui in (False, True):
        name = "appmiteui" if ui else "appmite"
        glyphs = letters(c, ui)
        width = 471 if ui else 382
        sizes = [128, 256, 512, 1024, 2048, 4096]
        export(
            brand,
            name + "-" + key,
            118 + width * 0.8,
            100,
            shape + group(118, 19.6, 0.8, glyphs),
            sizes,
        )
        export(
            brand,
            name + "-vertical-" + key,
            width,
            318,
            group(width / 2 - 100, 0, 2, shape) + group(0, 228, 1, glyphs),
            sizes,
        )


def bg(w, h):
    return f'<rect width="{w}" height="{h}" fill="{ink}"/>'


export(
    brand,
    "social",
    1200,
    630,
    bg(1200, 630)
    + group(
        176.4, 215, 2, symbol(light, sea) + group(118, 19.6, 0.8, letters(white, False))
    ),
    [1200, 2400],
    True,
)
export(
    brand,
    "app",
    100,
    100,
    bg(100, 100) + group(13.5, 13.5, 0.73, symbol(light, sea)),
    [180, 192, 512, 1024],
    True,
)
export(
    brand,
    "favicon",
    100,
    100,
    bg(100, 100) + group(5, 5, 0.9, symbol(light, sea)),
    [16, 32, 48],
    True,
)
data = bytearray(struct.pack("<HHH", 0, 1, 3))
payload = bytearray()
for n in (16, 32, 48):
    png = (brand / f"favicon-{n}.png").read_bytes()
    data += struct.pack("<BBBBHHII", n, n, 0, 0, 1, 24, len(png), 54 + len(payload))
    payload += png
(public / f"favicon-{slug}.ico").write_bytes(data + payload)
items = {}
for asset in sorted(brand.iterdir()):
    raw = asset.read_bytes()
    items[asset.name] = dict(
        bytes=len(raw),
        sha256=hashlib.sha256(raw).hexdigest(),
        mime="image/svg+xml" if asset.suffix == ".svg" else "image/png",
    )
(batch / "manifest.json").write_text(
    json.dumps(
        dict(
            product=slug,
            version=version,
            profile="web",
            author="JeanCarloEM",
            dependencies=[],
            license="MPL-2.0",
            files=items,
        ),
        indent=2,
    )
    + "\n",
    encoding="utf8",
    newline="\n",
)
print(len(items), "arquivos gráficos")
