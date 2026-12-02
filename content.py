# -*- coding: utf-8 -*-
"""All site copy, FR and EN. Edit here; run build.py."""

SITE = {
    "domain": "https://gnsinspect.ca",
    "phone": "514-965-2842",
    "phone_tel": "+15149652842",
    "phone_e164": "+1-514-965-2842",
    "email": "info@gnsinspect.ca",
    "street": "970 Montée de Liesse, bureau 207",
    "postal": "H4T 1W7",
    "address": "970 Montée de Liesse, bureau 207, Montréal (Québec) H4T 1W7",
    # Form backend. Create a free Formspree form (formspree.io), set the
    # notification address to simon.a@gnsinspect.ca, and paste its endpoint here.
    # Web3Forms access key (web3forms.com, free, notifications to simon.a@gnsinspect.ca)
    # Client testimonials shown on the homepage. Real, approved quotes only:
    # {"quote_fr": "...", "quote_en": "...", "name": "Prénom N.", "role_fr": "Gestionnaire, 120 logements", "role_en": "Manager, 120 units"}
    # "approved": True only once the person has agreed in writing to the wording and to being named.
    "testimonials": [
        {"approved": False, "name": "Howard Szalavetz", "role_fr": "Propriétaire, HS Properties", "role_en": "Owner, HS Properties",
         "quote_en": "GNS Inspect keeps our portfolio compliant, on time, every time.",
         "quote_fr": "GNS Inspect garde notre parc immobilier conforme, à temps, à chaque fois."},
        {"approved": False, "name": "David Bensimon, CPA", "role_fr": "Chef des finances et vice-président, Exploitation, HS Properties", "role_en": "CFO and VP Operations, HS Properties",
         "quote_en": "What I value most is predictability. GNS Inspect quotes a fixed price, delivers when they say they will, and gives us repair budgets we can plan around.",
         "quote_fr": "Ce que j’apprécie le plus, c’est la prévisibilité. GNS Inspect donne un prix fixe, livre à la date promise et nous remet des budgets de réparation sur lesquels nous pouvons planifier."},
        {"approved": False, "name": "Elnaz Roohi", "role_fr": "Gestionnaire d’immeubles, HS Properties", "role_en": "Building Manager, HS Properties",
         "quote_en": "Scheduling inspections across several buildings is never simple. GNS Inspect works around our tenants and our operations, and the follow-up documents arrive without my having to chase.",
         "quote_fr": "Planifier des inspections dans plusieurs immeubles n’est jamais simple. GNS Inspect s’adapte à nos locataires et à nos activités, et les documents de suivi arrivent sans que j’aie à relancer."},
        {"approved": False, "name": "Steve Ohana", "role_fr": "Président et directeur général, Ohana Capital", "role_en": "President and Managing Director, Ohana Capital",
         "quote_en": "GNS Inspect gives us exactly what we need: a thorough engineering assessment, delivered on time, that we can put in front of our clients and partners with confidence.",
         "quote_fr": "GNS Inspect nous donne exactement ce qu’il nous faut : une évaluation d’ingénierie rigoureuse, livrée à temps, que nous pouvons présenter à nos clients et partenaires en toute confiance."},
        {"approved": False, "name": "Yohan Kadoch", "role_fr": "Spécialiste hypothécaire", "role_en": "Mortgage Specialist",
         "quote_en": "My clients need lender-ready reports quickly. GNS Inspect turns them around on time and in the format lenders and CMHC expect, which keeps financing files moving.",
         "quote_fr": "Mes clients ont besoin rapidement de rapports prêts pour le prêteur. GNS Inspect les livre à temps et dans le format attendu par les prêteurs et la SCHL, ce qui fait avancer les dossiers de financement."},
    ],
    # Google Analytics measurement ID (G-XXXXXXXXXX). Empty = no analytics and no consent banner.
    "ga_id": "",
    "form": {"web3forms_key": "fc748eb5-2abf-4f55-82d2-b8bdfa08a531"},
}

# ------------------------------------------------------------------ FR
FR_HOME = {
    "eyebrow": "Firme d’ingénierie · Loi 122 · Grand Montréal",
    "h1": "Inspection de façades et de stationnements étagés, signée par un ingénieur",
    "lead": "Le chapitre Bâtiment du Code de sécurité du Québec oblige les propriétaires d’immeubles de 5 étages et plus, et de stationnements étagés, à obtenir un rapport de vérification tous les 5 ans. GNS Inspect livre ce rapport, conforme aux exigences de la RBQ, avec un plan d’entretien clair et chiffré.",
    "cta": "Demander une soumission",
    "proof": [("5 ans", "cycle de vérification obligatoire"), ("10 jours", "ouvrables pour livrer le rapport"), ("1 ingénieur", "qui signe et répond de son rapport")],
    "services_eyebrow": "Nos trois services phares",
    "services_h2": "Loi 122 et analyse énergétique remboursée",
    "services": [
        {"key": "facades", "tag": "Façades · 5 étages et +", "title": "Inspection de façades",
         "text": "Vérification approfondie des façades, enveloppe et maçonnerie, exigée tous les 5 ans par les articles 371 à 384 du chapitre Bâtiment.",
         "bullets": ["Inspection visuelle et rapprochée (nacelle, cordiste ou drone)", "Classification des conditions dangereuses", "Rapport signé, échéancier et budget de travaux"],
         "cta": "Voir le service façades"},
        {"key": "stationnements", "tag": "Stationnements étagés", "title": "Inspection de stationnements",
         "text": "Vérification annuelle et vérification approfondie quinquennale par un ingénieur des stationnements souterrains et aériens dont une dalle ne repose pas sur le sol.",
         "bullets": ["Sondages, délaminage, corrosion et chlorures", "Plan de localisation des défauts et priorisation", "Fiche de vérification annuelle incluse"],
         "cta": "Voir le service stationnements"},
        {"key": "analyse", "tag": "Remboursée par Hydro-Québec", "title": "Analyse énergétique",
         "text": "Pour les bâtiments de 1 GWh et plus par année : une analyse par des ingénieurs, remboursée jusqu’à 60 000 $ par le programme Solutions efficaces.",
         "bullets": ["Vérification d’admissibilité sans frais", "Demande déposée en votre nom à titre de partenaire", "Mesures classées par rentabilité, appuis financiers inclus"],
         "cta": "Voir l’analyse énergétique"},
    ],
    "how_eyebrow": "Comment ça marche",
    "how_h2": "Quatre étapes, un rapport qui tient devant la RBQ",
    "steps": [("Soumission en 24 h", "Vous nous envoyez l’adresse et le nombre d’étages ou de niveaux; nous confirmons un prix fixe par écrit."),
              ("Visite et relevés", "Inspection visuelle complète puis rapprochée des zones à risque, sans fermer votre immeuble ni votre stationnement."),
              ("Rapport signé par un ingénieur", "Constats photographiques, conditions dangereuses, recommandations, échéancier et estimation budgétaire sur 5 ans."),
              ("Suivi", "Avis à la RBQ si requis, appels d’offres et surveillance des travaux de réparation.")],
    "why_eyebrow": "Pourquoi GNS Inspect",
    "why_h2": "Un spécialiste, pas un généraliste",
    "why": ["Ingénieur en structure et en enveloppe du bâtiment : nous comprenons ce que nous inspectons.",
            "Prix fixe confirmé avant la visite, sans frais cachés.",
            "Rapport livré en 10 jours ouvrables, format accepté par la RBQ, les assureurs et les prêteurs.",
            "Un seul interlocuteur, de l’inspection à la surveillance des travaux.",
            "Service en français et en anglais, partout dans le Grand Montréal."],
    "partners": "Rapports acceptés par les principaux prêteurs",
}

FR_FACADES = {
    "crumb": "Inspection de façades",
    "eyebrow": "Loi 122 · Chapitre Bâtiment du Code de sécurité · Art. 371 à 384",
    "h1": "Inspection de façades Loi 122 : rapport d’ingénieur conforme à la RBQ",
    "lead": "Votre immeuble a 5 étages ou plus hors sol? La loi vous oblige à faire vérifier vos façades par un ingénieur ou un architecte tous les 5 ans. GNS Inspect produit le rapport de vérification signé par un ingénieur membre de l’OIQ, avec un plan d’entretien clair et chiffré.",
    "who_h2": "Qui est visé",
    "who": ["Tout bâtiment de 5 étages et plus hors sol : résidentiel, copropriété, commercial, institutionnel.",
            "Première vérification au plus tard 10 ans après la construction, puis tous les 5 ans.",
            "Le propriétaire doit tenir un registre; le rapport doit être disponible pour la RBQ sur demande.",
            "Toute condition dangereuse doit être corrigée sans délai et déclarée à la RBQ."],
    "callout": "<b>Vous ne savez pas quand tombe votre prochaine échéance?</b> Envoyez-nous l’année de construction et la date du dernier rapport : nous vous confirmons la date limite sans frais.",
    "includes_h2": "Ce que comprend notre vérification",
    "includes": [("Revue documentaire.", "Plans, rapports antérieurs, registre d’entretien, travaux réalisés."),
                 ("Inspection visuelle complète.", "Les quatre façades depuis la rue, le toit et les balcons."),
                 ("Inspection rapprochée.", "Nacelle, cordiste ou drone selon l’accès : attaches de maçonnerie, linteaux, joints de dilatation, parapets, balcons, allèges."),
                 ("Sondages exploratoires au besoin.", "Ouvertures, endoscopie, essais d’attaches, relevés d’humidité."),
                 ("Rapport conforme au CBCS.", "Constats photographiques, classification des conditions dangereuses, recommandations, échéancier et estimation budgétaire."),
                 ("Suivi.", "Avis de condition dangereuse à la RBQ si requis, devis de réparation, surveillance de chantier.")],
    "why_h2": "Pourquoi confier vos façades à GNS Inspect",
    "why": ["Rapport signé par un ingénieur en structure et en enveloppe du bâtiment, pas seulement un inspecteur.",
            "Délai de livraison : 10 jours ouvrables après la visite.",
            "Prix fixe par façade, confirmé par écrit avant la visite.",
            "Recommandations priorisées et chiffrées, utilisables directement pour votre fonds de prévoyance.",
            "Rappel écrit six mois avant votre prochaine échéance de vérification : vous ne ratez plus une date."],
}
FR_FACADES_FAQ = [
    ("Mon immeuble a 4 étages plus un sous-sol : suis-je visé?", "Non. Le critère est 5 étages hors sol. Un sous-sol ou un garage souterrain ne compte pas comme étage hors sol."),
    ("Un rapport d’architecte est-il équivalent?", "Oui, la loi admet les deux professions. Un ingénieur est recommandé lorsque la structure, les attaches de maçonnerie ou les balcons sont en cause."),
    ("Que se passe-t-il si une condition dangereuse est détectée?", "Le propriétaire doit immédiatement sécuriser le public et aviser la RBQ. Nous préparons l’avis, le périmètre de protection et le plan de correction."),
    ("Combien de temps dure l’inspection?", "Une demi-journée à deux jours selon la taille de l’immeuble et le mode d’accès (nacelle, cordiste ou drone)."),
    ("Combien coûte une inspection de façade Loi 122?", "Le prix dépend du nombre de façades, de la hauteur et du mode d’accès. Nous confirmons un prix fixe par écrit en 24 h, sans frais cachés."),
]

FR_STAT = {
    "crumb": "Inspection de stationnements",
    "eyebrow": "Loi 122 · Chapitre Bâtiment du Code de sécurité · Parcs de stationnement",
    "h1": "Inspection de stationnement étagé : vérifications annuelle et quinquennale par un ingénieur",
    "lead": "Si au moins une dalle de roulement de votre stationnement ne repose pas sur le sol, le chapitre Bâtiment du Code de sécurité impose une vérification annuelle et une vérification approfondie par un ingénieur tous les 5 ans. GNS Inspect réalise les deux et livre un rapport signé qui tient devant la RBQ et votre assureur.",
    "who_h2": "Qui est visé",
    "who": ["Stationnements souterrains et aériens, y compris les dalles sur pilotis et les toits-terrasses de stationnement, dont au moins une dalle de roulement est au-dessus d’un vide.",
            "Vérification annuelle par le propriétaire ou son mandataire, consignée au registre.",
            "Vérification approfondie par un ingénieur tous les 5 ans, et dès l’apparition de signes de détérioration.",
            "Le registre et les rapports doivent être conservés et produits à la RBQ sur demande."],
    "callout": "<b>Signes d’alerte :</b> efflorescence, béton fissuré ou écaillé, armatures exposées, infiltrations persistantes, déflexion de dalle. L’un d’eux déclenche une évaluation par un ingénieur, peu importe la date de la dernière vérification.",
    "includes_h2": "Ce que comprend notre vérification approfondie",
    "includes": [("Revue documentaire.", "Plans de structure, rapports antérieurs, registre d’entretien et fiches annuelles."),
                 ("Relevé visuel systématique.", "Dalles, poutres, colonnes, murs de soutènement, joints, membranes et drainage, niveau par niveau."),
                 ("Essais.", "Sondages au marteau et détection de délaminage; épaisseur d’enrobage; potentiel de corrosion et teneur en chlorures au besoin."),
                 ("Classement des défauts.", "Conditions dangereuses et défauts d’entretien selon le CBCS, avec plan de localisation."),
                 ("Rapport signé par un ingénieur.", "Constats photographiques, priorisation des réparations, estimation budgétaire et échéancier sur 5 ans."),
                 ("Fiche de vérification annuelle.", "Prête à l’emploi pour les 4 années suivantes, avec les points à surveiller.")],
    "why_h2": "Pourquoi confier votre stationnement à GNS Inspect",
    "why": ["Ingénieur en structure membre de l’OIQ qui signe et assume le rapport.",
            "Intervention sans fermer le stationnement : relevés par sections, de nuit au besoin.",
            "Rapport livré en 10 jours ouvrables; devis de réparation et surveillance de chantier disponibles.",
            "Prix fixe par niveau, confirmé par écrit.",
            "Rappel écrit six mois avant la prochaine vérification approfondie, et chaque année pour la vérification annuelle."],
}
FR_STAT_FAQ = [
    ("Mon stationnement est entièrement sur terre-plein : suis-je visé?", "Non, sauf si une portion de dalle est au-dessus d’un vide : rampe, entresol, mezzanine ou dalle sur pilotis."),
    ("Qui peut faire la vérification annuelle?", "Le propriétaire en est responsable. Lui ou son gestionnaire peut la faire à partir de notre fiche, ou nous la confier : sur demande, nous réalisons la vérification annuelle et nous versons la fiche et les photos datées au registre. Tout signe de détérioration doit déclencher une évaluation par un ingénieur."),
    ("Offrez-vous un forfait pour les deux vérifications?", "Oui. Sur demande, nous regroupons dans un seul mandat la vérification approfondie aux 5 ans par un ingénieur et les vérifications annuelles des années intermédiaires, avec la tenue du registre et un rappel avant chaque échéance."),
    ("Dois-je envoyer le rapport à la RBQ?", "Le rapport doit être conservé et produit sur demande. Un avis à la RBQ est obligatoire dès qu’une condition dangereuse est constatée."),
    ("L’inspection oblige-t-elle à fermer le stationnement?", "Non. Nous procédons par sections, en dehors des heures de pointe ou de nuit, en coordination avec votre gestionnaire."),
    ("Combien coûte une inspection de stationnement Loi 122?", "Le prix dépend du nombre de niveaux, de la superficie et des essais requis. Prix fixe confirmé par écrit en 24 h."),
]

