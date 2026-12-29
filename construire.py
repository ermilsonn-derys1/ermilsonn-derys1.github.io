"""Génère les pages françaises et anglaises à partir des textes et des résultats des projets."""
import csv
import json
import re
import shutil
from html import escape as echapper
from pathlib import Path

import markdown
from latex2mathml.converter import convert as en_mathml

from contenus import PARCOURS, PROJETS
from graphiques import ENCRE, VIF, barres, courbes

RACINE = Path(__file__).parent
DEPOTS = RACINE.parent
GITHUB = "https://github.com/ermilsonn-derys1"
MAIL = "ermilsonnderys@gmail.com"
MOTS = {
    "lang": ("fr", "en"), "projets": ("Projets", "Projects"), "personnels": ("Projets personnels", "Personal projects"), "academiques": ("Projets académiques", "Academic projects"), "parcours": ("Parcours", "Background"), "autre": ("English", "Français"),
    "titre": ("Ermilsonn Derys, data scientist", "Ermilsonn Derys, data scientist"),
    "intro": ("Data scientist junior. Pendant mon stage à l'aéroport de Roissy, j'ai prévu la charge de travail des équipes au sol. Depuis la rentrée, j'enseigne les maths en lycée.",
              "Junior data scientist. During my internship at Paris-CDG airport, I forecast the workload of ground teams. Since September I have been teaching maths in high school."),
    "dispo": ("Je cherche un poste de data scientist en Île-de-France à partir de février 2027.", "I am looking for a data scientist job abroad from February 2027."),
    "contact": ("Un poste, une question, une erreur repérée dans un projet ?", "A job, a question, a mistake spotted in a project?"),
    "code": ("Voir le code sur GitHub", "See the code on GitHub"), "source": ("Données", "Data"), "retour": ("Tous les projets", "All projects"),
    "rapport": ("Le rapport complet", "Full report (in French)"), "sommaire": ("Sommaire", "Contents"),
    "cv_fichier": ("cv-ermilsonn-derys.pdf", "cv-ermilsonn-derys-en.pdf"),
    "cv": ("Voir mon CV (PDF)", "See my CV (PDF)"),
    "ia_titre": ("À propos", "About me"),
    "ia": (("Je suis un peu introverti, mais pendant toute ma scolarité j'ai aidé mes camarades. C'est ce qui m'a poussé vers l'enseignement : depuis septembre, j'enseigne les maths en première et en terminale.",
            "Pendant mes études, je suis souvent resté bloqué sur des problèmes de maths dont le chargé de TD ne donnait pas la correction, et dont on ne pouvait pas demander directement la réponse à l'IA. Il n'y avait pas d'autre moyen que de creuser jusqu'à trouver, et j'ai retrouvé ça en stage. C'est ce qui m'a fait aimer la data. Aujourd'hui, ces casse-têtes me manquent, tout comme le fait de me faire aider par mes collègues et de les aider en retour. Mon stage s'est très bien passé, et j'ai envie de poursuivre dans la data science pour appliquer les maths apprises dans le supérieur à des cas concrets.",
            "Pendant longtemps, League of Legends a pris une bonne partie de mon temps de jeu, d'où mon projet sur les pros et la SoloQ. Je joue de moins en moins aux jeux compétitifs et je me laisse tenter par des jeux solo au scénario et aux graphismes de haut niveau. Je lis aussi beaucoup de mangas, surtout des shonen et des seinen, avec One Piece et Hajime no Ippo en tête.",
            "Mes projets de cours repartent de mes anciens rapports, et les autres de sujets qui me parlent. Les angles viennent de moi. L'IA m'a servi d'assistant pour le code et la collecte des données, mais la réflexion, je tiens à la garder. Claude, en l'occurrence, m'a permis de transférer très facilement mes rapports sur ce site."),
           ("I am a bit introverted, but throughout school I always helped my classmates. That is what led me to teaching: since September I have been teaching maths to final-year high school students.",
            "During my studies, I often got stuck on maths problems where the teaching assistant gave no solution and AI could not simply hand over the answer. The only option was to dig until I found it, and I found the same thing in my internship. That is what made me love data. I now miss those puzzles, and getting help from colleagues and helping them in return. My internship went very well, and I want to keep going in data science to apply the maths I learned at university to concrete problems.",
            "League of Legends took up much of my gaming time for years, hence my project comparing pros with solo queue. I play fewer and fewer competitive games and lean towards single-player games with strong stories and top-level graphics. I also read a lot of manga, mostly shonen and seinen, with One Piece and Hajime no Ippo at the top.",
            "My course projects started from my old reports, and the others from subjects I care about. The angles are mine. AI was my assistant for the code and the data collection, but I keep the thinking for myself. Claude, in this case, made it very easy to bring my reports onto this site.")),
    "linkedin": ("Le parcours complet est sur LinkedIn", "Full background on LinkedIn"),
}
DOSSIERS = ("projets", "en/projects")
# origine des projets d'études ; tous les autres sont personnels
ACADEMIQUES = {
    "sante-mentale-textes": ("Projet de master, décembre 2025", "Master's project, December 2025"),
    "fraude-bancaire": ("Projet de master, novembre 2025", "Master's project, November 2025"),
    "accidents-new-york": ("Projet de master, décembre 2024", "Master's project, December 2024"),
    "velos-washington": ("Projet de licence en groupe, mars 2024", "Bachelor's group project, March 2024"),
}
TAILLES = {"sante-mentale-textes": " pleine", "consommation-electrique": " pleine", "fraude-bancaire": " pleine", "lol-partie-jouee": " large",
           "accidents-new-york": " moitie", "velos-washington": " moitie"}
