"""Textes des projets en français et en anglais."""

PROJETS = [
    {
        "depot": 'sante-mentale-textes',
        "outils": 'Python, PyTorch, Hugging Face Transformers, scikit-learn, LIME',
        "titre": ('Compter les mots suffit-il à classer des messages sur la santé mentale ?', 'Is counting words enough to classify mental health messages?'),
        "resume": ('Trois modèles, du simple comptage de mots à BERT, comparés sur les mêmes textes.', 'Three models, from plain word counts to BERT, compared on the same texts.'),
        "chapo": ('Sur 10 172 textes de test, compter les mots donne un macro-F1 de 0,68. BERT, affiné sur le corpus, atteint 0,79. Ses erreurs portent surtout sur deux catégories, Depression et Suicidal.', 'On 10,172 test texts, counting words gives a macro F1 score of 0.68. BERT, fine-tuned on the corpus, reaches 0.79. Most of its errors involve two categories, Depression and Suicidal.'),
        "chiffres": [
            ('0,79', '0.79', "de macro-F1 avec BERT, contre 0,68 en comptant les mots", 'macro F1 score with BERT, against 0.68 with word counts'),
            ('50 860', '50,860', 'textes gardés après retrait des doublons et des étiquettes contradictoires', 'texts kept after removing duplicates and conflicting labels'),
            ('58 %', '58%', 'des erreurs de BERT confondent Depression et Suicidal', "of BERT's errors mix up Depression and Suicidal"),
        ],
        "legende": ('Macro-F1 sur les textes de test, moyenne des sept catégories', 'Macro F1 score on the test texts, averaged over seven categories'),
        "sections": (
            [
                ('Les données', 'Le corpus contient 53 043 lignes en sept catégories. J’ai retiré les textes répétés et ceux qui portaient plusieurs étiquettes, pour qu’aucun texte identique ne se retrouve à la fois dans l’entraînement et dans le test.'),
                ('Le résultat', 'Le GRU lit les mots dans l’ordre et fait pourtant moins bien que le comptage, avec 0,66 contre 0,68. BERT gagne 10,6 points grâce à son préentraînement.'),
                ('Les erreurs', 'BERT classe en Depression 21 % des textes annotés Suicidal. Ce travail compare des méthodes et ne doit pas servir à évaluer une personne.'),
                ("D'où ça vient", 'Un projet de master mené seul en décembre 2025, corrigé et réentraîné en décembre 2026.'),
            ],
            [
                ('The data', 'The corpus has 53,043 rows in seven categories. I removed repeated texts and those with conflicting labels, so that no identical text appears in both the training and test sets.'),
                ('The result', 'The GRU reads words in order, yet it does worse than word counts, with 0.66 against 0.68. The two setups also differ in text length and class weighting, so this does not isolate the effect of word order. Pretrained BERT gains 10.6 points over word counts.'),
                ('The errors', 'BERT labels 21% of the texts annotated Suicidal as Depression. This work compares methods and must not be used to assess a person.'),
                ('Where it comes from', "A solo project from my master's degree in December 2025, corrected and retrained in December 2026."),
            ],
        ),
        "source": ('Sentiment Analysis for Mental Health, via Kaggle', 'Sentiment Analysis for Mental Health, via Kaggle'),
    },
    {
        "depot": 'steam-seconde-chance',
        "outils": 'Python, SQL (SQLite), statsmodels, GitHub Actions',
        "titre": ("Jeux vidéo : qui se relève d'un lancement raté ?", 'Video games: who recovers from a failed launch?'),
        "resume": ('342 jeux mal reçus sur Steam. Les avis des premiers mois permettent-ils de prévoir la suite ?', 'Can early reviews predict what happens to 342 poorly received Steam games?'),
        "chapo": ('Sur 342 jeux mal reçus au lancement, 81 retrouvent au moins 75 % d’avis positifs pendant trois mois consécutifs en deux ans. Le délai médian est de neuf mois.', 'Of 342 games with poor launches, 81 reach at least 75% positive reviews for three consecutive months within two years. Median recovery time is nine months.'),
        "chiffres": [
            ('48 %', '48%', 'se relèvent quand les avis remontent nettement en deux mois', 'recover when reviews clearly pick up within two months'),
            ('7 %', '7%', 'quand les avis continuent de baisser', 'when reviews keep falling'),
            ('9 mois', '9 months', 'pour se relever, en médiane', 'to recover, at the median'),
        ],
        "legende": ('Part de remontées selon la progression des avis après le premier mois', 'Recovery share by review trend after the first month'),
        "sections": (
            [
                ('Le calendrier en SQL', 'Le premier mois doit compter au moins 50 avis, dont moins de 60 % positifs. Une fenêtre SQL vérifie que trois mois à au moins dix avis chacun se suivent sans trou. La date de sortie Steam diffère de la première année d’avis pour 37 jeux.'),
                ('Une prédiction à la fin du troisième mois', 'Pour éviter que les mêmes avis servent à construire les variables et la réponse, je compte les séries entièrement postérieures aux trois mois observés. Il reste 79 succès sur 342 jeux. En validation croisée, l’AUC passe de 0,604 avec la note initiale à 0,748 avec quatre variables.'),
                ('Les jeux de 2024', 'J’apprends sur 199 jeux dont les premiers avis précèdent 2022. Je laisse deux ans de recul avant de tester sur 51 jeux de 2024. Avec ces quatre variables, l’AUC atteint 0,751. Il n’y a que 18 succès dans ce test.'),
                ('Comment lire la régression', 'Une hausse d’un écart-type de la progression multiplie la cote par 2,48 à autres variables fixées. Le catalogue écarte les jeux de moins de 500 avis. Impossible d’en déduire le taux de remontée de tous les jeux Steam.'),
            ],
            [
                ('The SQL timeline', 'The first month needs at least 50 reviews and under 60% positive ratings. A SQL window checks that three months with at least ten reviews each are consecutive. The Steam release year differs from the first review year for 37 games.'),
                ('Predicting after three months', 'To avoid using reviews on both sides of the prediction, I count runs entirely after the first three months. This gives 79 successes in 342 games. Cross-validated AUC rises from 0.604 for launch rating alone to 0.748 with four features.'),
                ('Testing on 2024 launches', 'I train on 199 games first reviewed before 2022, allowing two years of follow-up before testing on 51 games first reviewed in 2024. AUC reaches 0.751 with four features. The test contains only 18 successes.'),
                ('Reading the regression', 'A one-standard-deviation increase in early improvement multiplies the odds by 2.48, holding other features fixed. Games with fewer than 500 reviews are excluded, so the overall Steam recovery rate remains unknown.'),
            ],
        ),
        "source": ('Avis publics et dates Steam, étude indépendante', 'Public Steam reviews and release dates, independent study'),
    },
    {
        "depot": 'consommation-electrique',
        "outils": 'Python, scikit-learn',
        "titre": ('Prévoir la consommation électrique de demain', "Forecasting tomorrow's electricity use"),
        "resume": ('Prévoir 24 heures à partir des informations de la veille à midi, puis comparer à RTE. En associant un GAM à RTE, l’erreur descend à 738 MW sur 2024–2025, dans un calcul fait après coup.', 'Forecasting 24 hours from noon the previous day and comparing with RTE. Combining a GAM with RTE brings the error down to 738 MW on 2024–2025, computed after the fact.'),
        "chapo": ('Du 1er novembre 2025 au 31 octobre 2026, mon modèle se trompe de 1 064 MW en moyenne. La prévision de RTE atteint 1 061 MW avec une correction fixe et 916 MW avec une correction par heure. À Noël 2026, sur des jours inconnus, RTE reste devant.', 'Between November 2025 and October 2026, my model has a mean absolute error of 1,064 MW. RTE reaches 1,061 MW with a fixed bias correction and 916 MW with an hourly one. Over Christmas 2026, on unseen days, RTE stays ahead.'),
        "chiffres": [
            ('1 064 MW', '1,064 MW', "d’erreur moyenne sur un an. RTE corrigée par heure atteint 916 MW.", 'mean absolute error over one year. RTE reaches 916 MW with an hourly correction.'),
            ('738 MW', '738 MW', 'en associant un GAM à RTE, contre 914 pour RTE seule. Calcul fait après coup sur 2024–2025', 'by combining a GAM with RTE, against 914 for RTE alone. Computed after the fact on 2024–2025'),
            ('+6,4 GW', '+6.4 GW', 'd’erreur le 24 décembre 2026 à 20 h, jour inconnu du modèle', 'of error at 8 pm on 24 December 2026, a day the model had never seen'),
        ],
        "legende": ('Erreur moyenne sur le test, en mégawatts', 'Average error on the test year, in megawatts'),
        "sections": (
            [
                ('Ce que je sais à midi', 'J’utilise les prévisions météo archivées, le calendrier, les profils de J−2 et J−7 et les relevés du matin. En validation, ajouter J−14 fait monter l’erreur de 1 085 à 1 142 MW. Je l’écarte.'),
                ('Le piège des heures voisines', 'Avec cinq blocs chronologiques, le boosting réglé obtient une erreur de 1 085 MW. Si je mélange les heures, elle tombe à 660 MW. Dans ce second cas, des heures voisines se retrouvent dans l’apprentissage.'),
                ('Ce que cache la moyenne', 'RTE corrigée fait mieux de novembre à mars. Le boosting prend l’avantage d’avril à octobre. En janvier, l’écart atteint 517 MW en faveur de RTE. En juin, il atteint 545 MW en faveur du boosting.'),
                ('Une marge par saison', 'Le quantile à 90 % des erreurs passées donne une marge de 4 032 MW en hiver et de 1 607 MW en été. Les intervalles couvrent 89,4 % des heures du test, mais seulement 85,2 % l’été. Les données de consommation consolidées limitent la comparaison avec le temps réel.'),
            ],
            [
                ('What I know at noon', 'I use archived weather forecasts, calendar information, two-day and seven-day lags and morning demand. Adding a 14-day lag increases validation error from 1,085 to 1,142 MW, so I leave it out.'),
                ('Neighbouring hours', 'Tuned boosting scores 1,085 MW across five time blocks. Shuffling hours gives 660 MW because neighbouring hours can fall into training.'),
                ('What the average hides', 'Adjusted RTE performs better from November to March. Boosting leads from April to October. RTE wins by 517 MW in January and boosting by 545 MW in June.'),
                ('Seasonal uncertainty', 'Past absolute errors give a 90th percentile margin of 4,032 MW in winter and 1,607 MW in summer. Coverage reaches 89.4% overall but only 85.2% in summer. Finalised demand data limit comparisons with live forecasts.'),
                ('Christmas 2026', 'I later built an hourly generalised additive model (GAM), then tried it on December 2026 without changing its settings. On Christmas Eve it forecasts up to 6.4 GW too much in the evening. From 1 to 28 December, its error is 1,476 MW, against 1,038 MW for the published RTE forecast. The hourly bias correction, useful until October, makes RTE worse that month. These readings are provisional.'),
            ],
        ),
        "source": ('éCO2mix, RTE (Licence Ouverte 2.0) et Open-Meteo (CC BY 4.0)', 'éCO2mix, RTE (Open Licence 2.0) and Open-Meteo (CC BY 4.0)'),
    },
    {
        "depot": 'lol-partie-jouee',
        "outils": 'Python, scikit-learn',
        "titre": ('À quelle minute une partie de League of Legends est-elle jouée ?', 'When is a League of Legends game actually over?'),
        "resume": ('L’or, les dragons et les tours racontent-ils la même histoire ?', 'How much do gold, dragons and towers tell us about the outcome?'),
        "chapo": ('Avec 2 000 à 4 000 pièces d’avance à 15 minutes, l’équipe en tête gagne 85,5 % des parties professionnelles et 75,3 % en SoloQ.', 'With a 2,000 to 4,000 gold lead at 15 minutes, the leading team wins 85.5% of professional games and 75.3% in solo queue.'),
        "chiffres": [
            ('85,5 %', '85.5%', "de victoires chez les pros avec 2 000 à 4 000 d'or d'avance à 15 min", 'pro win rate with a 2,000 to 4,000 gold lead at 15 min'),
            ('75,3 %', '75.3%', 'en SoloQ, avec la même avance', 'in solo queue, with the same lead'),
            ('19 %', '19%', "des parties SoloQ gagnées par l'équipe menée à 25 min", 'of solo queue games won by the team behind at 25 min'),
        ],
        "legende": ('Avance en or pour avoir 90 % de chances de gagner', 'Gold lead needed for a 90% chance of winning'),
        "sections": (
            [
                ('Une partie encore en cours', 'À chaque minute étudiée, une régression logistique estime les chances du côté bleu. Les seuils de 90 % à 15 minutes correspondent à environ 3 650 pièces d’avance chez les pros et 5 710 en SoloQ.'),
                ('Ce qu’ajoutent les objectifs', 'Sur les mêmes 7 855 matchs SoloQ à 15 minutes, ajouter les écarts de dragons et de tours fait passer le score de Brier de 0,1704 à 0,1651. Une valeur plus basse indique que les probabilités se rapprochent des résultats.'),
                ('Les matchs longs', 'Sur les seules 5 958 parties observées aux quatre minutes, le Brier du modèle à une variable atteint 0,210 à 15 minutes, contre 0,170 sur tous les matchs disponibles. Les parties qui durent sont déjà plus difficiles à prévoir.'),
                ('Les limites', 'Le test professionnel porte sur 2024 et le test SoloQ sur les parties les plus récentes. Les versions du jeu changent. À 25 minutes, les parties courtes sont déjà sorties de l’échantillon.'),
            ],
            [
                ('Games still in progress', 'At each time point a logistic regression estimates blue-side win probability. A 90% estimate at 15 minutes requires a lead of about 3,650 gold for pros and 5,710 in solo queue.'),
                ('Adding objectives', 'On the same 7,855 solo queue games at 15 minutes, adding dragon and tower differences reduces the Brier score from 0.1704 to 0.1651. Lower scores mean the probabilities are closer to outcomes.'),
                ('Longer games', 'On the 5,958 games observed at all four times, the gold-only Brier score at 15 minutes is 0.210 versus 0.170 on all available games. Longer games are already harder to predict.'),
                ('Limitations', 'The professional test uses 2024 games and the solo queue test uses the most recent games. Game versions differ. By minute 25, short games have already left the sample.'),
            ],
        ),
        "source": ("Oracle's Elixir (CC BY-NC-SA 4.0) et Nathan Smallcalder pour la SoloQ, via Kaggle", "Oracle's Elixir (CC BY-NC-SA 4.0) and Nathan Smallcalder for solo queue, via Kaggle"),
    },
    {
        "depot": 'lycees-valeur-ajoutee',
        "outils": 'Python, pandas',
        "titre": ('Les « meilleurs » lycées sont-ils vraiment les meilleurs ?', 'Are the “best” high schools really the best?'),
        "resume": ('Le classement change quand on tient compte du profil des élèves.', 'How school rankings change after accounting for student background.'),
        "chapo": ('En 2025, 95 établissements du top 100 des mentions appartiennent au quart social le plus favorisé. Avec la valeur ajoutée des mentions, j’en compte 21. Les ex æquo rendent le chiffre exact sensible au départage.', 'In 2025, 95 of the top 100 schools for honours are in the most advantaged quarter. Ranking by value added gives 21. Ties affect the exact counts.'),
        "chiffres": [
            ('95 / 100', '95 / 100', 'lycées du top 100 des mentions parmi les plus favorisés', 'of the top 100 for honours are among the most privileged'),
            ('21 / 100', '21 / 100', 'quand on classe selon la valeur ajoutée', 'when ranked by value added'),
            ('47,6 %', '47.6%', 'du premier quart y reste un an après en valeur ajoutée de réussite', 'of the top quarter remain there for pass-rate value added'),
        ],
        "legende": ('Taux de mentions au bac 2025, selon le milieu social du lycée', "Share of honours in 2025, by the school's social background"),
        "sections": (
            [
                ('Le rôle du recrutement', 'J’apparie 2 337 lycées par identifiant et année. L’IPS moyen est de 111,3 dans le public et de 129,6 dans le privé sous contrat. Les taux moyens de mentions atteignent respectivement 58,0 % et 73,5 %. Le recrutement diffère entre secteurs.'),
                ('Que mesure le classement ?', 'Dans Les Héritiers, Bourdieu et Passeron montrent le rôle de la familiarité avec les codes scolaires. L’indice social moyen ne mesure pas directement ces pratiques. Il explique statistiquement 57,2 % de la dispersion des taux de mentions entre lycées en 2025.'),
                ('Une répartition commune', 'En appliquant aux deux secteurs les mêmes poids pour chaque quart d’IPS, l’écart de mentions passe de 15,58 à 4,61 points. Les écarts de niveau à l’entrée restent inconnus.'),
                ('La stabilité des rangs', 'Selon le départage, 17 à 21 lycées favorisés figurent dans le top 100 en valeur ajoutée des mentions. Pour la réussite au bac, le maintien moyen dans le meilleur quart atteint 45,9 % sur cent tirages, avec 47,6 % pour le premier.'),
            ],
            [
                ('Student intake', 'I match 2,337 schools by ID and year. The mean social position index is 111.3 in public schools and 129.6 in state-funded private schools. Mean honours rates are 58.0% and 73.5% respectively. Intake differs across sectors.'),
                ('What do rankings measure?', 'In Les Héritiers, Bourdieu and Passeron discuss familiarity with academic culture. The social index does not measure those practices directly. It accounts for 57.2% of the variation in honours rates across schools in 2025.'),
                ('A common social mix', 'Weighting both sectors by a common distribution of social index quartiles reduces the honours gap from 15.58 to 4.61 points. We still lack comparable prior achievement data.'),
                ('Rank stability', 'Depending on tie-breaking, 17 to 21 advantaged schools appear in the top 100 for honours value added. For exam pass rates, the share remaining in the top quarter averages 45.9% over 100 draws, with 47.6% in the first draw.'),
            ],
        ),
        "source": ("Ministère de l'Éducation nationale, data.education.gouv.fr (Licence Ouverte 2.0)", 'French Ministry of Education, data.education.gouv.fr (Open Licence 2.0)'),
    },
    {
        "depot": 'accidents-new-york',
        "outils": 'Python, pandas, Power BI (PBIP)',
        "titre": ('À New York, les accidents ont-ils vraiment chuté de 60 % ?', 'Did New York crashes really fall by 60%?'),
        "resume": ('Les signalements chutent de 60 %. Les accidents avec victime reculent de 18 %.', 'Reports fall by 60%. Crashes involving injury or death fall by 18%.'),
        "chapo": ('Entre 2019 et 2025, New York enregistre 126 030 collisions de moins. Dans 94 % de cette différence, il s’agit de dégâts matériels seuls.', 'New York recorded 126,030 fewer crashes in 2025 than in 2019. Property damage alone accounts for 94% of the difference.'),
        "chiffres": [
            ('−71 %', '−71%', "d'accidents matériels de 2019 à 2025", 'property-damage crashes, 2019 to 2025'),
            ('−18 %', '−18%', "d'accidents avec victime", 'crashes with casualties'),
            ('+7 %', '+7%', 'de cyclistes blessés', 'injured cyclists'),
        ],
        "legende": ('Accidents enregistrés, base 100 en 2019', 'Recorded crashes, 2019 = 100'),
        "sections": (
            [
                ('Le changement d’avril 2020', 'Le NYPD indique que les collisions avec uniquement des dégâts matériels peuvent se régler sans déclaration à la police. La pandémie a aussi modifié la circulation. Le fichier ne permet pas de chiffrer séparément ces deux effets.'),
                ('Vérifier la gravité', 'Sur les années complètes 2013 à 2025, 23 enregistrements ne permettent pas de trancher. Je les conserve à part. Les collisions avec victime passent de 45 439 à 37 374 entre 2019 et 2025. Sur cette période, le nombre de cyclistes blessés augmente de 7 %.'),
                ('Un an après le changement', 'Au deuxième trimestre 2021, les collisions avec victime sont 11,4 % sous leur niveau du même trimestre en 2019. Pour les seuls dégâts matériels, l’écart atteint encore 56,6 %.'),
                ('Quand et où ?', 'De 2021 à 2025, le vendredi à 17 h concentre 2 133 accidents avec victime. Pour en déduire un risque par trajet, il faudrait connaître le trafic. Deux tables destinées à Power BI décrivent les mêmes événements par créneau et par facteur déclaré.'),
            ],
            [
                ('What changed in April 2020', 'NYPD guidance allows drivers to settle property-only collisions without reporting them to police. The pandemic also changed traffic. The data cannot separate these effects.'),
                ('Checking severity', 'From 2013 to 2025, 23 records have unknown severity. I keep them separate. Crashes involving injury or death fell from 45,439 to 37,374 between 2019 and 2025. Cyclist injuries rose by 7%.'),
                ('One year later', 'In the second quarter of 2021, crashes involving casualties were 11.4% below the same quarter of 2019. For property-only crashes the gap was still 56.6%.'),
                ('When and where?', 'Friday at 5 pm accounts for 2,133 injury or fatal crashes over 2021–2025. Measuring risk per trip would require traffic counts. Two Power BI tables break down the same events by time slot and reported factor.'),
            ],
        ),
        "source": ('NYC Open Data, Motor Vehicle Collisions ; NYPD pour le changement de règle', 'NYC Open Data, Motor Vehicle Collisions; NYPD for the rule change'),
    },
    {
        "depot": 'fraude-bancaire',
        "outils": 'Python, scikit-learn',
        "titre": ('Combien coûte un détecteur de fraude mal réglé ?', 'What does a badly tuned fraud detector cost?'),
        "resume": ('Quand une vérification coûte 5 €, quelles transactions faut-il contrôler ?', 'With a €5 review fee, which transactions should be flagged?'),
        "chapo": ('Sur 56 746 paiements, le modèle signale 52 transactions. Parmi elles, 49 sont réellement frauduleuses. Le seuil de décision change la facture de plusieurs milliers d’euros.', 'Out of 56,746 payments, the model flags 52 transactions. Of those, 49 are fraudulent. Changing the decision threshold makes a difference of several thousand euros.'),
        "chiffres": [
            ('3 597 €', '€3,597', 'de perte avec le seuil choisi, contre 7 728 € sans modèle', 'lost with the chosen threshold, against €7,728 with no model'),
            ('49 / 74', '49 / 74', 'fraudes trouvées dans le test', 'frauds caught in the test set'),
            ('94 %', '94%', "d'alertes justifiées", 'of alerts were real frauds'),
        ],
        "legende": ('Coût sur les transactions de test, en euros', 'Cost on the test transactions, in euros'),
        "sections": (
            [
                ('Le coût d’une alerte', 'Sans contrôle, les 74 fraudes du test coûtent 7 727,67 €. Au seuil de 0,5, les vérifications et les fraudes manquées coûtent ensemble 10 211,30 €. J’ai donc cherché le seuil qui minimise cette somme sur une période antérieure.'),
                ('Le choix du modèle', 'J’ai séparé les paiements dans l’ordre du temps. Sur la validation, la logistique avec C = 1 arrive à égalité avec C = 10. Je garde la première, plus régularisée. Seul le modèle retenu passe ensuite sur le test dans ce script.'),
                ('Le prix des contrôles', 'Le seuil de 0,5 retrouve 66 des 74 fraudes. Mais il produit aussi 1 508 fausses alertes. Au prix de 5 €, les contrôles seuls coûtent 7 870 €, déjà davantage que toutes les fraudes de la période.'),
                ('La charge de travail', 'À 1 € par contrôle, le seuil retenu génère 285 alertes et repère 63 fraudes. À 5 €, il en trouve 49 pour 52 alertes. Le gain suppose qu’une vérification récupère tout le montant fraudé. Il reste à vérifier cette hypothèse sur une autre période.'),
                ("D'où ça vient", "Un projet de master mené seul, commencé en novembre 2025."),
            ],
            [
                ('The cost of an alert', 'Without checks, the 74 fraudulent transactions cost €7,727.67. At a threshold of 0.5, checks and missed fraud cost €10,211.30. I used an earlier period to find the threshold that minimised the combined cost.'),
                ('Model selection', 'I split transactions in time order. Logistic regression with C = 1 tied with C = 10 on validation cost. I kept the stronger penalty. The script then scores only that model on the test period.'),
                ('Review costs', 'The 0.5 threshold catches 66 of 74 frauds but generates 1,508 false alerts. At €5 per review, reviews alone cost €7,870, more than all fraud losses in the period.'),
                ('Review capacity', 'At €1 per check, 285 alerts identify 63 fraudulent payments. At €5, 52 alerts identify 49. The savings assume each review recovers the full fraudulent amount. That assumption needs testing on a new period.'),
                ('Where it comes from', "A solo project from my master's degree, started in November 2025."),
            ],
        ),
        "source": ('Credit Card Fraud Detection, ULB Machine Learning Group, via Kaggle', 'Credit Card Fraud Detection, ULB Machine Learning Group, via Kaggle'),
    },
    {
        "depot": 'delinquance-departements',
        "outils": 'Python, pandas',
        "titre": ('Délinquance : dix ans de chiffres, département par département', 'Recorded crime in France: ten years, département by département'),
        "resume": ('Pourquoi les vols enregistrés en Savoie se distinguent-ils en 2021 ?', 'Why do recorded thefts in Savoie stand out in 2021?'),
        "chapo": ('Parmi les séries départementales de 2016 à 2025, 30 observations s’écartent fortement du niveau attendu. En Savoie, les vols sans violence contre des personnes se situent 30 % sous la référence en 2021.', 'Across departmental series from 2016 to 2025, 30 observations stand out. In Savoie, recorded thefts without violence against individuals were 30% below the reference in 2021.'),
        "chiffres": [
            ('−48 %', '−48%', 'de vols violents sans arme', 'violent thefts without a weapon'),
            ('+126 %', '+126%', 'de violences intrafamiliales enregistrées', 'recorded domestic violence'),
            ('30', '30', "cas où un département s'écarte nettement de la tendance", 'cases where a département clearly leaves the trend'),
        ],
        "legende": ('Évolution des faits enregistrés, 2016 à 2025', 'Change in recorded offences, 2016 to 2025'),
        "sections": (
            [
                ('Le calcul des écarts', 'Je compare les volumes au niveau habituel du département et au mouvement commun de l’année. Je mesure la dispersion avec la médiane des écarts absolus pour limiter l’influence des cas extrêmes.'),
                ('Une piste en Savoie', 'Les vols passent de 4 434 en 2019 à 2 526 en 2021, puis 4 129 en 2022. L’Insee documente le recul du tourisme hivernal dans les Savoie. Des données mensuelles aideraient à vérifier si les deux évolutions coïncident.'),
                ('Le département voisin', 'En base 100 en 2019, la Savoie tombe à 57 en 2021. La Haute-Savoie reste à 90 malgré une saison touristique également perturbée. Il faudrait descendre à l’échelle des communes pour comprendre la différence.'),
                ('Prévoir un an à l’avance', 'Les séries sont sélectionnées avec les seules années disponibles à la date de prévision. Répéter le dernier niveau donne 8,14 % d’erreur en moyenne des médianes annuelles, contre 10,41 % pour une tendance sur quatre ans. Le dépôt de plainte influence les volumes enregistrés.'),
            ],
            [
                ('Measuring deviations', 'I adjust volumes for local levels and common yearly changes. Median absolute deviation limits the influence of extreme values.'),
                ('A lead in Savoie', 'Recorded thefts fall from 4,434 in 2019 to 2,526 in 2021, then reach 4,129 in 2022. Insee documents a decline in winter tourism. Monthly data would help test whether the two changes coincide.'),
                ('A neighbouring comparison', 'With 2019 set to 100, Savoie falls to 57 in 2021 while Haute-Savoie stays near 90 despite a similarly disrupted tourist season. Municipal data would help explain the gap.'),
                ('Forecasting one year ahead', 'Series selection only uses years available at forecast time. Repeating the last level gives an average annual median error of 8.14%, compared with 10.41% for a four-year trend. Reporting behaviour affects recorded volumes.'),
            ],
        ),
        "source": ("SSMSI, ministère de l'Intérieur, data.gouv.fr (Licence Ouverte 2.0)", 'SSMSI, French Ministry of the Interior, data.gouv.fr (Open Licence 2.0)'),
    },
    {
        "depot": 'velos-washington',
        "outils": 'R, SAS, Python, statsmodels',
        "titre": ('Vélos à Washington : deux publics, deux semaines', 'Bikes in Washington: two crowds, two weeks'),
        "resume": ('Deux modèles de comptage pour comprendre les trajets et prévoir leur nombre.', 'Two count models for understanding and predicting daily rentals.'),
        "chapo": ('À Washington, les jours travaillés sont associés à 31 % de locations supplémentaires chez les abonnés et à 59 % de moins chez les occasionnels. Les données décrivent les trajets sans en donner le motif.', 'On working days in Washington, members rent 31% more bikes and casual users rent 59% fewer, after adjustment. The data do not record trip purpose.'),
        "chiffres": [
            ('+65 %', '+65%', 'de locations entre 2011 et 2012', 'rentals between 2011 and 2012'),
            ('667', '667', "vélos d'erreur moyenne par jour, pour 5 829 loués", 'bikes of average daily error, for 5,829 rented'),
            ('−46 %', '−46%', "d'erreur par rapport au même jour quatre semaines avant", 'error against the same day four weeks earlier'),
        ],
        "legende": ('Locations moyennes par jour de la semaine', 'Average rentals by day of the week'),
        "sections": (
            [
                ('Des jours très différents', 'Même une fois la météo et le calendrier pris en compte, le rapport de Pearson atteint 127 pour le total journalier sous Poisson. Le quasi-Poisson ajuste les erreurs standards. La binomiale négative laisse la variance croître plus vite lorsque la demande augmente.'),
                ('Le test sur 335 jours', 'De février à décembre 2012, je réestime les modèles chaque mois. L’erreur moyenne vaut 667 locations pour le quasi-Poisson, 735 pour la binomiale négative et 1 243 pour la référence à quatre semaines.'),
                ('Sans la météo du jour', 'En retirant les variables météo, l’erreur du quasi-Poisson monte à 1 428 locations. Ajouter le mois la porte à 1 455. La référence à quatre semaines fait mieux dans les deux cas. Il reste à tester des prévisions météo archivées.'),
                ('Ce que je retiens', 'Pour décrire la dispersion, la binomiale négative est plus convaincante. Sur ces dates, le quasi-Poisson estime mieux la moyenne. Cette comparaison concerne les modèles qui utilisent la météo observée.'),
            ],
            [
                ('How much do days vary?', 'Even after accounting for weather and calendar effects, the Poisson dispersion ratio reaches 127 for daily totals. Quasi-Poisson adjusts standard errors. Negative binomial regression lets variance grow faster on busy days.'),
                ('Testing on 335 days', 'From February through December 2012 I refit each model monthly. Mean absolute error is 667 rentals for quasi-Poisson, 735 for negative binomial and 1,243 for the four-week baseline.'),
                ('Without observed weather', 'Without weather inputs, quasi-Poisson error rises to 1,428 rentals. Adding month effects gives 1,455. Both lose to the four-week baseline. Archived weather forecasts are the next test.'),
                ('What I learned', 'Negative binomial regression fits the dispersion better. Quasi-Poisson gives better mean estimates on these dates. That comparison uses observed weather.'),
            ],
        ),
        "source": ('Capital Bikeshare, Fanaee-T et Gama, UCI Machine Learning Repository (CC BY 4.0)', 'Capital Bikeshare, Fanaee-T and Gama, UCI Machine Learning Repository (CC BY 4.0)'),
    },
]