FR_SERVICES_BODY = """
<h2>Au-delà de la Loi 122</h2>
<p>Notre cœur de métier est la vérification des façades et des stationnements étagés. Les mêmes ingénieurs offrent aussi les services suivants, souvent en complément d’un dossier Loi 122.</p>
<h3>Copropriétés (Loi 16)</h3>
<ul><li>Étude du fonds de prévoyance</li><li>Évaluation de la valeur de remplacement</li><li>Carnet d’entretien</li></ul>
<h3>Ingénierie de structure et d’enveloppe</h3>
<ul><li>Expertise sur infiltration d’eau, vices cachés et litiges</li><li>Conception et dessins de réparation (acier, bois, béton, maçonnerie)</li><li>Surveillance de chantier</li><li>Inspection de toiture</li></ul>
<h3>Inspections pour financement</h3>
<ul><li>Inspection d’immeuble pour prêteurs et assureurs</li><li>Rapport d’état d’immeuble avant acquisition</li></ul>
<h3>Évaluations environnementales</h3>
<ul><li>Phase I (CSA Z768), Phase II et III (CSA Z769)</li><li>Amiante, radon, qualité de l’air</li></ul>
"""
FR_PRIVACY_BODY = """
<p><em>Dernière mise à jour : décembre 2026.</em></p>
<h2>Qui est responsable de vos renseignements</h2>
<p>GNS Inspect, 970 Montée de Liesse, bureau 207, Montréal (Québec) H4T 1W7. Le président de GNS Inspect agit comme responsable de la protection des renseignements personnels. Pour toute question ou demande : <a href="mailto:info@gnsinspect.ca">info@gnsinspect.ca</a> ou <a href="tel:+15149652842">514-965-2842</a>.</p>
<h2>Ce que nous recueillons</h2>
<ul>
<li><b>Demande de soumission :</b> votre nom, votre courriel, votre numéro de téléphone, l’adresse de l’immeuble et les renseignements que vous choisissez d’écrire dans le formulaire.</li>
<li><b>Courriels et appels :</b> les renseignements que vous nous transmettez.</li>
<li><b>Mesure d’audience :</b> seulement si vous l’acceptez dans le bandeau de consentement, des données de navigation (pages consultées, type d’appareil, région approximative). Aucun témoin de mesure n’est déposé sans votre accord.</li>
</ul>
<h2>Pourquoi nous les utilisons</h2>
<p>Pour répondre à votre demande, préparer une soumission, exécuter le mandat que vous nous confiez et, si vous y consentez, mesurer la fréquentation du site. Nous ne vendons pas vos renseignements et nous ne les utilisons pas pour de la publicité ciblée.</p>
<h2>Qui y a accès</h2>
<p>Les membres de notre équipe qui en ont besoin pour traiter votre demande, et les fournisseurs suivants, qui agissent pour notre compte :</p>
<ul>
<li><b>Web3Forms</b> achemine le contenu du formulaire vers notre boîte de courriel.</li>
<li><b>Notre hébergeur</b> conserve les fichiers du site et nos courriels.</li>
<li><b>Google</b> fournit les polices de caractères du site et, avec votre accord, la mesure d’audience.</li>
</ul>
<p>Certains de ces fournisseurs traitent les renseignements à l’extérieur du Québec, notamment aux États-Unis.</p>
<h2>Durée de conservation</h2>
<p>Les demandes qui ne mènent pas à un mandat sont conservées au plus 24 mois. Les dossiers de mandat sont conservés selon les obligations professionnelles qui s’appliquent aux ingénieurs.</p>
<h2>Vos droits</h2>
<p>Vous pouvez demander l’accès à vos renseignements, leur rectification ou leur suppression, et retirer votre consentement à la mesure d’audience en tout temps. Écrivez-nous à <a href="mailto:info@gnsinspect.ca">info@gnsinspect.ca</a>; nous répondons dans les 30 jours. Si notre réponse ne vous satisfait pas, vous pouvez vous adresser à la Commission d’accès à l’information du Québec.</p>
<h2>Sécurité</h2>
<p>Le site est servi en HTTPS et l’accès à nos dossiers est limité aux personnes autorisées. En cas d’incident de confidentialité présentant un risque de préjudice sérieux, nous avisons les personnes concernées et la Commission d’accès à l’information.</p>
"""

EN_PRIVACY_BODY = """
<p><em>Last updated: December 2026.</em></p>
<h2>Who is responsible for your information</h2>
<p>GNS Inspect, 970 Montée de Liesse, Suite 207, Montréal, Québec H4T 1W7. The president of GNS Inspect acts as the person in charge of the protection of personal information. For any question or request: <a href="mailto:info@gnsinspect.ca">info@gnsinspect.ca</a> or <a href="tel:+15149652842">514-965-2842</a>.</p>
<h2>What we collect</h2>
<ul>
<li><b>Quote requests:</b> your name, email, phone number, the building address and whatever you choose to write in the form.</li>
<li><b>Emails and calls:</b> the information you send us.</li>
<li><b>Audience measurement:</b> only if you accept it in the consent banner, browsing data (pages viewed, device type, approximate region). No measurement cookie is set without your agreement.</li>
</ul>
<h2>Why we use it</h2>
<p>To answer your request, prepare a quote, carry out the mandate you give us and, if you consent, measure how the site is used. We do not sell your information and we do not use it for targeted advertising.</p>
<h2>Who has access</h2>
<p>The members of our team who need it to handle your request, and these providers, who act on our behalf:</p>
<ul>
<li><b>Web3Forms</b> delivers the content of the form to our mailbox.</li>
<li><b>Our hosting provider</b> stores the site files and our email.</li>
<li><b>Google</b> supplies the site’s fonts and, with your agreement, audience measurement.</li>
</ul>
<p>Some of these providers process information outside Québec, including in the United States.</p>
<h2>How long we keep it</h2>
<p>Requests that do not lead to a mandate are kept for no more than 24 months. Mandate files are kept as required by the professional obligations that apply to engineers.</p>
<h2>Your rights</h2>
<p>You may ask to access, correct or delete your information, and withdraw your consent to audience measurement at any time. Write to <a href="mailto:info@gnsinspect.ca">info@gnsinspect.ca</a>; we answer within 30 days. If you are not satisfied with our answer, you may contact the Commission d’accès à l’information du Québec.</p>
<h2>Security</h2>
<p>The site is served over HTTPS and access to our files is limited to authorized people. If a confidentiality incident presents a risk of serious injury, we notify the people concerned and the Commission d’accès à l’information.</p>
"""

FR_CONTACT_BODY = """
<h2>Parlez directement à un ingénieur</h2>
<p>Téléphone : <a href="tel:+15149652842">514-965-2842</a><br>Courriel : <a href="mailto:info@gnsinspect.ca">info@gnsinspect.ca</a></p>
<p>970 Montée de Liesse, bureau 207<br>Montréal (Québec) H4T 1W7</p>
<p>Lundi à jeudi : 8 h à 18 h<br>Vendredi : 8 h à 13 h<br>Urgences (condition dangereuse) : 7 jours sur 7.</p>
<h2>Territoire desservi</h2>
<p>Île de Montréal, Laval, Longueuil et la Rive-Sud, Rive-Nord, Laurentides et Montérégie.</p>
"""

# ------------------------------------------------------------------ EN
EN_HOME = {
    "eyebrow": "Engineering firm · Bill 122 · Greater Montréal",
    "h1": "Façade and parking-garage inspections, signed by an engineer",
    "lead": "Chapter VIII of Québec’s Safety Code requires owners of buildings of 5 storeys or more, and of multi-level parking structures, to obtain a verification report every 5 years. GNS Inspect delivers that report, compliant with RBQ requirements, with a clear, costed maintenance plan.",
    "cta": "Request a quote",
    "proof": [("5 years", "mandatory verification cycle"), ("10 days", "business days to deliver the report"), ("1 engineer", "who signs and stands behind it")],
    "services_eyebrow": "Our three lead services",
    "services_h2": "Bill 122 and the reimbursed energy analysis",
    "services": [
        {"key": "facades", "tag": "Façades · 5 storeys +", "title": "Façade inspection",
         "text": "In-depth verification of façades, envelope and masonry, required every 5 years under sections 371–384 of the Building Chapter.",
         "bullets": ["Visual and close-up inspection (lift, rope access or drone)", "Dangerous-condition classification", "Signed report, work schedule and budget"],
         "cta": "See façade service"},
        {"key": "stationnements", "tag": "Multi-level parking", "title": "Parking garage inspection",
         "text": "Annual check and five-year in-depth engineer verification of underground and above-grade garages where a driving slab sits above a void.",
         "bullets": ["Sounding, delamination, corrosion and chloride testing", "Defect map and repair priorities", "Annual verification sheet included"],
         "cta": "See parking service"},
        {"key": "analyse", "tag": "Reimbursed by Hydro-Québec", "title": "Energy analysis",
         "text": "For buildings using 1 GWh or more a year: an engineering analysis reimbursed up to $60,000 under the Solutions efficaces program.",
         "bullets": ["Eligibility check at no charge", "Application filed on your behalf as a partner", "Measures ranked by return, financial assistance included"],
         "cta": "See the energy analysis"},
    ],
    "how_eyebrow": "How it works",
    "how_h2": "Four steps to a report that stands up to the RBQ",
    "steps": [("Quote within 24 h", "Send us the address and the number of storeys or levels; we confirm a fixed price in writing."),
              ("Site visit and survey", "Full visual inspection, then close-up survey of at-risk areas, without closing your building or garage."),
              ("Engineer-signed report", "Photo findings, dangerous conditions, recommendations, five-year schedule and budget estimate."),
              ("Follow-through", "RBQ notice if required, repair tenders and construction oversight.")],
    "why_eyebrow": "Why GNS Inspect",
    "why_h2": "A specialist, not a generalist",
    "why": ["Structural and building-envelope engineer: we understand what we inspect.",
            "Fixed price confirmed before the visit, no hidden fees.",
            "Report in 10 business days, in the format accepted by the RBQ, insurers and lenders.",
            "One point of contact from inspection to repair oversight.",
            "Service in English and French across Greater Montréal."],
    "partners": "Reports accepted by major lenders",
}

EN_FACADES = {
    "crumb": "Façade inspection",
    "eyebrow": "Bill 122 · Safety Code, Building Chapter · s. 371–384",
    "h1": "Bill 122 façade inspection: an engineer-signed report that satisfies the RBQ",
    "lead": "If your building has 5 or more storeys above grade, the law requires an engineer or architect to verify its façades every 5 years. GNS Inspect delivers the verification report, signed by an OIQ-licensed engineer, with a prioritized, costed maintenance plan.",
    "who_h2": "Who must comply",
    "who": ["Any building of 5+ storeys above grade: residential, condominium, commercial or institutional.",
            "First verification within 10 years of construction, then every 5 years.",
            "The owner must keep a register; the report must be produced to the RBQ on request.",
            "Any dangerous condition must be corrected without delay and reported to the RBQ."],
    "callout": "<b>Not sure when your next deadline falls?</b> Send us the year of construction and the date of the last report: we will confirm the deadline at no charge.",
    "includes_h2": "What our verification includes",
    "includes": [("Document review.", "Drawings, prior reports, maintenance register, completed work."),
                 ("Full visual inspection.", "All elevations from street level, roof and balconies."),
                 ("Close-up inspection.", "Lift, rope access or drone depending on access: masonry ties, lintels, expansion joints, parapets, balconies, sills."),
                 ("Exploratory openings where warranted.", "Openings, borescope, tie pull tests, moisture surveys."),
                 ("Safety-Code-compliant report.", "Photo findings, dangerous-condition classification, recommendations, schedule and budget estimate."),
                 ("Follow-through.", "RBQ dangerous-condition notice if required, repair specifications, construction oversight.")],
    "why_h2": "Why trust your façades to GNS Inspect",
    "why": ["Report signed by a structural and building-envelope engineer, not just an inspector.",
            "Delivered within 10 business days of the site visit.",
            "Fixed price per elevation, confirmed in writing before the visit.",
            "Prioritized, costed recommendations you can drop straight into your reserve fund plan.",
            "A written reminder six months before your next verification deadline, so you never miss a date."],
}
EN_FACADES_FAQ = [
    ("My building has 4 storeys plus a basement. Am I covered?", "No. The threshold is 5 storeys above grade. A basement or underground garage does not count as an above-grade storey."),
    ("Is an architect’s report equivalent?", "Yes, the law accepts both professions. An engineer is recommended where structure, masonry ties or balconies are involved."),
    ("What happens if a dangerous condition is found?", "The owner must immediately protect the public and notify the RBQ. We prepare the notice, the protection perimeter and the correction plan."),
    ("How long does the inspection take?", "Half a day to two days depending on building size and access method (lift, rope access or drone)."),
    ("How much does a Bill 122 façade inspection cost?", "Price depends on the number of elevations, height and access method. We confirm a fixed price in writing within 24 hours, no hidden fees."),
]

EN_STAT = {
    "crumb": "Parking garage inspection",
    "eyebrow": "Bill 122 · Safety Code, Building Chapter · Parking structures",
    "h1": "Multi-level parking garage inspection: annual and five-year engineer verifications",
    "lead": "If any driving slab of your parking structure sits above a void, Chapter VIII of Québec’s Safety Code requires an annual check and an in-depth engineer verification every 5 years. GNS Inspect performs both and delivers a signed report that stands up to the RBQ and your insurer.",
    "who_h2": "Who must comply",
    "who": ["Underground and above-grade garages, including slabs on columns and roof-deck parking, with at least one driving slab above a void.",
            "Annual verification by the owner or their agent, recorded in the register.",
            "In-depth engineer verification every 5 years, and whenever signs of deterioration appear.",
            "The register and reports must be kept and produced to the RBQ on request."],
    "callout": "<b>Warning signs:</b> efflorescence, cracked or spalling concrete, exposed rebar, persistent leaks, slab deflection. Any one of them triggers an engineer evaluation, regardless of the date of the last verification.",
    "includes_h2": "What our in-depth verification includes",
    "includes": [("Document review.", "Structural drawings, prior reports, maintenance register and annual sheets."),
                 ("Systematic visual survey.", "Slabs, beams, columns, retaining walls, joints, membranes and drainage, level by level."),
                 ("Testing.", "Hammer sounding and delamination survey; cover depth; corrosion potential and chloride content where needed."),
                 ("Defect classification.", "Dangerous conditions and maintenance defects per the Safety Code, with a location plan."),
                 ("Engineer-signed report.", "Photo findings, repair priorities, budget estimate and five-year schedule."),
                 ("Annual verification sheet.", "Ready to use for the following 4 years, with the items to monitor.")],
    "why_h2": "Why trust your garage to GNS Inspect",
    "why": ["OIQ-licensed structural engineer signs and stands behind the report.",
            "No garage closure: sections surveyed off-peak or overnight.",
            "Report in 10 business days; repair specifications and site oversight available.",
            "Fixed price per level, confirmed in writing.",
            "A written reminder six months before the next in-depth verification, and every year for the annual check."],
}
EN_STAT_FAQ = [
    ("My garage is entirely slab-on-grade. Am I covered?", "No, unless part of a slab sits above a void: a ramp, mezzanine, split level or slab on columns."),
    ("Who can do the annual verification?", "The owner is responsible for it. The owner or the property manager can do it with our fact sheet, or hand it to us: on request, we carry out the annual verification and file the sheet and dated photos in the register. Any sign of deterioration should trigger an assessment by an engineer."),
    ("Do you offer a package covering both verifications?", "Yes. On request, we combine in one mandate the five-year in-depth verification by an engineer and the annual verifications in the years between, with the register kept up to date and a reminder before each deadline."),
    ("Do I have to send the report to the RBQ?", "The report must be kept and produced on request. A notice to the RBQ is mandatory as soon as a dangerous condition is found."),
    ("Does the inspection require closing the garage?", "No. We work section by section, off-peak or overnight, coordinated with your manager."),
    ("How much does a Bill 122 parking inspection cost?", "Price depends on the number of levels, area and testing required. Fixed price confirmed in writing within 24 hours."),
]