MASQUES = {"steam-seconde-chance", "lycees-valeur-ajoutee"}  # gardés en local, absents du site
ORDRE = {depot: i for i, depot in enumerate(ACADEMIQUES)}
VISIBLES = [p for p in PROJETS if p["depot"] not in MASQUES]
VISIBLES.sort(key=lambda p: ORDRE.get(p["depot"], -1))


def escape(texte):
    """Échappe le HTML et pose les espaces insécables, les apostrophes et les traits d'union sécables."""
    texte = echapper(texte.replace("'", "’"), quote=True)
    texte = re.sub(r" ([?!:;%€»])", "\u00a0\\1", texte).replace("« ", "«\u00a0")
    return re.sub(r"(\d) (\d{3})", "\\1\u00a0\\2", texte)


def en_titre(texte):
    return re.sub(r"[^\s\u00a0]+(?:-[^\s\u00a0]+)+", lambda m: f"<span class=\"nb\">{m[0]}</span>", escape(texte))


def resultat(depot, fichier):
    chemin = DEPOTS / depot / "resultats" / fichier
    if fichier.endswith(".json"):
        return json.loads(chemin.read_text(encoding="utf-8"))
    with chemin.open(encoding="utf-8") as source:
        return list(csv.DictReader(source))


def pourcent(valeur, l, signe=False):
    texte = f"{valeur * 100:{'+' if signe else ''}.0f}".replace("-", "−")
    return texte + (" %" if l == 0 else "%")