PARCOURS = (
    [("Expérience", [
        ("Professeur de mathématiques, lycée Teilhard de Chardin", "Saint-Maur-des-Fossés, depuis septembre 2026", "Première et terminale, à temps complet."),
        ("Data analyst / data scientist en stage, Onet Airport Services", "Paris-CDG, janvier à juillet 2026", "Prévision de la charge opérationnelle avec CatBoost (1,2 million de lignes, erreur moyenne d'un conteneur par groupe de vol sur 39 306 groupes de test), pipelines Python, SQL et PySpark, automatisation du suivi du chiffre d'affaires sous Power BI et contribution à une dizaine de tableaux de bord de pilotage."),
        ("Professeur de mathématiques, lycée Saint-Pierre Fourier", "Paris, septembre à décembre 2024", "Classes de 4e, 3e et 1re."),
        ("Auxiliaire de vacances en due diligence, BNP Paribas", "Rueil-Malmaison, juin à août 2024", "Analyse des risques de fraude et de blanchiment."),
        ("Service civique en centres de vaccination Covid-19", "Paris, début 2021, puis vacations jusqu'en août 2021", "Accueil, prise de rendez-vous et orientation du public.")]),
     ("Formation", [
        ("Master Ingénierie mathématique, data science", "Université Paris Cité, septembre 2024 à septembre 2026", "Statistique, machine learning, analyse de survie, bases de données."),
        ("M2 Informatique pour la Science des Données (ISD)", "Université Paris-Saclay, septembre à novembre 2025", "Suivi en parallèle de mon master à Paris Cité. J'ai arrêté faute d'alternance."),
        ("Licence Mathématiques et applications", "Université Paris Cité, 2021 à 2024", "")]),
     ("Outils", [
        ("Au quotidien", "", "Python (pandas, scikit-learn, CatBoost, statsmodels), SQL, Power BI, Git."),
        ("Aussi", "", "PySpark, R, SAS, DAX, Power Query, PyTorch et Transformers (BERT, projet de master)."),
        ("En ce moment", "", "Formation personnelle aux LLM et au RAG, reprise progressive du deep learning avec PyTorch."),
        ("Langues", "", "Français, anglais (B2/C1).")])],
    [("Experience", [
        ("Maths teacher, Lycée Teilhard de Chardin", "Saint-Maur-des-Fossés, since September 2026", "Final two years of high school, full time."),
        ("Data analyst / data scientist intern, Onet Airport Services", "Paris-CDG airport, January to July 2026", "Workload forecasting with CatBoost (1.2 million rows, mean error of one container per flight group on 39,306 test groups), Python, SQL and PySpark pipelines, automated revenue reporting in Power BI and helped build about ten management dashboards."),
        ("Maths teacher, Lycée Saint-Pierre Fourier", "Paris, September to December 2024", "Middle and high school classes."),
        ("Summer temp in due diligence, BNP Paribas", "Rueil-Malmaison, June to August 2024", "Fraud and money-laundering risk analysis."),
        ("Civic service in COVID-19 vaccination centres", "Paris, early 2021, then paid shifts until August 2021", "Reception, appointment booking and guiding visitors.")]),
     ("Education", [
        ("Master's in Mathematical Engineering, data science", "Université Paris Cité, September 2024 to September 2026", "Statistics, machine learning, survival analysis, databases."),
        ("M2 Informatique pour la Science des Données (ISD), computer science for data science", "Université Paris-Saclay, September to November 2025", "Taken alongside my master's at Paris Cité. I stopped because I had not found a work-study placement."),
        ("Bachelor's in Mathematics and Applications", "Université Paris Cité, 2021 to 2024", "")]),
     ("Tools", [
        ("Every day", "", "Python (pandas, scikit-learn, CatBoost, statsmodels), SQL, Power BI, Git."),
        ("Also", "", "PySpark, R, SAS, DAX, Power Query, PyTorch and Transformers (BERT, master's project)."),
        ("Right now", "", "Self-study of LLMs and RAG, gradually getting back into deep learning with PyTorch."),
        ("Languages", "", "French, English (B2/C1).")])],
)