EN_SERVICES_BODY = """
<h2>Beyond Bill 122</h2>
<p>Our core business is façade and parking-structure verification. The same engineers also provide the following services, often alongside a Bill 122 file.</p>
<h3>Condominiums (Bill 16)</h3>
<ul><li>Reserve fund study</li><li>Replacement cost evaluation</li><li>Maintenance log book</li></ul>
<h3>Structural and envelope engineering</h3>
<ul><li>Water infiltration, latent defect and litigation expertise</li><li>Repair design and drawings (steel, wood, concrete, masonry)</li><li>Construction oversight</li><li>Roof inspection</li></ul>
<h3>Financing inspections</h3>
<ul><li>Building inspection for lenders and insurers</li><li>Property condition report before acquisition</li></ul>
<h3>Environmental assessments</h3>
<ul><li>Phase I (CSA Z768), Phase II and III (CSA Z769)</li><li>Asbestos, radon, air quality</li></ul>
"""
EN_CONTACT_BODY = """
<h2>Speak directly with an engineer</h2>
<p>Phone: <a href="tel:+15149652842">514-965-2842</a><br>Email: <a href="mailto:info@gnsinspect.ca">info@gnsinspect.ca</a></p>
<p>970 Montée de Liesse, Suite 207<br>Montréal, Québec H4T 1W7</p>
<p>Monday to Thursday: 8 am to 6 pm<br>Friday: 8 am to 1 pm<br>Emergencies (dangerous condition): 7 days a week.</p>
<h2>Service area</h2>
<p>Island of Montréal, Laval, Longueuil and the South Shore, North Shore, Laurentides and Montérégie.</p>
"""

# ------------------------------------------------------------------ Hydro-Québec energy analysis (Solutions efficaces)
# Figures from Hydro-Québec's Analyse énergétique component (guide updated March 31, 2026).
# Partner rules: no Hydro-Québec logo, nothing implying Hydro-Québec recommends or mandates GNS Inspect.
FR_ANALYSE = {
    "crumb": "Analyse énergétique",
    "eyebrow": "Programme Solutions efficaces d’Hydro-Québec · Volet Analyse énergétique",
    "h1": "Analyse énergétique de votre bâtiment, remboursée jusqu’à 60 000 $ par Hydro-Québec",
    "lead": "Si votre bâtiment consomme 1 GWh d’électricité ou plus par année, Hydro-Québec rembourse le coût d’une analyse énergétique réalisée par des ingénieurs : jusqu’à 50 000 $ pour l’efficacité énergétique, ou 60 000 $ si l’analyse couvre aussi la gestion de la demande de puissance. GNS Inspect, partenaire du programme, prépare la demande, réalise l’analyse et vous accompagne jusqu’à la mise en œuvre des mesures.",
    "who_h2": "Votre bâtiment est-il admissible?",
    "who": ["Bâtiment commercial, institutionnel ou industriel situé au Québec et alimenté par Hydro-Québec.",
            "Consommation d’électricité d’au moins 1 GWh par année (environ 100 000 $ et plus de facture annuelle).",
            "Aucune analyse énergétique déjà soumise à Hydro-Québec pour ce bâtiment depuis cinq ans.",
            "L’analyse ne peut pas porter uniquement sur l’éclairage ni viser le chauffage par résistance électrique."],
    "callout": "<b>Comment le remboursement est versé :</b> 40 % lorsque Hydro-Québec confirme la conformité du rapport d’analyse, puis 60 % lorsque vous mettez en œuvre au moins une des mesures recommandées. La demande doit être acceptée par Hydro-Québec <b>avant</b> le début de l’analyse.",
    "includes_h2": "Notre démarche, de la facture à la mesure réalisée",
    "includes": [("Vérification d’admissibilité, sans frais.", "Envoyez-nous 12 mois de factures d’électricité; nous confirmons la consommation de référence et le plafond applicable."),
                 ("Proposition d’analyse.", "Nous préparons le formulaire et l’offre de services, puis les déposons à Hydro-Québec en votre nom à titre de partenaire."),
                 ("Relevés et analyse.", "Enveloppe, chauffage, ventilation, climatisation, procédés, contrôles : mesures sur place, profils de consommation et scénarios chiffrés."),
                 ("Rapport d’analyse signé par un ingénieur.", "Pour chaque mesure : investissement, économies d’énergie et de facture, période de récupération, recommandation."),
                 ("Dépôt et suivi du remboursement.", "Rapport, factures et grille de coûts transmis à Hydro-Québec; suivi jusqu’au premier versement."),
                 ("Mise en œuvre des mesures.", "Plans et devis, demande d’appui financier pour les travaux, surveillance et mesurage : ce qui déclenche le second versement.")],
    "why_h2": "Pourquoi passer par GNS Inspect",
    "why": ["Une équipe d’ingénieurs en structure, enveloppe et mécanique du bâtiment : l’analyse, les plans et la surveillance sous un même toit.",
            "Partenaire du programme Solutions efficaces : nous préparons et déposons les documents en votre nom.",
            "Des recommandations classées par rentabilité, avec les appuis financiers disponibles pour chaque mesure.",
            "Un seul interlocuteur, de la première facture analysée jusqu’au dernier versement."],
}
FR_ANALYSE_FAQ = [
    ("Combien me coûte l’analyse?", "Hydro-Québec rembourse les coûts admissibles de l’analyse jusqu’à un plafond qui dépend de la consommation du bâtiment. De 1 à 2 GWh par année : jusqu’à 20 000 $, ou 24 000 $ si l’analyse couvre aussi la gestion de la demande de puissance. Plus de 2 GWh : jusqu’à 50 000 $, ou 60 000 $. Vous recevez 40 % à l’acceptation du rapport et 60 % après avoir mis en œuvre au moins une mesure. Nous vous remettons un prix fixe avant de déposer la demande."),
    ("Qu’est-ce qu’un GWh par année?", "Un million de kWh. C’est typiquement un immeuble de bureaux ou industriel de bonne taille, un centre commercial, un entrepôt réfrigéré, un aréna ou une usine. Vos 12 dernières factures suffisent pour le vérifier."),
    ("Suis-je obligé de réaliser toutes les mesures recommandées?", "Non. Le second versement est déclenché par la mise en œuvre d’au moins une mesure conforme aux exigences du programme. Les autres restent à votre discrétion."),
    ("Mon bâtiment consomme moins de 1 GWh. Y a-t-il autre chose?", "Oui. Les volets Petites entreprises et Moyennes et grandes entreprises du programme offrent un appui financier pour les mesures elles-mêmes. Nous vérifions lequel s’applique."),
    ("Hydro-Québec recommande-t-elle GNS Inspect?", "Non. GNS Inspect est un partenaire inscrit au programme, ce qui nous permet de préparer et de déposer les demandes en votre nom. Hydro-Québec ne recommande ni ne mandate aucun partenaire."),
]
EN_ANALYSE = {
    "crumb": "Energy analysis",
    "eyebrow": "Hydro-Québec’s Solutions efficaces program · Energy analysis component",
    "h1": "An energy analysis of your building, reimbursed up to $60,000 by Hydro-Québec",
    "lead": "If your building uses 1 GWh of electricity or more per year, Hydro-Québec reimburses the cost of an energy analysis carried out by engineers: up to $50,000 for energy efficiency, or $60,000 when the analysis also covers demand response. GNS Inspect, a partner in the program, prepares the application, performs the analysis and stays with you through implementation.",
    "who_h2": "Is your building eligible?",
    "who": ["Commercial, institutional or industrial building located in Québec and supplied by Hydro-Québec.",
            "Electricity use of at least 1 GWh per year (roughly $100,000 or more in annual bills).",
            "No energy analysis already submitted to Hydro-Québec for the building in the last five years.",
            "The analysis cannot cover lighting only, or aim at electric resistance heating."],
    "callout": "<b>How the reimbursement is paid:</b> 40% once Hydro-Québec confirms the analysis report is compliant, then 60% once you implement at least one of the recommended measures. The application must be accepted by Hydro-Québec <b>before</b> the analysis starts.",
    "includes_h2": "Our process, from your bills to an implemented measure",
    "includes": [("Eligibility check, at no charge.", "Send us 12 months of electricity bills; we confirm the reference consumption and the applicable cap."),
                 ("Analysis proposal.", "We prepare the form and the service offer, then file them with Hydro-Québec on your behalf as a partner."),
                 ("Survey and analysis.", "Envelope, heating, ventilation, cooling, processes, controls: site measurements, load profiles and costed scenarios."),
                 ("Engineer-signed analysis report.", "For each measure: investment, energy and bill savings, payback period, recommendation."),
                 ("Filing and reimbursement follow-up.", "Report, invoices and cost grid sent to Hydro-Québec; follow-up through the first payment."),
                 ("Implementing the measures.", "Drawings and specifications, the financial-assistance application for the work, oversight and measurement: the step that triggers the second payment.")],
    "why_h2": "Why go through GNS Inspect",
    "why": ["A team of structural, envelope and building-mechanical engineers: analysis, drawings and oversight under one roof.",
            "Partner in the Solutions efficaces program: we prepare and file the documents on your behalf.",
            "Recommendations ranked by return, with the financial assistance available for each measure.",
            "One point of contact, from the first bill reviewed to the last payment."],
}
EN_ANALYSE_FAQ = [
    ("What does the analysis cost me?", "Hydro-Québec reimburses the eligible costs of the analysis up to a cap that depends on the building’s consumption. From 1 to 2 GWh a year: up to $20,000, or $24,000 when the analysis also covers demand response. Over 2 GWh: up to $50,000, or $60,000. You receive 40% when the report is accepted and 60% after implementing at least one measure. We give you a fixed price before filing the application."),
    ("What is 1 GWh per year?", "One million kWh. Typically a good-sized office or industrial building, a shopping centre, a cold-storage warehouse, an arena or a plant. Your last 12 bills are enough to check."),
    ("Do I have to implement every recommended measure?", "No. The second payment is triggered by implementing at least one measure that meets program requirements. The rest is at your discretion."),
    ("My building uses less than 1 GWh. Is there anything else?", "Yes. The program’s Small business and Medium and large business components provide financial assistance for the measures themselves. We check which one applies."),
    ("Does Hydro-Québec recommend GNS Inspect?", "No. GNS Inspect is a registered partner in the program, which lets us prepare and file applications on your behalf. Hydro-Québec does not recommend or mandate any partner."),
]

# ------------------------------------------------------------------ MLI Select energy audit (CMHC)
# Thresholds as published for MLI Select; confirm against CMHC before each file.
FR_MLI = {
    "crumb": "Audit énergétique APH Select",
    "eyebrow": "SCHL · APH Select (MLI Select) · Immeubles multilogements",
    "h1": "Audit énergétique APH Select : les points d’efficacité énergétique de votre financement SCHL",
    "lead": "Le programme APH Select de la SCHL accorde des primes réduites et un amortissement jusqu’à 50 ans aux immeubles locatifs qui cumulent des points en efficacité énergétique, en abordabilité et en accessibilité. Nos ingénieurs réalisent l’inspection, la modélisation et le rapport d’audit énergétique que votre prêteur dépose à la SCHL.",
    "who_h2": "Pour quels projets",
    "who": ["Immeubles locatifs multilogements de grande taille, assujettis à la partie 3 du Code de construction.",
            "Immeubles existants : acquisition, refinancement ou rénovation.",
            "Constructions neuves : attestation de la performance par rapport au code de référence.",
            "Propriétaires, promoteurs, investisseurs et courtiers hypothécaires qui montent un dossier SCHL."],
    "callout": "<b>Les trois niveaux d’efficacité énergétique :</b> pour un immeuble existant, une réduction d’au moins 15 %, 25 % ou 40 % de la consommation par rapport à la situation de référence vaut 20, 35 ou 50 points. Pour une construction neuve, les niveaux sont de 20 %, 25 % et 40 % de mieux que le code de référence. Il faut au moins 50 points pour accéder au programme, et 100 points pour l’amortissement maximal.",
    "includes_h2": "Ce que comprend notre audit",
    "includes": [("Analyse préliminaire.", "Factures, plans et systèmes : nous estimons le niveau de points atteignable avant d’engager des frais."),
                 ("Inspection énergétique sur place.", "Enveloppe, chauffage, ventilation, climatisation, eau chaude domestique, éclairage et contrôles."),
                 ("Modélisation énergétique.", "Simulation de la situation de référence et des scénarios d’amélioration, selon les méthodes reconnues par la SCHL."),
                 ("Scénarios chiffrés.", "Coût de chaque mesure, économies et points obtenus, pour choisir le niveau visé."),
                 ("Rapport d’audit signé par un ingénieur.", "Le document que votre prêteur transmet à la SCHL."),
                 ("Soutien pendant la révision.", "Réponses aux questions du prêteur et de la SCHL jusqu’à l’approbation.")],
    "why_h2": "Pourquoi GNS Inspect",
    "why": ["Des ingénieurs en mécanique, en enveloppe et en structure du bâtiment : l’audit et les plans des mesures sous un même toit.",
            "Les mesures recommandées peuvent aussi être admissibles à un appui financier du programme Solutions efficaces d’Hydro-Québec, dont nous sommes partenaires.",
            "Un rapport d’état d’immeuble pour le prêteur peut être produit lors de la même visite.",
            "Prix fixe confirmé par écrit avant de commencer."],
}
FR_MLI_FAQ = [
    ("L’audit énergétique est-il obligatoire pour APH Select?", "Il l’est dès que vous réclamez des points en efficacité énergétique. La SCHL exige un rapport énergétique et une simulation préparés par un professionnel reconnu, que votre prêteur dépose avec la demande."),
    ("Un immeuble existant peut-il obtenir des points?", "Oui, en démontrant une réduction d’au moins 15 % de la consommation d’énergie par rapport à la situation de référence, grâce à des mesures réalisées ou prévues."),
    ("Que change la date du 30 septembre 2026 pour les constructions neuves?", "Les dossiers de construction neuve déposés après cette date sont évalués par rapport aux codes de 2020, plus exigeants. Un même bâtiment obtient donc moins de points qu’auparavant; il vaut mieux valider le niveau visé dès la conception."),
    ("Combien de temps faut-il?", "Quelques semaines dans la plupart des cas, selon la taille de l’immeuble et la disponibilité des plans et des factures."),
    ("Puis-je combiner APH Select et les programmes d’Hydro-Québec?", "Oui. Ce sont des programmes distincts : APH Select porte sur le financement, Solutions efficaces sur le coût des mesures. Nous vérifions ce qui s’applique à votre immeuble."),
]
EN_MLI = {
    "crumb": "MLI Select energy audit",
    "eyebrow": "CMHC · MLI Select · Multi-unit rental buildings",
    "h1": "MLI Select energy audit: the energy-efficiency points behind your CMHC financing",
    "lead": "CMHC’s MLI Select program gives reduced premiums and amortization up to 50 years to rental buildings that earn points for energy efficiency, affordability and accessibility. Our engineers carry out the inspection, the energy model and the audit report your lender files with CMHC.",
    "who_h2": "Which projects",
    "who": ["Large multi-unit rental buildings governed by Part 3 of the Construction Code.",
            "Existing buildings: acquisition, refinancing or renovation.",
            "New construction: attestation of performance against the reference code.",
            "Owners, developers, investors and mortgage brokers assembling a CMHC file."],
    "callout": "<b>The three energy-efficiency levels:</b> for an existing building, a reduction of at least 15%, 25% or 40% in consumption against the baseline earns 20, 35 or 50 points. For new construction the levels are 20%, 25% and 40% better than the reference code. At least 50 points are needed to enter the program, and 100 points for the longest amortization.",
    "includes_h2": "What our audit includes",
    "includes": [("Preliminary review.", "Bills, drawings and systems: we estimate the achievable point level before you commit fees."),
                 ("On-site energy inspection.", "Envelope, heating, ventilation, cooling, domestic hot water, lighting and controls."),
                 ("Energy modelling.", "Simulation of the baseline and the improvement scenarios, using methods CMHC recognizes."),
                 ("Costed scenarios.", "Cost of each measure, savings and points earned, so you can choose the level to target."),
                 ("Engineer-signed audit report.", "The document your lender sends to CMHC."),
                 ("Support through review.", "Answers to lender and CMHC questions until approval.")],
    "why_h2": "Why GNS Inspect",
    "why": ["Building mechanical, envelope and structural engineers: the audit and the drawings for the measures under one roof.",
            "The recommended measures may also qualify for financial assistance under Hydro-Québec’s Solutions efficaces program, in which we are a partner.",
            "A property condition report for the lender can be produced during the same visit.",
            "Fixed price confirmed in writing before we start."],
}
EN_MLI_FAQ = [
    ("Is the energy audit mandatory for MLI Select?", "It is as soon as you claim energy-efficiency points. CMHC requires an energy report and a simulation prepared by a recognized professional, which your lender files with the application."),
    ("Can an existing building earn points?", "Yes, by demonstrating a reduction of at least 15% in energy consumption against the baseline, through measures completed or planned."),
    ("What does September 30, 2026 change for new construction?", "New-construction files submitted after that date are assessed against the 2020 codes, which are more demanding. The same building therefore earns fewer points than before; it is worth validating the target level at design stage."),
    ("How long does it take?", "A few weeks in most cases, depending on building size and the availability of drawings and bills."),
    ("Can I combine MLI Select with Hydro-Québec programs?", "Yes. They are separate programs: MLI Select concerns financing, Solutions efficaces the cost of the measures. We check what applies to your building."),
]