def graphique(depot, l, legende):
    b = {"largeur": 460, "marge": 190}
    c = {"largeur": 460, "marge": 108}
    if depot == "lol-partie-jouee":
        avances = {(r["monde"], r["minute"]): float(r["avance_pour_90_bleu"]) * 1000 for r in resultat(depot, "pros_contre_soloq.csv")}
        lignes = []
        for minute in ("15", "25"):
            for monde in ("Pros", "SoloQ"):
                avance = avances[monde, minute]
                texte = f"{round(avance, -1):,.0f}".replace(",", " " if l == 0 else ",")
                lignes.append((f"{monde}, {minute} min", avance, texte, monde == "SoloQ"))
        return barres(lignes, legende, **b, pas=48)
    if depot == "lycees-valeur-ajoutee":
        noms = (("Moins favorisés", "2e quart", "3e quart", "Plus favorisés"), ("Least privileged", "2nd quarter", "3rd quarter", "Most privileged"))[l]
        taux = resultat(depot, "merite.json")["moyennes_par_quart_social"]["taux_men_total"]
        return barres([(nom, taux[str(q)], pourcent(taux[str(q)] / 100, l), q == 4) for q, nom in enumerate(noms, 1)],
                      legende, **b, pas=48)
    if depot == "accidents-new-york":
        annees = resultat(depot, "par_annee.csv")
        base = next(a for a in annees if a["annee"] == "2019")
        indice = lambda c: [int(a[c]) / int(base[c]) * 100 for a in annees]
        noms = (("Matériels", "Avec victime"), ("Damage only", "Casualties"))[l]
        return courbes([(noms[0], indice("materiels"), VIF), (noms[1], indice("corporels"), ENCRE)], legende,
                       [(i, a["annee"]) for i, a in enumerate(annees) if i % 3 == 0], (0, 120), repere=7, **c)
    if depot == "fraude-bancaire":
        r = resultat(depot, "resume.json")
        noms = (("Seuil par défaut (0,5)", "Aucun modèle", "Seuil choisi"), ("Default threshold (0.5)", "No model", "Chosen threshold"))[l]
        valeurs = (r["cout_seuil_050"], r["cout_sans_modele"], r["cout_seuil_choisi"])
        texte = lambda v: f"{v:,.0f}".replace(",", " ") + " €" if l == 0 else f"€{v:,.0f}"
        return barres([(n, v, texte(v), i == 2) for i, (n, v) in enumerate(zip(noms, valeurs))], legende, **b, pas=60)
    if depot == "sante-mentale-textes":
        noms = {"BERT": ("BERT", "BERT"), "Sac de mots": ("Comptage de mots", "Word counts"), "GRU": ("GRU", "GRU")}
        scores = {r["modele"]: float(r["macro_f1"]) for r in resultat(depot, "scores.csv")}
        texte = lambda v: f"{v:.2f}".replace(".", "," if l == 0 else ".")
        return barres([(n[l], scores[c], texte(scores[c]), c == "BERT") for c, n in noms.items()], legende, **b, pas=60)
    if depot == "delinquance-departements":
        noms = {
            "Violences sexuelles": "Sexual violence", "Violences physiques intrafamiliales": "Domestic violence",
            "Escroqueries et fraudes aux moyens de paiement": "Scams, payment fraud", "Usage de stupéfiants": "Drug use",
            "Homicides": "Homicides", "Cambriolages de logement": "Burglaries", "Vols de véhicule": "Vehicle thefts",
            "Vols violents sans arme": "Violent thefts, no weapon",
        }
        courts = {"Violences physiques intrafamiliales": "Violences intrafamiliales", "Escroqueries et fraudes aux moyens de paiement": "Escroqueries"}
        evolution = resultat(depot, "resume.json")["evolution"]
        return barres([(noms[n] if l else courts.get(n, n), evolution[n], pourcent(evolution[n], l, True), evolution[n] < 0) for n in noms],
                      legende, **b)
    if depot == "velos-washington":
        jours = resultat(depot, "semaine.csv")
        noms = (("Abonnés", "Occasionnels"), ("Members", "Casual"))[l]
        etiquettes = (("lun", "mar", "mer", "jeu", "ven", "sam", "dim"), ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"))[l]
        return courbes([(noms[0], [float(j["registered"]) for j in jours], ENCRE), (noms[1], [float(j["casual"]) for j in jours], VIF)],
                       legende, list(enumerate(etiquettes)), (0, 5000), **c)
    if depot == "consommation-electrique":
        noms = {"Même heure, semaine d'avant": ("Semaine d’avant", "Previous week"), "Ridge": ("Régression Ridge", "Ridge regression"),
                "RTE, corrigée du biais passé": ("RTE, biais retiré", "RTE, bias removed"), "Boosting, réglé": ("Mon modèle", "My model"),
                "rte_par_heure": ("RTE par heure", "RTE hourly bias")}
        erreurs = {r["modele"]: float(r["MAE"]) for r in resultat(depot, "test.csv")}
        erreurs["rte_par_heure"] = next(float(r["MAE_MW"]) for r in resultat(depot, "diagnostic.csv")
                                       if r["periode"] == "année" and r["modele"] == "rte_par_heure")
        texte = lambda v: f"{v:,.0f}".replace(",", " " if l == 0 else ",")
        return barres([(n[l], erreurs[c], texte(erreurs[c]), c == "Boosting, réglé") for c, n in noms.items()], legende, **b, pas=48)
    if depot == "steam-seconde-chance":
        noms = (("En baisse", "Presque stable", "En légère hausse", "En nette hausse"), ("Falling", "Almost flat", "Slightly up", "Clearly up"))[l]
        parts = resultat(depot, "resume.json")["part_releves_par_quart_de_progression"]
        return barres([(nom, parts[str(q)], pourcent(parts[str(q)], l), q == 4) for q, nom in enumerate(noms, 1)], legende, **b, pas=48)
    raise ValueError(depot)


def page(l, titre, description, corps, profondeur, autre):
    m = lambda cle: MOTS[cle][l]
    racine = "../" * profondeur
    accueil = racine + ("index.html" if l == 0 else "en/index.html")
    return f"""<!doctype html>
<html lang="{m('lang')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titre)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(titre)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="https://ermilsonn-derys1.github.io/assets/photo.jpg">
<link rel="alternate" hreflang="{MOTS['lang'][1 - l]}" href="{racine}{autre}">
<link rel="stylesheet" href="{racine}style.css">
</head>
<body>
<nav>
<a href="{accueil}">Ermilsonn Derys</a>
<a href="{accueil}#projets">{m('projets')}</a>
<a href="{accueil}#parcours">{m('parcours')}</a>
<a href="mailto:{MAIL}">Contact</a>
<a href="{racine}{autre}" lang="{MOTS['lang'][1 - l]}">{m('autre')}</a>
</nav>
{corps}
</body>
</html>
"""


def accueil(l):
    m = lambda cle: MOTS[cle][l]
    racine = "" if l == 0 else "../"
    cases = {"personnels": "", "academiques": ""}
    for p in VISIBLES:
        cle = p["chiffres"][0]
        lien = f"{DOSSIERS[l].split('/')[-1]}/{p['depot']}.html"
        classe = "case projet" + TAILLES.get(p["depot"], "")
        origine = f"<small>{escape(ACADEMIQUES[p['depot']][l])}</small>" if p["depot"] in ACADEMIQUES else ""
        cases["academiques" if origine else "personnels"] += f"""<a class="{classe}" href="{lien}">
<div class="texte">{origine}<h3>{en_titre(p['titre'][l])}</h3><p>{escape(p['resume'][l])}</p><p class="cle"><b>{escape(cle[l])}</b>{escape(cle[2 + l])}</p></div>
<div class="dessin"><span>{escape(p['legende'][l])}</span>{graphique(p['depot'], l, p['legende'][l])}</div>
</a>"""
    parcours = []
    for i, (titre, lignes) in enumerate(PARCOURS[l]):
        entrees = "".join(
            f"<dt>{escape(nom)}</dt><dd>{f'<small>{escape(ou)}</small><br>' if ou else ''}{escape(texte)}</dd>" for nom, ou, texte in lignes)
        suite = f'<p><a href="https://www.linkedin.com/in/ermilsonn-derys/">{m("linkedin")}</a></p>' if i == 0 else ""
        parcours.append(f"<h3>{titre}</h3><dl>{entrees}</dl>{suite}")
    corps = f"""<main class="planche">
<section class="case pleine ouverture">
<div><h1>Ermilsonn Derys</h1>
<p>{escape(m('intro'))}</p>
<p><b>{escape(m('dispo'))}</b></p>
<a class="depot" href="{racine}assets/{m('cv_fichier')}">{m('cv')}</a></div>
<img src="{racine}assets/photo.jpg" alt="Ermilsonn Derys" width="400" height="400">
</section>
<h2 class="titre" id="projets">{m('personnels')}</h2>
{cases['personnels']}
<h2 class="titre">{m('academiques')}</h2>
{cases['academiques']}
<section class="case pleine ia"><h2>{escape(m('ia_titre'))}</h2><div>{''.join(f"<p>{escape(t)}</p>" for t in m('ia'))}</div></section>
<h2 class="titre" id="parcours">{m('parcours')}</h2>
<section class="case moitie parcours">{parcours[0]}</section>
<section class="case moitie parcours">{parcours[1]}<br>{parcours[2]}</section>
<section class="case pleine contact"><p>{escape(m('contact'))}</p><a href="mailto:{MAIL}">{MAIL}</a></section>
</main>"""
    return page(l, m("titre"), m("dispo"), corps, l, "en/index.html" if l == 0 else "index.html")


def rapport(depot, racine):
    """RAPPORT.md du projet en HTML, avec son sommaire. None s'il n'existe pas."""
    chemin = DEPOTS / depot / "RAPPORT.md"
    if not chemin.exists():
        return None
    texte = re.sub(r"\A# .*\n+(.*Ermilsonn Derys.*\n)?", "", chemin.read_text(encoding="utf-8"))  # la page a déjà son titre
    formules = []

    def garder(m):
        formules.append(en_mathml(m[2].strip(), display="block" if m[1] else "inline"))
        marqueur = f"FORMULE{len(formules) - 1}FIN"
        return f"\n\n{marqueur}\n\n" if m[1] else marqueur

    # les formules sont mises de côté avant le Markdown, qui abîmerait les _ et les \\
    texte = re.sub(r"(\$\$)(.+?)\$\$", garder, texte, flags=re.S)
    texte = re.sub(r"(?<![\$\\])()\$([^$\n]+?)\$", garder, texte)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    html = md.convert(texte)
    html = re.sub(r"<p>FORMULE(\d+)FIN</p>", lambda m: f'<div class="formule">{formules[int(m[1])]}</div>', html)
    html = re.sub(r"FORMULE(\d+)FIN", lambda m: formules[int(m[1])], html)
    html = re.sub(r"(<table>.*?</table>)", r'<div class="tableau">\1</div>', html, flags=re.S)

    def image(m):
        source = DEPOTS / depot / m[2]
        cible = RACINE / "assets" / "rapports" / f"{depot}-{source.name}"
        cible.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, cible)
        return f'<figure class="image"><img src="{racine}assets/rapports/{cible.name}" alt="{m[1]}" loading="lazy"><figcaption>{m[1]}</figcaption></figure>'

    html = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>', image, html)
    # un lien relatif pointe vers un fichier du dépôt
    html = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"', lambda m: f'href="{GITHUB}/{depot}/blob/main/{m[1]}"', html)
    # espaces insécables du français, hors balises, code et formules
    morceaux = re.split(r"(<pre.*?</pre>|<code>.*?</code>|<math.*?</math>|<[^>]+>)", html, flags=re.S)
    html = "".join(m if i % 2 else re.sub(r" ([?!:;»%€])", "\u00a0\\1", m).replace("« ", "«\u00a0") for i, m in enumerate(morceaux))
    sommaire = "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in md.toc_tokens)
    return html, sommaire


