"""Graphiques SVG en noir, blanc et une couleur."""
from html import escape

ENCRE, VIF, GRIS = "#111", "#e0243a", "#d6d6d6"


def svg(contenu, largeur, hauteur, legende):
    return f'<svg viewBox="0 0 {largeur} {hauteur}" role="img" aria-label="{escape(legende)}">{contenu}</svg>'


def courbes(series, legende, etiquettes_x, bornes, unite="", repere=None, hauteur=300, largeur=640, marge=130):
    """series : liste de (nom, valeurs, couleur). La première est remplie jusqu'en bas."""
    bas, haut = bornes
    gauche, droite, sommet, pied = 44, marge, 18, 34
    n = len(series[0][1])
    x = lambda i: gauche + i * (largeur - gauche - droite) / (n - 1)
    y = lambda v: sommet + (haut - v) * (hauteur - sommet - pied) / (haut - bas)
    sol = y(bas)
    morceaux = []
    for v in (bas, (bas + haut) / 2, haut):
        morceaux.append(f'<line x1="{gauche}" x2="{largeur - droite}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#ddd"/>'
                        f'<text x="{gauche - 8}" y="{y(v) + 5:.1f}" text-anchor="end">{v:g}</text>')
    for i, texte in etiquettes_x:
        morceaux.append(f'<text x="{x(i):.1f}" y="{hauteur - 8}" text-anchor="middle">{texte}</text>')
    if repere is not None:
        morceaux.append(f'<line x1="{x(repere):.1f}" x2="{x(repere):.1f}" y1="{sommet}" y2="{sol:.1f}" stroke="{ENCRE}" stroke-dasharray="3 5"/>')
    for rang, (nom, valeurs, couleur) in enumerate(series):
        trace = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(valeurs))
        if rang == 0:
            morceaux.append(f'<polygon points="{x(0):.1f},{sol:.1f} {trace} {x(n - 1):.1f},{sol:.1f}" fill="{couleur}" opacity=".12"/>')
        morceaux.append(f'<polyline points="{trace}" fill="none" stroke="{couleur}" stroke-width="{3.5 if rang == 0 else 2.5}" stroke-linejoin="round"/>')
        fin = valeurs[-1]
        morceaux.append(f'<text x="{x(n - 1) + 10:.1f}" y="{y(fin) + 5:.1f}" class="fort">{escape(nom)}</text>')
        for i, v in enumerate(valeurs):
            morceaux.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="9" fill="transparent"><title>{escape(nom)} : {v:.4g}{unite}</title></circle>')
    return svg("".join(morceaux), largeur, hauteur, legende)


def barres(lignes, legende, largeur=640, pas=38, marge=236):
    """lignes : liste de (nom, valeur, texte, en_avant)."""
    plus_grand = max(abs(v) for _, v, _, _ in lignes)
    negatif = min(0, min(v for _, v, _, _ in lignes))
    place = largeur - marge - 74
    echelle = place / (plus_grand + abs(negatif)) if negatif else place / plus_grand
    zero = marge + abs(negatif) * echelle
    morceaux = []
    for i, (nom, valeur, texte, en_avant) in enumerate(lignes):
        haut = 10 + i * pas
        long = abs(valeur) * echelle
        debut = zero if valeur >= 0 else zero - long
        fond = VIF if en_avant else GRIS
        morceaux.append(f'<rect x="{debut:.1f}" y="{haut}" width="{long:.1f}" height="{pas - 12}" fill="{fond}" stroke="{ENCRE}" stroke-width="2"><title>{escape(nom)} : {escape(texte)}</title></rect>')
        morceaux.append(f'<text x="{marge - 10}" y="{haut + pas / 2 - 1}" text-anchor="end">{escape(nom)}</text>'
                        f'<text x="{max(debut + long, zero) + 8:.1f}" y="{haut + pas / 2 - 1}" class="fort">{escape(texte)}</text>')
    return svg("".join(morceaux), largeur, 16 + pas * len(lignes), legende)