# ------------------------------------------------------------------ Montréal By-law 21-042 (energy and GHG disclosure)
FR_DIVULG = {
    "crumb": "Divulgation énergie et GES",
    "eyebrow": "Ville de Montréal · Règlement 21-042 · Grands bâtiments",
    "h1": "Divulgation annuelle de la consommation d’énergie et des GES : nous la faisons pour vous",
    "lead": "À Montréal, les propriétaires de bâtiments de 2 000 m² et plus, ou de 25 logements et plus, doivent déclarer chaque année à la Ville la consommation d’énergie de l’immeuble, au plus tard le 30 juin. Nous rassemblons les données, montons votre dossier dans ENERGY STAR Portfolio Manager et le transmettons dans les délais.",
    "who_h2": "Qui est visé",
    "who": ["Bâtiments commerciaux et institutionnels de 2 000 m² (21 528 pi²) et plus.",
            "Immeubles résidentiels de 25 logements et plus.",
            "La déclaration couvre la consommation mensuelle de tout le bâtiment, du 1er janvier au 31 décembre de l’année précédente.",
            "Certains bâtiments à vocation industrielle sont exclus; nous vérifions votre situation."],
    "callout": "<b>Une obligation qui revient chaque année.</b> La Ville compare les bâtiments entre eux et leur attribue une cote; des seuils de performance sont prévus dans le Plan climat. Une déclaration bien montée est aussi le point de départ d’une analyse énergétique remboursée par Hydro-Québec.",
    "includes_h2": "Notre service, clés en main",
    "includes": [("Vérification de l’assujettissement.", "Superficie, nombre de logements et usage : nous confirmons si votre bâtiment est visé."),
                 ("Collecte des données.", "Transfert des données d’Hydro-Québec et d’Énergir, et des autres sources d’énergie, pour tous les compteurs de l’immeuble."),
                 ("Dossier ENERGY STAR Portfolio Manager.", "Création ou mise à jour du profil du bâtiment, validation des superficies et des usages."),
                 ("Contrôle de qualité par un ingénieur.", "Détection des compteurs manquants, des mois incomplets et des écarts anormaux avant l’envoi."),
                 ("Transmission à la Ville avant le 30 juin.", "Avec confirmation écrite du dépôt."),
                 ("Bilan annuel.", "Votre intensité énergétique, vos émissions et les pistes d’amélioration, sur une page.")],
    "why_h2": "Pourquoi nous la confier",
    "why": ["Vous n’avez plus à y penser : rappel chaque printemps, dépôt avant l’échéance.",
            "Des ingénieurs lisent vos données, pas seulement un formulaire.",
            "Si votre bâtiment consomme 1 GWh et plus par année, nous vérifions du même coup son admissibilité à l’analyse énergétique remboursée par Hydro-Québec.",
            "Prix fixe annuel par bâtiment, tarif de portefeuille pour plusieurs immeubles."],
}
FR_DIVULG_FAQ = [
    ("Mon immeuble de 30 logements est-il visé?", "Oui. Le règlement s’applique aux immeubles résidentiels de 25 logements et plus, ainsi qu’aux bâtiments de 2 000 m² et plus."),
    ("Quelle est la date limite?", "Le 30 juin de chaque année, pour la consommation de l’année civile précédente."),
    ("Je n’ai pas accès aux compteurs de mes locataires. Comment faire?", "La déclaration vise la consommation de tout le bâtiment. Les distributeurs d’énergie offrent un transfert de données agrégées; nous nous occupons de la demande."),
    ("Que fait la Ville de ces données?", "Elle compare les bâtiments et leur attribue une cote d’émissions de GES. Des seuils de performance sont annoncés pour les prochaines années."),
    ("Quel lien avec l’analyse énergétique d’Hydro-Québec?", "Les mêmes données servent à vérifier si votre bâtiment atteint 1 GWh par année, le seuil pour une analyse remboursée jusqu’à 60 000 $."),
]
EN_DIVULG = {
    "crumb": "Energy and GHG disclosure",
    "eyebrow": "City of Montréal · By-law 21-042 · Large buildings",
    "h1": "Annual energy and GHG disclosure: we handle it for you",
    "lead": "In Montréal, owners of buildings of 2,000 m² or more, or with 25 or more dwellings, must report the building’s energy consumption to the City every year by June 30. We gather the data, set up your file in ENERGY STAR Portfolio Manager and submit it on time.",
    "who_h2": "Who is covered",
    "who": ["Commercial and institutional buildings of 2,000 m² (21,528 sq ft) or more.",
            "Residential buildings with 25 or more dwellings.",
            "The report covers monthly consumption for the whole building, from January 1 to December 31 of the previous year.",
            "Some industrial-use buildings are excluded; we check your situation."],
    "callout": "<b>An obligation that comes back every year.</b> The City compares buildings and assigns each a rating; performance thresholds are planned under the Climate Plan. A well-built report is also the starting point for an energy analysis reimbursed by Hydro-Québec.",
    "includes_h2": "Our turnkey service",
    "includes": [("Applicability check.", "Floor area, number of dwellings and use: we confirm whether your building is covered."),
                 ("Data collection.", "Transfer of Hydro-Québec and Énergir data, and other energy sources, for every meter in the building."),
                 ("ENERGY STAR Portfolio Manager file.", "Creation or update of the building profile, validation of areas and uses."),
                 ("Quality control by an engineer.", "Missing meters, incomplete months and abnormal variances caught before submission."),
                 ("Submission to the City before June 30.", "With written confirmation of filing."),
                 ("Annual summary.", "Your energy intensity, emissions and improvement leads, on one page.")],
    "why_h2": "Why hand it to us",
    "why": ["You no longer have to think about it: a reminder every spring, filing before the deadline.",
            "Engineers read your data, not just a form.",
            "If your building uses 1 GWh or more a year, we check at the same time whether it qualifies for the energy analysis reimbursed by Hydro-Québec.",
            "Fixed annual price per building, portfolio rate for several buildings."],
}
EN_DIVULG_FAQ = [
    ("Is my 30-unit building covered?", "Yes. The by-law applies to residential buildings with 25 or more dwellings, and to buildings of 2,000 m² or more."),
    ("What is the deadline?", "June 30 of each year, for the previous calendar year’s consumption."),
    ("I have no access to my tenants’ meters. What do I do?", "The report covers whole-building consumption. Energy distributors offer an aggregated data transfer; we take care of the request."),
    ("What does the City do with the data?", "It compares buildings and assigns each a GHG emissions rating. Performance thresholds have been announced for the coming years."),
    ("How does this relate to Hydro-Québec’s energy analysis?", "The same data shows whether your building reaches 1 GWh a year, the threshold for an analysis reimbursed up to $60,000."),
]