def projet(p, l):
    m = lambda cle: MOTS[cle][l]
    profondeur = 1 + l
    chiffres = "".join(f"<div><b>{c[l]}</b>{escape(c[2 + l])}</div>" for c in p["chiffres"])
    sections = "".join(f"<h2>{escape(t)}</h2><p>{escape(texte)}</p>" for t, texte in p["sections"][l])
    complet = rapport(p["depot"], "../" * profondeur)
    if complet:
        html, sommaire = complet
        # en français le rapport remplace le résumé ; en anglais il vient après
        sections = ("" if l == 0 else sections) + f"""<h2 class="grand">{m('rapport')}</h2>
<div class="sommaire"><b>{m('sommaire')}</b><ol>{sommaire}</ol></div>
<div class="rapport" lang="fr">{html}</div>"""
    corps = f"""<article>
<h1>{en_titre(p['titre'][l])}</h1>
<p class="chapo">{escape(p['chapo'][l])}</p>
<div class="chiffres">{chiffres}</div>
<figure><figcaption>{escape(p['legende'][l])}</figcaption>{graphique(p['depot'], l, p['legende'][l])}</figure>
{sections}
<p><small>{m('source')} : {escape(p['source'][l])}. {escape(p['outils'])}.</small></p>
<a class="depot" href="{GITHUB}/{p['depot']}">{m('code')}</a>
</article>
<footer><a href="../index.html#projets">{m('retour')}</a></footer>"""
    return page(l, p["titre"][l], p["resume"][l], corps, profondeur, f"{DOSSIERS[1 - l]}/{p['depot']}.html")


def main():
    for l in (0, 1):
        dossier = RACINE / DOSSIERS[l]
        dossier.mkdir(parents=True, exist_ok=True)
        (dossier.parent / "index.html").write_text(accueil(l), encoding="utf-8")
        for p in VISIBLES:
            (dossier / f"{p['depot']}.html").write_text(projet(p, l), encoding="utf-8")
        for depot in MASQUES:
            (dossier / f"{depot}.html").unlink(missing_ok=True)
    for depot in MASQUES:
        for image in (RACINE / "assets" / "rapports").glob(f"{depot}-*"):
            image.unlink()


if __name__ == "__main__":
    main()