# ------------------------------------------------------------------ Condominiums (Loi 16): reserve fund study and maintenance log
# Rules from the Règlement établissant diverses règles en matière de copropriété divise, in force August 14, 2025.
FR_FONDS = {
    "crumb": "Étude du fonds de prévoyance",
    "eyebrow": "Copropriété · Loi 16 · Règlement en vigueur depuis le 14 août 2025",
    "h1": "Étude du fonds de prévoyance : combien votre syndicat doit mettre de côté, et quand",
    "lead": "Depuis août 2025, tous les syndicats de copropriété doivent obtenir une étude du fonds de prévoyance, puis la refaire tous les 5 ans. Les syndicats existants ont jusqu’en août 2028 pour la première. Nos ingénieurs inspectent l’immeuble, chiffrent les remplacements sur 25 ans et vous remettent des scénarios de cotisation que l’assemblée peut adopter.",
    "who_h2": "Ce que le règlement exige",
    "who": ["Tous les syndicats de copropriété divise, peu importe leur taille.",
            "Première étude au plus tard trois ans et un jour après le 14 août 2025, soit en août 2028; ensuite tous les 5 ans.",
            "Étude fondée sur le carnet d’entretien et sur un horizon de 25 ans.",
            "Réalisée par un membre d’un ordre professionnel reconnu, sans lien avec la copropriété ou ses occupants.",
            "Après l’étude, le conseil fixe les cotisations dans les 30 jours suivant l’assemblée annuelle; un fonds insuffisant doit être renfloué en 10 ans au plus."],
    "callout": "<b>N’attendez pas 2028.</b> Les professionnels admissibles seront débordés à l’approche de l’échéance, et une étude faite tôt étale les hausses de cotisation sur plus d’années. Les acheteurs et les prêteurs demandent déjà ces documents.",
    "includes_h2": "Notre démarche",
    "includes": [("Revue documentaire.", "Déclaration de copropriété, plans, états financiers, factures de travaux et rapports existants."),
                 ("Inspection de l’immeuble.", "Toiture, enveloppe, structure, stationnement, mécanique, électricité et aménagements extérieurs des parties communes."),
                 ("Inventaire des composantes.", "État, durée de vie restante et coût de remplacement de chaque élément."),
                 ("Projection sur 25 ans.", "Calendrier des travaux majeurs et flux de trésorerie du fonds, année par année."),
                 ("Scénarios de cotisation.", "Deux ou trois options, de la mise à niveau rapide à l’étalement sur 10 ans."),
                 ("Présentation à l’assemblée.", "Nous expliquons les conclusions aux copropriétaires et répondons à leurs questions.")],
    "why_h2": "Pourquoi GNS Inspect",
    "why": ["Des ingénieurs en structure, en enveloppe et en mécanique : les coûts viennent de gens qui conçoivent et surveillent ces travaux.",
            "Carnet d’entretien et étude du fonds produits ensemble, à partir de la même inspection.",
            "Vos vérifications Loi 122 (façades et stationnement) sont intégrées au calendrier, pas traitées à part.",
            "Prix fixe selon la taille de l’immeuble, confirmé par écrit."],
}
FR_FONDS_FAQ = [
    ("Notre petit immeuble de 6 unités est-il visé?", "Oui. Le règlement s’applique à tous les syndicats. Les petites copropriétés bénéficient seulement d’une révision du carnet d’entretien tous les 10 ans plutôt que tous les 5 ans."),
    ("Faut-il le carnet d’entretien avant l’étude?", "L’étude s’appuie sur le carnet. Nous produisons les deux ensemble, ce qui coûte moins cher qu’en deux mandats."),
    ("Que se passe-t-il si le fonds est insuffisant?", "Le conseil doit ajuster les cotisations annuelles et dispose d’au plus 10 ans pour renflouer le fonds. Nos scénarios montrent l’effet sur chaque fraction."),
    ("Qui peut signer l’étude?", "Un membre de l’Ordre des ingénieurs, des architectes, des technologues professionnels, des évaluateurs agréés ou des CPA, indépendant de la copropriété."),
    ("Combien de temps faut-il?", "De quatre à huit semaines selon la taille de l’immeuble et la disponibilité des documents."),
]
EN_FONDS = {
    "crumb": "Reserve fund study",
    "eyebrow": "Condominiums · Bill 16 · Regulation in force since August 14, 2025",
    "h1": "Reserve fund study: how much your syndicate must set aside, and when",
    "lead": "Since August 2025, every condominium syndicate must obtain a reserve (contingency) fund study, then renew it every 5 years. Existing syndicates have until August 2028 for the first one. Our engineers inspect the building, cost the replacements over 25 years and give you contribution scenarios the assembly can adopt.",
    "who_h2": "What the regulation requires",
    "who": ["Every divided co-ownership syndicate, whatever its size.",
            "First study no later than three years and one day after August 14, 2025, meaning August 2028; then every 5 years.",
            "Study based on the maintenance log and a 25-year horizon.",
            "Prepared by a member of a recognized professional order with no tie to the co-ownership or its occupants.",
            "After the study, the board sets contributions within 30 days of the annual assembly; an underfunded reserve must be replenished within 10 years at most."],
    "callout": "<b>Don’t wait for 2028.</b> Eligible professionals will be swamped as the deadline approaches, and an early study spreads contribution increases over more years. Buyers and lenders already ask for these documents.",
    "includes_h2": "Our process",
    "includes": [("Document review.", "Declaration of co-ownership, drawings, financial statements, work invoices and existing reports."),
                 ("Building inspection.", "Roof, envelope, structure, parking, mechanical, electrical and exterior works in the common portions."),
                 ("Component inventory.", "Condition, remaining service life and replacement cost of each element."),
                 ("25-year projection.", "Schedule of major work and the fund’s cash flow, year by year."),
                 ("Contribution scenarios.", "Two or three options, from fast catch-up to spreading over 10 years."),
                 ("Presentation to the assembly.", "We explain the findings to co-owners and answer their questions.")],
    "why_h2": "Why GNS Inspect",
    "why": ["Structural, envelope and mechanical engineers: the costs come from people who design and oversee this work.",
            "Maintenance log and reserve fund study produced together, from the same inspection.",
            "Your Bill 122 verifications (façades and parking) are built into the schedule, not handled separately.",
            "Fixed price based on building size, confirmed in writing."],
}
EN_FONDS_FAQ = [
    ("Is our small 6-unit building covered?", "Yes. The regulation applies to every syndicate. Small co-ownerships only benefit from a maintenance-log review every 10 years instead of every 5."),
    ("Do we need the maintenance log before the study?", "The study relies on the log. We produce both together, which costs less than two separate mandates."),
    ("What if the fund is insufficient?", "The board must adjust annual contributions and has at most 10 years to replenish the fund. Our scenarios show the effect on each fraction."),
    ("Who can sign the study?", "A member of the orders of engineers, architects, professional technologists, chartered appraisers or CPAs, independent of the co-ownership."),
    ("How long does it take?", "Four to eight weeks depending on building size and document availability."),
]
FR_CARNET = {
    "crumb": "Carnet d’entretien",
    "eyebrow": "Copropriété · Loi 16 · Règlement en vigueur depuis le 14 août 2025",
    "h1": "Carnet d’entretien de votre copropriété : le plan de 25 ans exigé par la loi",
    "lead": "Tous les syndicats doivent maintenant tenir un carnet d’entretien établi par un professionnel : l’inventaire des parties communes, leur état, et le calendrier des entretiens, réparations majeures et remplacements des 25 prochaines années. Nos ingénieurs le produisent après une visite complète de l’immeuble.",
    "who_h2": "Ce que le règlement exige",
    "who": ["Tous les syndicats de copropriété divise; les syndicats existants ont jusqu’en août 2028 pour l’obtenir.",
            "Établi par un membre de l’Ordre des ingénieurs, des architectes, des technologues professionnels ou des évaluateurs agréés, indépendant de la copropriété.",
            "Visite des lieux obligatoire à chaque établissement ou révision.",
            "Mise à jour par le conseil au moins une fois par année.",
            "Révision par un professionnel tous les 5 ans (10 ans pour les copropriétés de 8 parties privatives ou moins et les immeubles d’au plus 3 étages hors sol)."],
    "callout": "<b>Le carnet est la base de tout le reste.</b> L’étude du fonds de prévoyance s’appuie sur son calendrier de 25 ans, et l’attestation que le syndicat doit remettre à un vendeur dans les 15 jours en reprend les travaux prévus.",
    "includes_h2": "Ce que contient notre carnet",
    "includes": [("Inventaire des parties communes.", "Chaque composante décrite, localisée et photographiée."),
                 ("État et durée de vie.", "Constat d’ingénieur après visite : ce qui est en bon état, ce qui est à surveiller, ce qui est à remplacer."),
                 ("Programme d’entretien.", "Les entretiens périodiques, leur fréquence et qui doit les faire."),
                 ("Calendrier sur 25 ans.", "Réparations majeures et remplacements, avec une estimation de coût pour chacun."),
                 ("Obligations réglementaires intégrées.", "Vérifications des façades et du stationnement (Loi 122), ascenseurs, systèmes d’alarme incendie."),
                 ("Format prêt à tenir à jour.", "Un registre que le conseil ou le gestionnaire peut mettre à jour chaque année sans nous.")],
    "why_h2": "Pourquoi GNS Inspect",
    "why": ["Une firme d’ingénierie qui fait aussi les vérifications Loi 122 : un seul calendrier pour toutes vos obligations.",
            "Carnet et étude du fonds de prévoyance livrés ensemble.",
            "Rappel avant chaque échéance de révision.",
            "Prix fixe confirmé par écrit."],
}
FR_CARNET_FAQ = [
    ("Quelle différence entre le carnet d’entretien et l’étude du fonds de prévoyance?", "Le carnet dit quoi faire et quand sur l’immeuble. L’étude dit combien il faut cotiser pour le payer. La seconde se calcule à partir du premier."),
    ("Notre gestionnaire tient déjà un registre. Est-ce suffisant?", "Non. Le carnet doit être établi et révisé par un membre d’un ordre professionnel reconnu, après une visite des lieux. Votre registre nous sert de point de départ."),
    ("À quelle fréquence faut-il le réviser?", "Mise à jour annuelle par le conseil, et révision par un professionnel tous les 5 ans, ou 10 ans pour les petites copropriétés visées par l’exception."),
    ("Que doit contenir l’attestation remise lors d’une vente?", "Entre autres, le solde du fonds de prévoyance, les travaux majeurs réalisés et ceux prévus sur 10 ans. Un carnet à jour permet de la produire dans le délai de 15 jours."),
]
EN_CARNET = {
    "crumb": "Maintenance log",
    "eyebrow": "Condominiums · Bill 16 · Regulation in force since August 14, 2025",
    "h1": "Your condominium’s maintenance log: the 25-year plan the law requires",
    "lead": "Every syndicate must now keep a maintenance log prepared by a professional: an inventory of the common portions, their condition, and the schedule of maintenance, major repairs and replacements for the next 25 years. Our engineers produce it after a full site visit.",
    "who_h2": "What the regulation requires",
    "who": ["Every divided co-ownership syndicate; existing syndicates have until August 2028 to obtain one.",
            "Prepared by a member of the orders of engineers, architects, professional technologists or chartered appraisers, independent of the co-ownership.",
            "A site visit is mandatory each time it is prepared or revised.",
            "Updated by the board at least once a year.",
            "Reviewed by a professional every 5 years (10 years for co-ownerships with 8 or fewer private portions and buildings of at most 3 above-ground storeys)."],
    "callout": "<b>The log is the basis for everything else.</b> The reserve fund study relies on its 25-year schedule, and the attestation the syndicate must give a seller within 15 days draws on its planned work.",
    "includes_h2": "What our log contains",
    "includes": [("Inventory of the common portions.", "Each component described, located and photographed."),
                 ("Condition and service life.", "An engineer’s finding after the visit: what is sound, what to watch, what to replace."),
                 ("Maintenance program.", "Periodic maintenance, its frequency and who should do it."),
                 ("25-year schedule.", "Major repairs and replacements, each with a cost estimate."),
                 ("Regulatory obligations built in.", "Façade and parking verifications (Bill 122), elevators, fire alarm systems."),
                 ("A format you can keep current.", "A register the board or manager can update every year without us.")],
    "why_h2": "Why GNS Inspect",
    "why": ["An engineering firm that also does Bill 122 verifications: one schedule for all your obligations.",
            "Maintenance log and reserve fund study delivered together.",
            "A reminder before each review deadline.",
            "Fixed price confirmed in writing."],
}
EN_CARNET_FAQ = [
    ("What is the difference between the maintenance log and the reserve fund study?", "The log says what to do on the building and when. The study says how much to contribute to pay for it. The second is calculated from the first."),
    ("Our manager already keeps a register. Is that enough?", "No. The log must be prepared and reviewed by a member of a recognized professional order, after a site visit. Your register is our starting point."),
    ("How often must it be reviewed?", "Updated annually by the board, and reviewed by a professional every 5 years, or 10 years for the small co-ownerships covered by the exception."),
    ("What must the attestation given at a sale contain?", "Among other things, the reserve fund balance, major work completed and work planned over 10 years. An up-to-date log lets you produce it within the 15-day deadline."),
]

# ------------------------------------------------------------------ Condominiums: reconstruction value (insurance) and common-expense study
# Art. 1073 C.c.Q. and its regulation: the reconstruction-cost appraisal must be made by a member of the
# Ordre des évaluateurs agréés du Québec, at least every 5 years (in force April 15, 2021).
FR_VALEUR = {
    "crumb": "Valeur de reconstruction",
    "eyebrow": "Copropriété · Assurance du syndicat · Obligatoire tous les 5 ans",
    "h1": "Évaluation de la valeur de reconstruction de votre copropriété, pour l’assurance du syndicat",
    "lead": "Depuis le 15 avril 2021, le syndicat doit faire évaluer le coût de reconstruction de l’immeuble au moins tous les 5 ans, pour que le montant d’assurance couvre une reconstruction complète. Nous réalisons le relevé technique de l’immeuble et coordonnons l’évaluation avec un évaluateur agréé, qui signe le rapport exigé par la loi.",
    "who_h2": "Ce que la loi exige",
    "who": ["Tous les syndicats de copropriété divise doivent assurer l’immeuble à sa valeur de reconstruction.",
            "L’évaluation du coût de reconstruction doit être faite par un membre de l’Ordre des évaluateurs agréés du Québec.",
            "Elle doit être refaite au moins tous les 5 ans.",
            "Le syndicat doit aussi tenir une description des parties privatives (unité de référence) et un fonds d’auto-assurance pour payer les franchises."],
    "callout": "<b>Une évaluation trop basse coûte cher le jour du sinistre.</b> Si le montant assuré est inférieur au coût réel de reconstruction, la différence retombe sur les copropriétaires. Les coûts de construction ayant beaucoup augmenté, une évaluation de plus de 5 ans est presque toujours dépassée.",
    "includes_h2": "Notre démarche",
    "includes": [("Revue documentaire.", "Déclaration de copropriété, plans, police d’assurance en vigueur et dernière évaluation."),
                 ("Relevé technique par nos ingénieurs.", "Superficies, systèmes constructifs, enveloppe, mécanique, électricité, ascenseurs, stationnement et aménagements extérieurs."),
                 ("Parties communes et parties privatives.", "Distinction entre ce que le syndicat doit assurer et les améliorations apportées par les copropriétaires."),
                 ("Évaluation par un évaluateur agréé.", "Coût de reconstruction à neuf, démolition, déblaiement et honoraires professionnels compris; rapport signé par le membre de l’Ordre."),
                 ("Remise au syndicat et à l’assureur.", "Un rapport prêt à transmettre à votre courtier."),
                 ("Rappel avant l’échéance de 5 ans.", "Vous n’avez pas à surveiller la date.")],
    "why_h2": "Pourquoi passer par GNS Inspect",
    "why": ["Une seule visite pour l’évaluation, le carnet d’entretien et l’étude du fonds de prévoyance.",
            "Un relevé fait par des ingénieurs qui connaissent les coûts réels de construction et de réparation.",
            "Un seul interlocuteur pour toutes les obligations de votre syndicat.",
            "Prix fixe confirmé par écrit."],
}
FR_VALEUR_FAQ = [
    ("Un ingénieur peut-il signer l’évaluation?", "Non. La loi réserve l’évaluation du coût de reconstruction aux membres de l’Ordre des évaluateurs agréés du Québec. Nos ingénieurs font le relevé technique; l’évaluateur agréé établit et signe la valeur."),
    ("Quelle différence avec la valeur marchande ou l’évaluation municipale?", "Aucun rapport. La valeur de reconstruction est ce qu’il en coûterait pour rebâtir l’immeuble à neuf aujourd’hui, peu importe son prix sur le marché."),
    ("Notre dernière évaluation date de 2021. Est-elle encore valide?", "Elle arrive à échéance cinq ans après sa date. Si elle date de 2021, elle doit être refaite en 2026."),
    ("Les améliorations des copropriétaires sont-elles incluses?", "Non. Le syndicat assure l’immeuble selon la description des parties privatives; chaque copropriétaire assure ses propres améliorations."),
]
EN_VALEUR = {
    "crumb": "Reconstruction value",
    "eyebrow": "Condominiums · Syndicate insurance · Mandatory every 5 years",
    "h1": "Reconstruction value appraisal of your condominium, for the syndicate’s insurance",
    "lead": "Since April 15, 2021, the syndicate must have the building’s reconstruction cost appraised at least every 5 years, so the insured amount covers a full rebuild. We carry out the technical survey of the building and coordinate the appraisal with a chartered appraiser, who signs the report the law requires.",
    "who_h2": "What the law requires",
    "who": ["Every divided co-ownership syndicate must insure the building for its reconstruction value.",
            "The reconstruction-cost appraisal must be made by a member of the Ordre des évaluateurs agréés du Québec.",
            "It must be redone at least every 5 years.",
            "The syndicate must also keep a description of the private portions (reference unit) and a self-insurance fund to pay deductibles."],
    "callout": "<b>An appraisal that is too low is expensive on the day of a loss.</b> If the insured amount is below the real rebuilding cost, the gap falls on the co-owners. With construction costs up sharply, an appraisal more than 5 years old is almost always out of date.",
    "includes_h2": "Our process",
    "includes": [("Document review.", "Declaration of co-ownership, drawings, current insurance policy and last appraisal."),
                 ("Technical survey by our engineers.", "Areas, construction systems, envelope, mechanical, electrical, elevators, parking and exterior works."),
                 ("Common and private portions.", "Separating what the syndicate must insure from improvements made by co-owners."),
                 ("Appraisal by a chartered appraiser.", "New reconstruction cost including demolition, debris removal and professional fees; report signed by the member of the Order."),
                 ("Delivery to the syndicate and insurer.", "A report ready to send to your broker."),
                 ("Reminder before the 5-year deadline.", "You don’t have to watch the date.")],
    "why_h2": "Why go through GNS Inspect",
    "why": ["One visit for the appraisal, the maintenance log and the reserve fund study.",
            "A survey by engineers who know real construction and repair costs.",
            "One point of contact for all your syndicate’s obligations.",
            "Fixed price confirmed in writing."],
}
EN_VALEUR_FAQ = [
    ("Can an engineer sign the appraisal?", "No. The law reserves the reconstruction-cost appraisal for members of the Ordre des évaluateurs agréés du Québec. Our engineers do the technical survey; the chartered appraiser establishes and signs the value."),
    ("How does this differ from market value or the municipal assessment?", "They are unrelated. Reconstruction value is what it would cost to rebuild the building new today, whatever its market price."),
    ("Our last appraisal dates from 2021. Is it still valid?", "It expires five years after its date. If it dates from 2021, it must be redone in 2026."),
    ("Are co-owners’ improvements included?", "No. The syndicate insures the building according to the description of the private portions; each co-owner insures their own improvements."),
]
FR_CHARGES = {
    "crumb": "Étude des charges communes",
    "eyebrow": "Copropriété · Budget et répartition des frais",
    "h1": "Étude des charges communes : savoir ce que coûte vraiment votre immeuble, et qui doit payer quoi",
    "lead": "Des frais de condo qui grimpent sans explication, des cotisations spéciales à répétition, des copropriétaires qui contestent la facture : une étude des charges communes remet les chiffres à plat. Nos ingénieurs analysent vos dépenses d’exploitation, d’entretien et d’énergie, et vous disent où va l’argent et où il se perd.",
    "who_h2": "Quand la demander",
    "who": ["Avant d’adopter un budget qui prévoit une hausse importante des charges.",
            "Après l’étude du fonds de prévoyance, pour arrimer le budget courant aux cotisations au fonds.",
            "Quand certaines dépenses profitent à une partie seulement des copropriétaires (stationnement, ascenseur, toit-terrasse, parties communes à usage restreint).",
            "Lors d’un changement de gestionnaire ou à la fin de l’administration du promoteur."],
    "callout": "<b>L’énergie est souvent le premier poste à corriger.</b> Chauffage des espaces communs, ventilation du garage, eau chaude centrale : nous chiffrons les économies possibles et vérifions les appuis financiers disponibles pour les réaliser.",
    "includes_h2": "Ce que comprend l’étude",
    "includes": [("Analyse des dépenses.", "Trois à cinq ans d’états financiers et de factures, poste par poste."),
                 ("Comparaison.", "Vos coûts par unité et par mètre carré comparés à ceux d’immeubles semblables."),
                 ("Contrats d’entretien.", "Ascenseurs, mécanique, déneigement, entretien ménager : ce qui est payé, ce qui est réellement fait."),
                 ("Consommation d’énergie et d’eau.", "Profil de consommation des parties communes et pistes d’économie chiffrées."),
                 ("Répartition des dépenses.", "Identification des dépenses liées aux parties communes à usage restreint, à répartir selon la déclaration de copropriété."),
                 ("Budget recommandé.", "Un budget d’exploitation réaliste, arrimé au carnet d’entretien et au fonds de prévoyance.")],
    "why_h2": "Pourquoi GNS Inspect",
    "why": ["Des ingénieurs qui connaissent les systèmes derrière les factures.",
            "Une analyse indépendante : nous ne vendons ni contrats d’entretien ni services de gestion.",
            "Un rapport que le conseil peut présenter tel quel à l’assemblée.",
            "Prix fixe confirmé par écrit."],
}
FR_CHARGES_FAQ = [
    ("L’étude peut-elle modifier la répartition des charges entre copropriétaires?", "Non. La répartition découle de la valeur relative des fractions inscrite dans la déclaration de copropriété; la modifier relève d’un notaire et d’un vote de l’assemblée. L’étude indique ce qui devrait être imputé à qui selon la déclaration existante."),
    ("Est-ce obligatoire?", "Non. C’est un outil de gestion, contrairement au carnet d’entretien et à l’étude du fonds de prévoyance, qui sont exigés par la loi."),
    ("Quelle différence avec l’étude du fonds de prévoyance?", "Le fonds de prévoyance paie les réparations majeures et les remplacements. Les charges communes paient l’exploitation courante. Les deux études se complètent."),
    ("Combien de temps faut-il?", "Trois à six semaines, selon la qualité des documents comptables."),
]
EN_CHARGES = {
    "crumb": "Common-expense study",
    "eyebrow": "Condominiums · Budget and cost allocation",
    "h1": "Common-expense study: know what your building really costs, and who should pay for what",
    "lead": "Condo fees that climb without explanation, repeated special assessments, co-owners disputing the bill: a common-expense study lays the numbers out. Our engineers analyse your operating, maintenance and energy spending and tell you where the money goes and where it is lost.",
    "who_h2": "When to ask for one",
    "who": ["Before adopting a budget with a significant increase in fees.",
            "After the reserve fund study, to align the operating budget with fund contributions.",
            "When some expenses benefit only part of the co-owners (parking, elevator, roof terrace, common portions for restricted use).",
            "At a change of manager or at the end of the developer’s administration."],
    "callout": "<b>Energy is often the first line to fix.</b> Heating of common areas, garage ventilation, central hot water: we cost the possible savings and check the financial assistance available to achieve them.",
    "includes_h2": "What the study includes",
    "includes": [("Expense analysis.", "Three to five years of financial statements and invoices, line by line."),
                 ("Comparison.", "Your costs per unit and per square metre against similar buildings."),
                 ("Maintenance contracts.", "Elevators, mechanical, snow removal, cleaning: what is paid for, what is actually done."),
                 ("Energy and water use.", "Consumption profile of the common portions and costed savings."),
                 ("Expense allocation.", "Identifying expenses tied to common portions for restricted use, to be allocated per the declaration of co-ownership."),
                 ("Recommended budget.", "A realistic operating budget, aligned with the maintenance log and the reserve fund.")],
    "why_h2": "Why GNS Inspect",
    "why": ["Engineers who know the systems behind the invoices.",
            "An independent analysis: we sell neither maintenance contracts nor management services.",
            "A report the board can present to the assembly as is.",
            "Fixed price confirmed in writing."],
}
EN_CHARGES_FAQ = [
    ("Can the study change how fees are split among co-owners?", "No. The split follows the relative value of the fractions set in the declaration of co-ownership; changing it takes a notary and a vote of the assembly. The study shows what should be charged to whom under the existing declaration."),
    ("Is it mandatory?", "No. It is a management tool, unlike the maintenance log and the reserve fund study, which the law requires."),
    ("How does it differ from the reserve fund study?", "The reserve fund pays for major repairs and replacements. Common expenses pay for day-to-day operation. The two studies complement each other."),
    ("How long does it take?", "Three to six weeks, depending on the quality of the accounting records."),
]

# ------------------------------------------------------------------ pages
PAGES = [
    {"key": "merci", "lang": "fr", "type": "thanks", "noindex": True,
     "title": "Demande reçue | GNS Inspect", "meta": "Votre demande de soumission a été reçue.",
     "content": {"h1": "Demande reçue. Merci.", "lead": "Un ingénieur vous répondra dans les 24 heures ouvrables avec un prix fixe confirmé par écrit.",
                 "body": "<p>Si votre situation est urgente (condition dangereuse, chute de matériaux, avis de la Ville ou de la RBQ), appelez-nous directement au <a href='tel:+15149652842'>514-965-2842</a>.</p><p>En attendant, rassemblez si possible : l’année de construction, le dernier rapport de vérification et le registre d’entretien de l’immeuble. Cela accélère la soumission.</p>"}},
    {"key": "merci", "lang": "en", "type": "thanks", "noindex": True,
     "title": "Request received | GNS Inspect", "meta": "Your quote request has been received.",
     "content": {"h1": "Request received. Thank you.", "lead": "An engineer will get back to you within 24 business hours with a fixed price confirmed in writing.",
                 "body": "<p>If your situation is urgent (dangerous condition, falling material, notice from the City or the RBQ), call us directly at <a href='tel:+15149652842'>514-965-2842</a>.</p><p>In the meantime, gather if you can: the year of construction, the last verification report and the building’s maintenance register. It speeds up the quote.</p>"}},
    {"key": "index", "lang": "fr", "type": "home",
     "title": "Inspection de façades et stationnements Loi 122 | GNS Inspect",
     "meta": "Vérifications de façades (5 étages et +) et de stationnements étagés exigées par la Loi 122 à Montréal. Rapport signé par un ingénieur, soumission en 24 h.",
     "content": FR_HOME},
    {"key": "index", "lang": "en", "type": "home",
     "title": "Bill 122 Façade and Parking Inspections Montréal | GNS Inspect",
     "meta": "Engineering firm specialized in the façade (5+ storeys) and multi-level parking verifications required by Bill 122. Engineer-signed report, quote within 24 h.",
     "content": EN_HOME},

    {"key": "facades", "lang": "fr", "type": "service",
     "title": "Inspection de façades Loi 122 à Montréal | GNS Inspect",
     "meta": "Vérification quinquennale des façades de 5 étages et plus à Montréal. Rapport d’ingénieur conforme au Code de sécurité (Loi 122). Soumission en 24 h.",
     "service_name": "Inspection de façades Loi 122", "faq": FR_FACADES_FAQ, "content": FR_FACADES},
    {"key": "facades", "lang": "en", "type": "service",
     "title": "Bill 122 Façade Inspection in Montréal | GNS Inspect",
     "meta": "Five-year verification of façades on buildings of 5+ storeys, engineer-signed report compliant with Québec’s Safety Code. Quote within 24 h.",
     "service_name": "Bill 122 Façade Inspection", "faq": EN_FACADES_FAQ, "content": EN_FACADES},

    {"key": "stationnements", "lang": "fr", "type": "service",
     "title": "Inspection de stationnement Loi 122 à Montréal | GNS Inspect",
     "meta": "Vérification annuelle et vérification approfondie quinquennale de votre stationnement souterrain ou aérien par un ingénieur. Rapport conforme à la RBQ.",
     "service_name": "Inspection de stationnement étagé Loi 122", "faq": FR_STAT_FAQ, "content": FR_STAT},
    {"key": "stationnements", "lang": "en", "type": "service",
     "title": "Bill 122 Parking Garage Inspection Montréal | GNS Inspect",
     "meta": "Annual check and five-year in-depth engineer verification of your underground or above-grade parking structure. RBQ-compliant report.",
     "service_name": "Bill 122 Parking Garage Inspection", "faq": EN_STAT_FAQ, "content": EN_STAT},

    {"key": "analyse", "lang": "fr", "type": "service",
     "title": "Analyse énergétique remboursée par Hydro-Québec | GNS Inspect",
     "meta": "Bâtiment de 1 GWh et plus par année : analyse énergétique par des ingénieurs, remboursée jusqu’à 60 000 $ par le programme Solutions efficaces d’Hydro-Québec.",
     "service_name": "Analyse énergétique (programme Solutions efficaces)", "faq": FR_ANALYSE_FAQ, "content": FR_ANALYSE},
    {"key": "analyse", "lang": "en", "type": "service",
     "title": "Energy Analysis Reimbursed by Hydro-Québec | GNS Inspect",
     "meta": "Buildings using 1 GWh or more per year: an engineering energy analysis reimbursed up to $60,000 under Hydro-Québec’s Solutions efficaces program.",
     "service_name": "Energy analysis (Solutions efficaces program)", "faq": EN_ANALYSE_FAQ, "content": EN_ANALYSE},

    {"key": "mli", "lang": "fr", "type": "service",
     "title": "Audit énergétique APH Select (SCHL) à Montréal | GNS Inspect",
     "meta": "Audit, modélisation et rapport énergétique pour APH Select (MLI Select) de la SCHL : multilogements existants et neufs. Signé par un ingénieur.",
     "service_name": "Audit énergétique APH Select (SCHL)", "faq": FR_MLI_FAQ, "content": FR_MLI},
    {"key": "mli", "lang": "en", "type": "service",
     "title": "MLI Select Energy Audit (CMHC) in Montréal | GNS Inspect",
     "meta": "Energy audit, modelling and report for CMHC’s MLI Select program: existing and new multi-unit rental buildings. Signed by an engineer.",
     "service_name": "MLI Select energy audit (CMHC)", "faq": EN_MLI_FAQ, "content": EN_MLI},
    {"key": "divulgation", "lang": "fr", "type": "service",
     "title": "Divulgation énergie et GES Montréal (21-042) | GNS Inspect",
     "meta": "Bâtiments de 2 000 m² et plus ou de 25 logements et plus à Montréal : nous préparons et déposons votre divulgation énergétique annuelle avant le 30 juin.",
     "service_name": "Divulgation annuelle énergie et GES (Règlement 21-042)", "faq": FR_DIVULG_FAQ, "content": FR_DIVULG},
    {"key": "divulgation", "lang": "en", "type": "service",
     "title": "Montréal Energy and GHG Disclosure (21-042) | GNS Inspect",
     "meta": "Montréal buildings of 2,000 m² or more, or 25+ dwellings: we prepare and file your annual energy consumption disclosure before June 30.",
     "service_name": "Annual energy and GHG disclosure (By-law 21-042)", "faq": EN_DIVULG_FAQ, "content": EN_DIVULG},

    {"key": "fonds", "lang": "fr", "type": "service",
     "title": "Étude du fonds de prévoyance (Loi 16) à Montréal | GNS Inspect",
     "meta": "Étude du fonds de prévoyance exigée par la Loi 16 : inspection, projection sur 25 ans et scénarios de cotisation par des ingénieurs. Échéance août 2028.",
     "service_name": "Étude du fonds de prévoyance (Loi 16)", "faq": FR_FONDS_FAQ, "content": FR_FONDS},
    {"key": "fonds", "lang": "en", "type": "service",
     "title": "Reserve Fund Study (Bill 16) in Montréal | GNS Inspect",
     "meta": "Reserve fund study required by Bill 16: inspection, 25-year projection and contribution scenarios by engineers. August 2028 deadline.",
     "service_name": "Reserve fund study (Bill 16)", "faq": EN_FONDS_FAQ, "content": EN_FONDS},
    {"key": "carnet", "lang": "fr", "type": "service",
     "title": "Carnet d’entretien de copropriété (Loi 16) | GNS Inspect",
     "meta": "Carnet d’entretien de copropriété établi par des ingénieurs : inventaire, état des composantes et calendrier de 25 ans. Obligatoire d’ici août 2028.",
     "service_name": "Carnet d’entretien de copropriété (Loi 16)", "faq": FR_CARNET_FAQ, "content": FR_CARNET},
    {"key": "carnet", "lang": "en", "type": "service",
     "title": "Condominium Maintenance Log (Bill 16) | GNS Inspect",
     "meta": "Condominium maintenance log prepared by engineers: inventory, component condition and 25-year schedule. Mandatory for every syndicate by August 2028.",
     "service_name": "Condominium maintenance log (Bill 16)", "faq": EN_CARNET_FAQ, "content": EN_CARNET},

    {"key": "valeur", "lang": "fr", "type": "service",
     "title": "Valeur de reconstruction de copropriété | GNS Inspect",
     "meta": "Coût de reconstruction de votre copropriété, obligatoire tous les 5 ans : relevé technique par des ingénieurs, rapport signé par un évaluateur agréé.",
     "service_name": "Évaluation de la valeur de reconstruction (copropriété)", "faq": FR_VALEUR_FAQ, "content": FR_VALEUR},
    {"key": "valeur", "lang": "en", "type": "service",
     "title": "Condominium Reconstruction Value Appraisal | GNS Inspect",
     "meta": "Reconstruction-cost appraisal of your condominium, mandatory every 5 years: technical survey by engineers and a report signed by a chartered appraiser.",
     "service_name": "Reconstruction value appraisal (condominium)", "faq": EN_VALEUR_FAQ, "content": EN_VALEUR},
    {"key": "charges", "lang": "fr", "type": "service",
     "title": "Étude des charges communes de copropriété | GNS Inspect",
     "meta": "Étude des charges communes : analyse des dépenses, des contrats d’entretien et de l’énergie de votre copropriété par des ingénieurs, avec un budget recommandé.",
     "service_name": "Étude des charges communes (copropriété)", "faq": FR_CHARGES_FAQ, "content": FR_CHARGES},
    {"key": "charges", "lang": "en", "type": "service",
     "title": "Condominium Common-Expense Study | GNS Inspect",
     "meta": "Common-expense study: engineers analyse your condominium’s spending, maintenance contracts and energy use, and recommend a budget.",
     "service_name": "Common-expense study (condominium)", "faq": EN_CHARGES_FAQ, "content": EN_CHARGES},

    {"key": "services", "lang": "fr", "type": "hub",
     "title": "Services d’ingénierie du bâtiment à Montréal | GNS Inspect",
     "meta": "Inspections pré-achat, expertise, structure, CVAC, évaluations environnementales Phase I-II-III, copropriété et énergie. Équipe d’ingénieurs à Montréal.",
     "content": {"crumb": "Services d’ingénierie", "h1": "Une suite complète de services d’ingénierie du bâtiment", "lead": "Inspections, expertise, structure, mécanique du bâtiment, environnement et copropriété : une seule équipe d’ingénieurs, de l’inspection jusqu’à la surveillance des travaux."}},
    {"key": "services", "lang": "en", "type": "hub",
     "title": "Building Engineering Services in Montréal | GNS Inspect",
     "meta": "Pre-purchase inspections, expert reports, structural and HVAC design, Phase I-II-III environmental assessments, condo and energy studies. Montréal engineers.",
     "content": {"crumb": "Engineering services", "h1": "A full suite of building engineering services", "lead": "Inspections, expertise, structural, building mechanical, environmental and condominium services: one engineering team, from inspection through construction oversight."}},

    {"key": "confidentialite", "lang": "fr", "type": "simple",
     "title": "Politique de confidentialité | GNS Inspect",
     "meta": "Comment GNS Inspect recueille, utilise et protège vos renseignements personnels, et comment exercer vos droits d’accès, de rectification et de retrait.",
     "content": {"crumb": "Confidentialité", "h1": "Politique de confidentialité", "lead": "Quels renseignements nous recueillons, pourquoi, et comment exercer vos droits.", "body": FR_PRIVACY_BODY}},
    {"key": "confidentialite", "lang": "en", "type": "simple",
     "title": "Privacy Policy | GNS Inspect",
     "meta": "How GNS Inspect collects, uses and protects your personal information, and how to exercise your rights of access, correction and withdrawal.",
     "content": {"crumb": "Privacy", "h1": "Privacy policy", "lead": "What information we collect, why, and how to exercise your rights.", "body": EN_PRIVACY_BODY}},
    {"key": "contact", "lang": "fr", "type": "simple",
     "title": "Nous joindre | GNS Inspect",
     "meta": "Joignez un ingénieur de GNS Inspect : 514-965-2842, info@gnsinspect.ca. Montréal, Laval, Rive-Sud, Rive-Nord.",
     "content": {"crumb": "Contact", "h1": "Nous joindre", "lead": "Une question sur votre obligation Loi 122? Un ingénieur vous répond.", "body": FR_CONTACT_BODY}},
    {"key": "contact", "lang": "en", "type": "simple",
     "title": "Contact | GNS Inspect",
     "meta": "Reach a GNS Inspect engineer: 514-965-2842, info@gnsinspect.ca. Montréal, Laval, South Shore, North Shore.",
     "content": {"crumb": "Contact", "h1": "Contact us", "lead": "A question about your Bill 122 obligation? An engineer answers.", "body": EN_CONTACT_BODY}},
]


# ------------------------------------------------------------------ full service suite
# Each category becomes a page in both languages (slug per language) and a card on the
# services hub and homepage.
CATEGORIES = [
    {"key": "inspections-immeubles",
     "slug": {"fr": "inspection-immeuble-prealable-achat-financement", "en": "building-inspection-pre-purchase-financing"},
     "fr": {"title": "Inspections d’immeubles", "card": "Pré-achat, pré-vente, financement et rapport d’état d’immeuble, par un ingénieur.",
            "h1": "Inspection d’immeuble pré-achat, pré-vente et pour financement",
            "lead": "Avant d’acheter, de vendre ou de refinancer un immeuble, un rapport d’ingénieur vous donne l’état réel de la structure, de l’enveloppe et des systèmes, ainsi que le budget des travaux à prévoir.",
            "for": ["Acheteurs et vendeurs d’immeubles résidentiels, multilogements et commerciaux", "Prêteurs et assureurs exigeant un rapport d’ingénieur", "Syndicats et gestionnaires préparant un plan de travaux"],
            "items": [("Inspection pré-achat", "Structure, enveloppe, toiture, fondations, plomberie, électricité, CVAC; estimation des travaux à court et moyen terme."),
                      ("Inspection pré-vente", "Identifier et documenter les défauts avant la mise en marché pour éviter les renégociations."),
                      ("Inspection pour financement", "Rapport d’état d’immeuble au format exigé par les prêteurs (Banque Scotia, Banque Nationale, Banque Laurentienne, First National, CIBC)."),
                      ("Inspection de toiture", "État des membranes, solins, drains et parapets; durée de vie résiduelle."),
                      ("Thermographie et drone", "Relevés infrarouges de l’enveloppe et inspection par drone des toitures et façades."),
                      ("Caméra de drain et de conduits", "Inspection vidéo des drains de fondation et des conduits de ventilation.")],
            "meta": "Inspection d’immeuble par un ingénieur à Montréal : pré-achat, pré-vente, financement, toiture, thermographie, drone. Rapport accepté par les prêteurs."},
     "en": {"title": "Building inspections", "card": "Pre-purchase, pre-sale, financing and property condition reports, by an engineer.",
            "h1": "Pre-purchase, pre-sale and financing building inspections",
            "lead": "Before buying, selling or refinancing a building, an engineer’s report gives you the true condition of the structure, envelope and systems, and the budget for the work ahead.",
            "for": ["Buyers and sellers of residential, multi-unit and commercial buildings", "Lenders and insurers requiring an engineer’s report", "Syndicates and managers preparing a capital plan"],
            "items": [("Pre-purchase inspection", "Structure, envelope, roof, foundations, plumbing, electrical, HVAC; short- and medium-term work estimate."),
                      ("Pre-sale inspection", "Identify and document defects before listing to avoid renegotiation."),
                      ("Financing inspection", "Property condition report in the format lenders require (Scotiabank, National Bank, Laurentian Bank, First National, CIBC)."),
                      ("Roof inspection", "Membranes, flashings, drains and parapets; remaining service life."),
                      ("Thermography and drone", "Infrared envelope surveys and drone inspection of roofs and façades."),
                      ("Drain and duct camera", "Video inspection of foundation drains and ventilation ducts.")],
            "meta": "Engineer building inspection in Montréal: pre-purchase, pre-sale, financing, roof, thermography, drone. Reports accepted by lenders."}},

    {"key": "expertise",
     "slug": {"fr": "expertise-ingenierie-vices-caches-infiltration", "en": "engineering-expertise-latent-defects-water-infiltration"},
     "fr": {"title": "Expertise et litiges", "card": "Vices cachés, infiltrations d’eau, ocre ferreuse, pyrite : rapports d’expert recevables en cour.",
            "h1": "Expertise d’ingénierie : vices cachés, infiltrations et litiges",
            "lead": "Quand un défaut apparaît après l’achat ou qu’un entrepreneur conteste sa responsabilité, un rapport d’expertise signé par un ingénieur établit la cause, la gravité et le coût de correction.",
            "for": ["Propriétaires et acheteurs confrontés à un vice caché", "Avocats et assureurs ayant besoin d’un témoin expert", "Syndicats en litige avec un constructeur ou un entrepreneur"],
            "items": [("Vices cachés", "Diagnostic, chronologie, lien avec la vente, estimation des correctifs."),
                      ("Infiltration d’eau", "Origine de l’eau (toiture, enveloppe, fondations, plomberie), essais d’arrosage, recommandations."),
                      ("Ocre ferreuse et pyrite", "Échantillonnage, analyse en laboratoire, solutions de drainage ou de remplacement de dalle."),
                      ("Qualité de l’eau et de l’air", "Moisissures, amiante, radon, eau potable : prélèvements et interprétation."),
                      ("Expertise légale", "Rapport conforme aux exigences des tribunaux, témoignage d’expert, contre-expertise."),
                      ("Surveillance de correctifs", "Vérification que les travaux de réparation règlent la cause et non le symptôme.")],
            "meta": "Expertise d’ingénieur à Montréal : vices cachés, infiltration d’eau, ocre ferreuse, pyrite, moisissures. Rapports d’expert pour litiges et assurances."},
     "en": {"title": "Expertise and litigation", "card": "Latent defects, water infiltration, iron ochre, pyrite: expert reports that stand up in court.",
            "h1": "Engineering expertise: latent defects, water infiltration and litigation",
            "lead": "When a defect appears after purchase or a contractor disputes liability, an engineer-signed expert report establishes cause, severity and the cost to correct.",
            "for": ["Owners and buyers facing a latent defect", "Lawyers and insurers needing an expert witness", "Syndicates in dispute with a builder or contractor"],
            "items": [("Latent defects", "Diagnosis, timeline, link to the sale, correction estimate."),
                      ("Water infiltration", "Source of water (roof, envelope, foundations, plumbing), water testing, recommendations."),
                      ("Iron ochre and pyrite", "Sampling, laboratory analysis, drainage or slab replacement solutions."),
                      ("Water and air quality", "Mould, asbestos, radon, potable water: sampling and interpretation."),
                      ("Legal expertise", "Court-compliant reports, expert testimony, counter-expertise."),
                      ("Repair oversight", "Verifying that repairs fix the cause, not the symptom.")],
            "meta": "Engineering expertise in Montréal: latent defects, water infiltration, iron ochre, pyrite, mould. Expert reports for litigation and insurance."}},

    {"key": "structure",
     "slug": {"fr": "ingenierie-structure-plans-calculs", "en": "structural-engineering-design-drawings"},
     "fr": {"title": "Ingénierie de structure", "card": "Plans, calculs et dessins d’atelier en acier, bois, béton et maçonnerie; surveillance de chantier.",
            "h1": "Ingénierie de structure : conception, calculs et surveillance",
            "lead": "Renforcement, retrait de colonne ou de mur porteur, ajout d’étage, réparation de balcons ou de dalle de stationnement : nos ingénieurs conçoivent, calculent et signent les plans, puis surveillent les travaux.",
            "for": ["Entrepreneurs et promoteurs ayant besoin d’un ingénieur en structure", "Propriétaires planifiant une rénovation structurale", "Fabricants exigeant des dessins d’atelier signés"],
            "items": [("Plans et calculs de structure", "Acier, bois, béton, maçonnerie; conformité au Code de construction du Québec."),
                      ("Modifications structurales", "Retrait de murs porteurs et de colonnes, transferts de charge, ouvertures, mezzanines."),
                      ("Réparation de béton et de maçonnerie", "Balcons, dalles de stationnement, parapets, attaches de maçonnerie : devis et plans de réparation."),
                      ("Dessins d’atelier", "Fabrication et installation : acier, aluminium, panneaux, enveloppe."),
                      ("Équipements en toiture", "Renforcement de structure pour unités CVAC, panneaux solaires et équipements lourds."),
                      ("Surveillance de chantier", "Visites, rapports de surveillance et attestation de conformité pour la municipalité et l’assureur.")],
            "meta": "Ingénieur en structure à Montréal : plans et calculs acier, bois, béton, maçonnerie; retrait de mur porteur; dessins d’atelier; surveillance de chantier."},
     "en": {"title": "Structural engineering", "card": "Design, calculations and shop drawings in steel, wood, concrete and masonry; site oversight.",
            "h1": "Structural engineering: design, calculations and oversight",
            "lead": "Reinforcement, column or bearing-wall removal, added storeys, balcony or parking-slab repairs: our engineers design, calculate and sign the drawings, then oversee the work.",
            "for": ["Contractors and developers who need a structural engineer", "Owners planning a structural renovation", "Fabricators requiring sealed shop drawings"],
            "items": [("Structural design and calculations", "Steel, wood, concrete, masonry; Québec Construction Code compliance."),
                      ("Structural modifications", "Bearing-wall and column removal, load transfers, openings, mezzanines."),
                      ("Concrete and masonry repair", "Balconies, parking slabs, parapets, masonry ties: repair specifications and drawings."),
                      ("Shop drawings", "Fabrication and installation: steel, aluminum, panels, envelope."),
                      ("Rooftop equipment", "Structural reinforcement for HVAC units, solar arrays and heavy equipment."),
                      ("Construction oversight", "Site visits, oversight reports and compliance letters for the municipality and insurer.")],
            "meta": "Structural engineer in Montréal: steel, wood, concrete and masonry design; bearing-wall removal; shop drawings; construction oversight."}},

    {"key": "mecanique",
     "slug": {"fr": "ingenierie-mecanique-batiment-cvac", "en": "building-mechanical-engineering-hvac"},
     "fr": {"title": "Mécanique du bâtiment et CVAC", "card": "Plans d’installation CVAC, inspection et nettoyage de conduits, qualité de l’air, efficacité énergétique.",
            "h1": "Mécanique du bâtiment : plans CVAC, ventilation et qualité de l’air",
            "lead": "De la conception du système de chauffage-ventilation-climatisation à l’inspection des conduits existants, nos ingénieurs livrent des plans signés et des rapports conformes aux codes et aux exigences des assureurs.",
            "for": ["Propriétaires remplaçant ou ajoutant un système CVAC", "Entrepreneurs ayant besoin de plans signés pour le permis", "Gestionnaires avec des plaintes de qualité d’air ou de confort"],
            "items": [("Plans d’installation CVAC", "Conception, calculs de charges, sélection d’équipements, plans pour permis et soumission."),
                      ("Structure et support d’équipements", "Coordination avec notre équipe de structure pour les unités en toiture."),
                      ("Inspection et nettoyage de conduits", "Caméra, évaluation de l’état et du nettoyage requis."),
                      ("Qualité de l’air intérieur", "Moisissures, CO2, humidité, radon : mesures, interprétation et correctifs."),
                      ("Efficacité énergétique", "Audit énergétique, recommandations et accompagnement pour les programmes de subventions."),
                      ("Surveillance d’installation", "Vérification de conformité aux plans et mise en service.")],
            "meta": "Ingénieur en mécanique du bâtiment à Montréal : plans d’installation CVAC, inspection de conduits, qualité de l’air, efficacité énergétique."},
     "en": {"title": "Building mechanical and HVAC", "card": "HVAC installation design, duct inspection and cleaning, air quality, energy efficiency.",
            "h1": "Building mechanical: HVAC design, ventilation and air quality",
            "lead": "From designing a heating-ventilation-air-conditioning system to inspecting existing ductwork, our engineers deliver sealed drawings and reports that satisfy codes and insurers.",
            "for": ["Owners replacing or adding an HVAC system", "Contractors needing sealed drawings for a permit", "Managers handling air-quality or comfort complaints"],
            "items": [("HVAC installation drawings", "Design, load calculations, equipment selection, permit and tender drawings."),
                      ("Equipment structure and support", "Coordinated with our structural team for rooftop units."),
                      ("Duct inspection and cleaning", "Camera survey, condition assessment and cleaning scope."),
                      ("Indoor air quality", "Mould, CO2, humidity, radon: measurement, interpretation and corrective measures."),
                      ("Energy efficiency", "Energy audits, recommendations and support for incentive programs."),
                      ("Installation oversight", "Verification against drawings and commissioning.")],
            "meta": "Building mechanical engineer in Montréal: HVAC installation drawings, duct inspection, indoor air quality, energy efficiency."}},

    {"key": "tests",
     "slug": {"fr": "tests-moisissures-radon-amiante-qualite-air", "en": "mould-radon-asbestos-air-quality-testing"},
     "fr": {"title": "Tests et analyses : moisissures, radon, amiante", "card": "Moisissures, radon, amiante, qualité de l’air et de l’eau, pyrite et ocre ferreuse : prélèvements, analyses en laboratoire et rapport d’ingénieur.",
            "h1": "Tests de moisissures, de radon, d’amiante et de qualité de l’air",
            "lead": "Une odeur persistante, un dégât d’eau, un achat à venir ou des travaux à planifier : nous prélevons, faisons analyser en laboratoire et vous remettons un rapport qui explique les résultats, leur cause et les correctifs. Nous testons et nous rapportons : nous ne vendons aucun travail de décontamination, donc aucun intérêt à en trouver.",
            "for": ["Propriétaires, acheteurs et locataires préoccupés par la qualité de l’air ou un dégât d’eau", "Syndicats, gestionnaires et employeurs devant documenter un problème ou des travaux", "Entrepreneurs qui doivent repérer l’amiante avant de démolir ou de rénover"],
            "items": [("Moisissures", "Inspection visuelle, relevés d’humidité, prélèvements d’air et de surface, analyse en laboratoire; identification de la source d’eau et protocole de décontamination."),
                      ("Radon", "Mesure à long terme (au moins trois mois) comparée à la ligne directrice canadienne de 200 Bq/m³; recommandations d’atténuation si elle est dépassée."),
                      ("Amiante et matériaux dangereux", "Repérage et échantillonnage avant travaux, analyse en laboratoire, registre et plan de gestion conformes aux exigences de la CNESST."),
                      ("Qualité de l’air intérieur", "CO2, humidité, particules, composés organiques volatils; inspection des conduits et des systèmes de ventilation."),
                      ("Qualité de l’eau", "Eau potable et eau d’infiltration : prélèvements et interprétation des résultats."),
                      ("Pyrite et ocre ferreuse", "Carottage et échantillonnage de la dalle et du remblai, analyse en laboratoire, solutions de correction."),
                      ("Sols et eau souterraine", "Échantillonnage dans le cadre d’une évaluation environnementale Phase II.")],
            "meta": "Tests de moisissures, radon, amiante, qualité de l’air et de l’eau, pyrite et ocre ferreuse à Montréal. Analyses en laboratoire et rapport d’ingénieur."},
     "en": {"title": "Testing: mould, radon, asbestos", "card": "Mould, radon, asbestos, air and water quality, pyrite and iron ochre: sampling, laboratory analysis and an engineer’s report.",
            "h1": "Mould, radon, asbestos and air quality testing",
            "lead": "A persistent odour, water damage, an upcoming purchase or work to plan: we take the samples, have them analysed in a laboratory and give you a report that explains the results, their cause and the fix. We test and we report: we sell no decontamination work, so we have no interest in finding any.",
            "for": ["Owners, buyers and tenants concerned about air quality or water damage", "Syndicates, managers and employers who must document a problem or upcoming work", "Contractors who must locate asbestos before demolition or renovation"],
            "items": [("Mould", "Visual inspection, moisture readings, air and surface sampling, laboratory analysis; identification of the water source and a decontamination protocol."),
                      ("Radon", "Long-term measurement (at least three months) compared with the Canadian guideline of 200 Bq/m³; mitigation recommendations when it is exceeded."),
                      ("Asbestos and hazardous materials", "Pre-work survey and sampling, laboratory analysis, register and management plan meeting CNESST requirements."),
                      ("Indoor air quality", "CO2, humidity, particulates, volatile organic compounds; inspection of ducts and ventilation systems."),
                      ("Water quality", "Potable water and infiltration water: sampling and interpretation of results."),
                      ("Pyrite and iron ochre", "Coring and sampling of the slab and backfill, laboratory analysis, corrective solutions."),
                      ("Soil and groundwater", "Sampling as part of a Phase II environmental site assessment.")],
            "meta": "Mould, radon, asbestos, air and water quality, pyrite and iron ochre testing in Montréal. Sampling, laboratory analysis and an engineer’s report."}},

    {"key": "environnement",
     "slug": {"fr": "evaluation-environnementale-phase-1-2-3", "en": "environmental-site-assessment-phase-1-2-3"},
     "fr": {"title": "Évaluations environnementales", "card": "Phase I, II et III selon CSA Z768 et Z769; amiante, radon, pyrite et essais en laboratoire.",
            "h1": "Évaluation environnementale de site : Phase I, II et III",
            "lead": "Exigée par les prêteurs et les acheteurs avant toute transaction commerciale ou industrielle, l’évaluation environnementale identifie les contaminations potentielles et chiffre les mesures de réhabilitation.",
            "for": ["Acheteurs et prêteurs de propriétés commerciales et industrielles", "Propriétaires préparant une vente ou un changement d’usage", "Entrepreneurs devant gérer l’amiante ou les sols contaminés"],
            "items": [("Phase I (CSA Z768)", "Revue historique, visite de site, entrevues; identification des zones préoccupantes."),
                      ("Phase II (CSA Z769)", "Échantillonnage des sols et de l’eau souterraine, analyses en laboratoire, comparaison aux critères du MELCCFP."),
                      ("Phase III", "Plan de réhabilitation, estimation des coûts, surveillance des travaux de décontamination."),
                      ("Amiante et matériaux dangereux", "Relevé avant travaux, échantillonnage et plan de gestion conformes à la CNESST."),
                      ("Radon, pyrite et ocre ferreuse", "Mesures et essais, interprétation et solutions."),
                      ("Réservoirs souterrains", "Localisation, évaluation et accompagnement pour le retrait.")],
            "meta": "Évaluation environnementale de site à Montréal : Phase I CSA Z768, Phase II et III CSA Z769, amiante, radon, pyrite. Rapports acceptés par les prêteurs."},
     "en": {"title": "Environmental assessments", "card": "Phase I, II and III per CSA Z768 and Z769; asbestos, radon, pyrite and laboratory testing.",
            "h1": "Environmental site assessment: Phase I, II and III",
            "lead": "Required by lenders and buyers before any commercial or industrial transaction, an environmental assessment identifies potential contamination and costs the remediation.",
            "for": ["Buyers and lenders of commercial and industrial property", "Owners preparing a sale or change of use", "Contractors managing asbestos or contaminated soil"],
            "items": [("Phase I (CSA Z768)", "Historical review, site visit, interviews; identification of areas of concern."),
                      ("Phase II (CSA Z769)", "Soil and groundwater sampling, laboratory analysis, comparison with MELCCFP criteria."),
                      ("Phase III", "Remediation plan, cost estimate, oversight of decontamination work."),
                      ("Asbestos and hazardous materials", "Pre-work survey, sampling and CNESST-compliant management plan."),
                      ("Radon, pyrite and iron ochre", "Measurement and testing, interpretation and solutions."),
                      ("Underground tanks", "Location, assessment and removal support.")],
            "meta": "Environmental site assessment in Montréal: Phase I CSA Z768, Phase II and III CSA Z769, asbestos, radon, pyrite. Lender-accepted reports."}},

    {"key": "copropriete",
     "slug": {"fr": "copropriete-fonds-prevoyance-loi-16", "en": "condominium-reserve-fund-study-bill-16"},
     "fr": {"title": "Copropriétés (Loi 16)", "card": "Étude du fonds de prévoyance, carnet d’entretien et valeur de remplacement exigés par la Loi 16.",
            "h1": "Services aux syndicats de copropriété : fonds de prévoyance et carnet d’entretien",
            "lead": "Depuis le 14 août 2025, tous les syndicats doivent obtenir un carnet d’entretien et une étude du fonds de prévoyance établis par un professionnel; les syndicats existants ont jusqu’en août 2028. Nos ingénieurs produisent les deux et les arriment aux obligations Loi 122 de votre immeuble.",
            "for": ["Syndicats de copropriété et conseils d’administration", "Gestionnaires de copropriétés", "Copropriétaires avant un achat"],
            "items": [("Étude du fonds de prévoyance", "Inventaire des composantes, durées de vie, coûts de remplacement et scénarios de cotisation sur 25 ans."),
                      ("Carnet d’entretien", "Création et mise à jour; intégration des vérifications Loi 122."),
                      ("Évaluation de la valeur de remplacement", "Pour l’assurance du syndicat, conforme aux exigences des assureurs."),
                      ("Étude des charges communes", "Analyse et recommandations sur la répartition des frais."),
                      ("Inspection des parties communes", "Enveloppe, toiture, stationnement, mécanique : état et priorités."),
                      ("Accompagnement en assemblée", "Présentation des conclusions aux copropriétaires.")],
            "meta": "Fonds de prévoyance, carnet d’entretien et valeur de remplacement (Loi 16) par des ingénieurs à Montréal. Arrimés aux obligations Loi 122."},
     "en": {"title": "Condominiums (Bill 16)", "card": "Reserve fund study, maintenance log book and replacement value required by Bill 16.",
            "h1": "Condominium syndicate services: reserve fund study and maintenance log",
            "lead": "Since August 14, 2025, every syndicate must obtain a maintenance log and a reserve fund study prepared by a professional; existing syndicates have until August 2028. Our engineers produce both and align them with your building’s Bill 122 obligations.",
            "for": ["Condominium syndicates and boards", "Condominium managers", "Co-owners before a purchase"],
            "items": [("Reserve fund study", "Component inventory, service lives, replacement costs and 25-year contribution scenarios."),
                      ("Maintenance log book", "Creation and updates; integration of Bill 122 verifications."),
                      ("Replacement value appraisal", "For the syndicate’s insurance, per insurer requirements."),
                      ("Common expense study", "Analysis and recommendations on cost allocation."),
                      ("Common area inspection", "Envelope, roof, parking, mechanical: condition and priorities."),
                      ("Assembly support", "Presenting findings to co-owners.")],
            "meta": "Reserve fund study, maintenance log book and replacement value (Bill 16) by engineers in Montréal. Aligned with Bill 122 obligations."}},

    {"key": "energie",
     "slug": {"fr": "efficacite-energetique-partenaire-hydro-quebec", "en": "energy-efficiency-hydro-quebec-partner"},
     "fr": {"title": "Efficacité énergétique · Solutions efficaces", "card": "Partenaire du programme Solutions efficaces d’Hydro-Québec : études et projets d’efficacité énergétique subventionnés pour bâtiments commerciaux et multilogements.",
            "h1": "Efficacité énergétique : partenaire du programme Solutions efficaces d’Hydro-Québec",
            "lead": "GNS Inspect est partenaire du programme Solutions efficaces d’Hydro-Québec. Nous préparons et déposons vos demandes d’appui financier pour les bâtiments commerciaux, institutionnels et multilogements : l’analyse énergétique peut être remboursée jusqu’à 50 000 $ (60 000 $ si elle couvre aussi la gestion de la demande de puissance), et les mesures retenues financées en partie par Hydro-Québec.",
            "for": ["Propriétaires et gestionnaires d’immeubles commerciaux, industriels et institutionnels", "Syndicats et propriétaires de multilogements avec factures énergétiques élevées", "Investisseurs visant les points énergie du programme MLI Select de la SCHL"],
            "items": [("Étude de faisabilité subventionnée", "Audit énergétique et analyse d’ingénierie admissibles au programme Solutions efficaces; GNS Inspect prépare et dépose la demande à titre de partenaire."),
                      ("Conception des mesures", "Enveloppe, CVAC, éclairage, récupération de chaleur, thermopompes, contrôles : plans signés par nos ingénieurs."),
                      ("Montage financier", "Cumul des aides d’Hydro-Québec, des programmes fédéraux et provinciaux, et du financement MLI Select."),
                      ("Suivi et mesurage", "Plan de mesurage et vérification, rapports de performance exigés par les programmes."),
                      ("Solaire et BIPV", "Analyse de production, autoproduction et mesurage net avec Hydro-Québec, structure de support."),
                      ("Surveillance des travaux", "Conformité aux plans et aux conditions des subventions.")],
            "meta": "Partenaire du programme Solutions efficaces d’Hydro-Québec : études énergétiques subventionnées et aide financière pour bâtiments commerciaux et multilogements."},
     "en": {"title": "Energy efficiency · Solutions efficaces", "card": "Partner in Hydro-Québec’s Solutions efficaces program: subsidized energy-efficiency studies and projects for commercial and multi-unit buildings.",
            "h1": "Energy efficiency: partner in Hydro-Québec’s Solutions efficaces program",
            "lead": "GNS Inspect is a partner in Hydro-Québec’s Solutions efficaces program. We prepare and file your financial-assistance applications for commercial, institutional and multi-unit buildings: the energy analysis can be reimbursed up to $50,000 ($60,000 when it also covers demand response), and the selected measures partly funded by Hydro-Québec.",
            "for": ["Owners and managers of commercial, industrial and institutional buildings", "Syndicates and multi-unit owners with high energy bills", "Investors targeting the energy points of CMHC’s MLI Select program"],
            "items": [("Subsidized feasibility study", "Energy audit and engineering analysis eligible under the Solutions efficaces program; GNS Inspect prepares and files the application as a partner."),
                      ("Measure design", "Envelope, HVAC, lighting, heat recovery, heat pumps, controls: drawings sealed by our engineers."),
                      ("Financial structuring", "Stacking Hydro-Québec assistance, federal and provincial programs, and MLI Select financing."),
                      ("Measurement and follow-up", "Measurement and verification plan, performance reports required by the programs."),
                      ("Solar and BIPV", "Production analysis, self-generation and net metering with Hydro-Québec, support structure."),
                      ("Construction oversight", "Compliance with drawings and subsidy conditions.")],
            "meta": "Partner in Hydro-Québec’s Solutions efficaces program: subsidized energy studies and financial assistance for commercial and multi-unit buildings."}},
]

# Search-result titles for the category pages (kept under ~60 characters)
SEO_TITLES = {
    "inspections-immeubles": {"fr": "Inspection d’immeuble pré-achat à Montréal", "en": "Pre-Purchase Building Inspection in Montréal"},
    "expertise": {"fr": "Expertise vices cachés et infiltration d’eau", "en": "Latent Defect and Water Infiltration Experts"},
    "structure": {"fr": "Ingénieur en structure à Montréal", "en": "Structural Engineer in Montréal"},
    "mecanique": {"fr": "Ingénieur mécanique du bâtiment, plans CVAC", "en": "Building Mechanical Engineer, HVAC Design"},
    "tests": {"fr": "Test de moisissures, radon et amiante Montréal", "en": "Mould, Radon and Asbestos Testing Montréal"},
    "environnement": {"fr": "Évaluation environnementale Phase 1 et 2", "en": "Phase 1 and 2 Environmental Site Assessment"},
    "copropriete": {"fr": "Ingénieurs pour syndicats de copropriété, Loi 16", "en": "Engineers for Condo Syndicates (Bill 16)"},
    "energie": {"fr": "Efficacité énergétique, partenaire Hydro-Québec", "en": "Energy Efficiency, Hydro-Québec Program Partner"},
}

# Register one page per category and language
for _c in CATEGORIES:
    for _l in ("fr", "en"):
        PAGES.append({"key": _c["key"], "lang": _l, "type": "category",
                      "title": SEO_TITLES[_c["key"]][_l] + " | GNS Inspect",
                      "meta": _c[_l]["meta"], "service_name": _c[_l]["title"], "content": _c[_l], "slug": _c["slug"][_l]})
