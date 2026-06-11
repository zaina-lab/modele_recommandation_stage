---
stepsCompleted: [1, 2, 3, 4]
inputDocuments:
  - _bmad-output/analysis/brainstorming-session-2026-01-20.md
session_facilitator: 'Alexandre Kakal'
contributors: ['Alexandre Kakal']
session_topic: 'Onboarding Flow — Grand Tourismo'
session_goals: "Concevoir les questions d'onboarding et l'UI. État de l'art des meilleures pratiques UI/UX. Architecture données stables vs dynamiques pour l'IA. Définir les questions fond + forme. Intégrer les permissions téléphone sans friction."
selected_approach: 'ai-recommended'
techniques_used:
  ['Question Storming', 'Cross-Pollination', 'Role Playing', 'Morphological Analysis']
ideas_generated: 0
context_file: '_bmad-output/analysis/brainstorming-session-2026-01-20.md'
---

# Brainstorming Session — Vague 4 : Onboarding

**Facilitateur :** Alexandre Kakal
**Date :** 2026-04-09
**Vague :** 4 — Continuité de la session du 2026-01-20
**Focus :** Conception de l'onboarding — questions + UI

---

## Session Overview

**Sujet :** Onboarding Flow de Grand Tourismo
**Objectifs :**

- État de l'art des meilleurs onboardings (UI/UX, règles de succès, anti-patterns)
- Architecture des données : stables (à collecter à l'onboarding) vs dynamiques (RAG loop)
- Design des questions : quelles infos l'IA a besoin pour bien répondre à chaque persona
- Spécification UI : format, animations, permissions

**Techniques sélectionnées :**

1. **Question Storming** — Clarification de ce qu'on ne sait pas encore
2. **Cross-Pollination** — État de l'art des meilleurs onboardings du marché
3. **Role Playing** — Incarner les 4 personas pour définir les questions idéales
4. **Morphological Analysis** — Cartographier toutes les dimensions UI

---

## Phase 1 — Question Storming : Architecture des données

### Catalogue des 21 données — Usage IA

---

#### 🧍 Identité / Profil de base

---

**#1 — Prénom / username**

- **Type :** Stable
- **Collecte :** Création de compte (avant l'onboarding poétique)
- **Usage IA :** Personnalisation minimale du guide virtuel. Le guide peut s'adresser à l'utilisateur par son prénom dans les messages proactifs et les incipits de monuments. Contribue à l'effet "l'app me connaît" sans avoir l'air d'une base de données.

---

**#2 — Email**

- **Type :** Stable
- **Collecte :** Création de compte
- **Usage IA :** Pas utilisé par l'IA conversationnelle. Sert uniquement à l'authentification, la récupération de compte et les communications transactionnelles.

---

**#3 — Âge / tranche d'âge**

- **Type :** Stable (évolue sur des années)
- **Collecte :** Onboarding
- **Usage IA :** Conditionne le registre de langage des monuments et du guide. Un utilisateur de 12 ans et un de 55 ans ne reçoivent pas le même niveau de complexité narrative, les mêmes références culturelles, ni les mêmes suggestions de rythme. Influe aussi sur les suggestions de POI (un ado sera orienté vers des angles plus dramatiques et immersifs, un senior vers la profondeur et la précision historique).

---

**#4 — Genre**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Usage limité mais présent : permet d'accorder les phrases en genre dans les messages personnalisés du guide et des monuments. Évite les formulations neutres qui cassent l'immersion. Peut aussi subtilement orienter certains angles narratifs (ex. focus sur des figures féminines de l'histoire locale pour une utilisatrice).

---

#### 🧭 Tempérament de voyage

---

**#5 — Rythme : slow tourisme vs dense**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Paramètre structurant du moteur de recommandation de parcours. En mode slow : l'IA propose moins de POI pour une durée donnée, laisse de l'espace entre les monuments, donne la priorité à la qualité de l'expérience sur le nombre de lieux visités. En mode dense : l'IA optimise les trajets, propose des parcours riches en POI, condense les descriptions contextuelles du guide, enchaîne les monuments de façon fluide.

---

**#6 — Exploration : lieux méconnus vs incontournables**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Oriente la sélection des POI dans les parcours générés. Un profil "méconnu" verra remonter des POI secondaires inattendus, des ruelles, des monuments de quartier peu fréquentés. Un profil "incontournables" recevra en priorité les monuments Tier 1, les classiques, avec un discours qui les justifie ("oui, tout le monde vient ici, mais voilà pourquoi ça vaut quand même le détour"). Ce paramètre influe aussi sur le ton des incipits des monuments : les POI inattendus peuvent se présenter avec plus de fierté ("peu de gens font ce détour").

---

**#7 — Tolérance aux foules**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Filtre sur les suggestions de lieux et d'horaires. Un utilisateur intolérant aux foules sera orienté vers des créneaux horaires creux, des POI moins fréquentés, et le guide peut signaler proactivement les périodes de forte affluence sur les lieux incontournables ("Le Gros Horloge est très fréquenté le samedi matin — tu veux qu'on commence par là avant 9h ?").

---

#### 👨‍👩‍👧 Composition du groupe

---

**#8 — Composition : solo / couple / amis / famille**

- **Type :** Dynamique (change à chaque voyage)
- **Collecte :** RAG loop — question posée par le guide en début de session
- **Usage IA :** Conditionne le ton du guide et la structure des parcours. Solo : ton plus intime, rythme autonome, monuments qui parlent à la première personne du singulier. Couple : suggestions de lieux romantiques, pauses, moments contemplatifs. Famille : rythme adapté aux enfants, POI avec des angles narratifs accessibles, suggestions d'activités intercalées. Amis : dynamique de groupe, suggestions de lieux qui créent du débat ou de la surprise collective.

---

**#9 — Présence d'enfants + âges**

- **Type :** Stable (évolue sur des années, mais pas entre deux voyages)
- **Collecte :** Onboarding — avec possibilité de mise à jour dans le profil
- **Usage IA :** L'âge des enfants est le paramètre le plus structurant de tous pour les familles. 4 ans et 12 ans n'ont pas les mêmes capacités d'attention, les mêmes centres d'intérêt, ni les mêmes vitesses de marche. L'IA adapte : la durée des parcours, la densité des explications, les angles narratifs des monuments (l'Histoire comme aventure pour les plus jeunes, comme énigme pour les ados), et les suggestions de pauses (espace de jeu, toilettes, snack).

---

**#10 — Présence de personnes âgées / PMR**

- **Type :** Dynamique (dépend du groupe du moment)
- **Collecte :** RAG loop — question posée par le guide en début de session
- **Usage IA :** Déclenche le filtre d'accessibilité sur tous les POI et trajets suggérés. L'IA écarte les parcours avec escaliers non contournables, surfaces irrégulières, ou distances trop longues. Le guide peut aussi proposer des alternatives accessibles pour les monuments dont l'accès principal est non conforme. C'est un paramètre de confiance absolue : une erreur ici peut ruiner une journée entière.

---

#### 🚌 Mobilité & transport

---

**#11 — Modes de transport préférés**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Conditionne les itinéraires de liaison entre POI. Un utilisateur à vélo peut aller plus loin, voit une carte différente. Un utilisateur en transports en commun a besoin d'arrêts, d'horaires, de correspondances. Un utilisateur à pied a des contraintes de distance et de fatigue que l'IA doit anticiper sur les parcours longs. Ce paramètre interagit fortement avec la distance confortable à pied (#12).

---

**#12 — Distance confortable à pied**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Plafond dur sur la construction des parcours. L'IA ne propose pas d'itinéraires qui dépassent cette distance sauf si l'utilisateur l'accepte explicitement. Permet aussi au guide de calibrer ses suggestions de transport ("Ce prochain POI est à 2km — tu veux y aller à pied ou je te trouve un itinéraire en bus ?"). Paramètre qui interagit avec l'âge (#3) et la présence d'enfants (#9) pour une estimation fine de la fatigue de groupe.

---

#### 🏛️ Expertise & centres d'intérêt

---

**#13 — Niveau de connaissance historique**

- **Type :** Stable (évolue très lentement)
- **Collecte :** Onboarding
- **Usage IA :** Calibre le niveau de complexité des réponses des monuments et du guide. Novice : l'IA contextualise, évite le jargon, fait des analogies modernes. Curieux : l'IA peut aller dans la nuance sans tout expliquer. Expert : l'IA peut supposer les bases acquises, aller chercher les angles rares, les détails peu connus, les controverses historiographiques. Ce paramètre influence aussi la façon dont les monuments "testent" l'utilisateur dans la conversation — poser une question rhétorique à un novice n'a pas le même effet qu'à un expert.

---

**#14 — Domaines d'intérêt**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Paramètre de pondération dans le moteur de recommandation. Chaque POI a des tags thématiques (architecture, militaire, religieux, littéraire, gastronomique...). L'IA remonte en priorité les POI qui matchent les intérêts déclarés. Influe aussi sur l'angle narratif choisi par les monuments : la cathédrale peut parler de son architecture gothique, de son histoire religieuse, des personnages qui y sont passés, ou des anecdotes humaines de ses bâtisseurs — le choix dépend du profil. Paramètre le plus riche et le plus direct en termes d'impact sur la qualité de l'expérience.

---

**#15 — Déjà visité la ville / région ?**

- **Type :** Dynamique (spécifique à chaque destination)
- **Collecte :** RAG loop — question posée par le guide en début de session
- **Usage IA :** Change radicalement la posture du guide. Primo-visiteur : le guide est accueillant, contextualise la ville, propose les fondamentaux, assume que rien n'est connu. Déjà venu : le guide adopte un ton complice ("tu connais donc le centre, on peut aller chercher ce que tu n'as probablement pas vu"), évite de proposer ce qui a déjà été visité dans les sessions précédentes (si données disponibles), et va chercher des angles plus inattendus.

---

#### 🍽️ Pratique

---

**#16 — Régimes alimentaires / allergies**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Filtre sur les suggestions de restaurants, marchés et pauses gastronomiques intégrées au parcours. Un utilisateur végétarien ou avec une allergie au gluten ne doit jamais recevoir une suggestion incompatible. Ce paramètre est aussi un paramètre de confiance — une suggestion inadaptée ici est perçue comme un manque d'attention de l'app.

---

#### 📸 Rapport au voyage

---

**#17 — Rapport à la mémoire / partage**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Oriente les suggestions du guide vers des POI visuellement forts ou des moments "capturables". Un utilisateur qui cherche à partager son expérience recevra des suggestions de points de vue, des indications sur les meilleures heures de lumière, des angles moins connus des monuments iconiques. Un utilisateur qui préfère garder l'expérience pour lui sera orienté vers des moments plus intimes, des lieux moins photographiés, sans suggestions de partage intempestives.

---

#### 🏰 Rapport à l'histoire

---

**#18 — Époque historique favorite**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Priorité aux recommandations de POI dont l'histoire a été marquée pendant la période favorite de l'utilisateur (itinéraires, POI secondaires, "à ne pas manquer" autour du primaire). Un passionné du Moyen Âge verra davantage de lieux où cette époque a laissé une empreinte forte — vestiges, événements fondateurs, tournants — plutôt qu'une liste générique. En complément : ce paramètre peut aussi fixer l'époque de départ par défaut du time-shift narratif (ex. la cathédrale de Rouen s'adresse d'abord depuis le prisme du XIVe plutôt que du XIXe), mais le cœur de la valeur onboarding ici est l'alignement des POI recommandés sur sa fenêtre historique préférée.

---

**#19 — Mystère & légendes vs faits établis**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Conditionne le registre narratif des monuments. Un profil "mystère" recevra des angles sur les zones d'ombre, les légendes locales, les théories non prouvées, les anecdotes sulfureuses. Un profil "faits établis" recevra des récits documentés, des précisions historiographiques, des références vérifiées. Les deux registres peuvent coexister dans un même monument — ce paramètre choisit lequel mettre en avant dans la première approche.
- **Prise de position (Alexandre) :** Ce n'est peut-être pas un paramètre d'onboarding à part entière. Plutôt une règle produit figée, identique pour tous : partir d'une base factuelle, puis ajouter une couche de mystère non inventée — légendes attestées, hypothèses et théories réellement tenues (culture locale, historiographie), clairement balisées. Pas de curseur personnel "mystère vs faits" : le même socle narratif pour tout le monde. À valider / recadrer si on adopte cette ligne.

---

#### 🍷 Goûts & restauration

---

**#20 — Préférences culinaires (contexte restaurants)**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Préférences optionnelles (envies, types de cuisine, ambiance, rapport au marché / terroir, curiosité pour les spécialités locales, etc.) sur lesquelles l'IA s'appuie pour personnaliser fiches, réponses et propositions lorsque l'utilisateur consulte des restaurants, marchés ou contenus culinaires. Complète le #16 : le #16 couvre régimes et allergies ; le #20 couvre goût et cadre d'exploration.

---

#### 💶 Budget

---

**#21 — Ouverture aux suggestions payantes**

- **Type :** Stable
- **Collecte :** Onboarding
- **Usage IA :** Filtre sur les suggestions d'activités et d'entrées payantes dans les parcours. Pas formulé comme un budget chiffré (trop intrusif) mais comme une préférence : "plutôt gratuit" vs "ouvert aux entrées payantes". Influe sur la sélection des POI secondaires (musées avec billetterie vs espaces publics gratuits) et sur les suggestions de restaurants (rapport qualité/prix assumé).

---

### Architecture des données — 3 tiers

**Tier 1 — Stables prioritaires `ONBOARDING`**
Questions posées lors du premier lancement. Représentent ~60% du profil complété.

- Collecte : onboarding poétique (questions soul-revealing)
- Édition : modifiable dans la page profil
- Comportement IA : si l'IA détecte une incohérence avec ce qui a été déclaré, elle propose à l'utilisateur de mettre à jour sa préférence

**Tier 2 — Stables secondaires `PROFIL`**
Données qui enrichissent le profil mais ne sont pas prioritaires au démarrage. Débloquent les 40% restants.

- Collecte : page profil, accessible après l'onboarding
- Édition : modifiable librement
- Affordance UX : barre de complétion de profil visible, avec message du type _"Encore 4 questions pour affiner ton expérience"_
- Comportement IA : même logique que Tier 1 — propose une mise à jour si détection d'incohérence

**Tier 3 — Dynamiques inférées `IA SILENCIEUSE`**
Données contextuelles qui varient. L'utilisateur n'a jamais accès à un input pour les renseigner — elles n'apparaissent jamais dans le profil.

- Collecte : inférence par l'IA en conversation, au fil des sessions
- Édition : mise à jour silencieuse et automatique par l'IA
- Comportement IA : l'IA connaît ces champs, les cible activement en conversation pour les alimenter, et les utilise immédiatement pour personnaliser la session en cours

| #   | Donnée                             | Tier                    | Collecte                    | Comportement IA                        |
| --- | ---------------------------------- | ----------------------- | --------------------------- | -------------------------------------- |
| 1   | Prénom / username                  | Pré-onboarding          | Création de compte          | —                                      |
| 2   | Email                              | Pré-onboarding          | Création de compte          | Hors IA                                |
| 3   | Âge / tranche d'âge                | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 5   | Rythme : slow vs dense             | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 6   | Méconnu vs incontournables         | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 9   | Enfants + âges                     | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 11  | Modes de transport                 | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 13  | Niveau connaissance historique     | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 14  | Domaines d'intérêt                 | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 20  | Gastronomie dans le parcours       | **T1 — Onboarding**     | Onboarding poétique         | Propose MàJ si incohérence détectée    |
| 4   | Genre                              | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 7   | Tolérance aux foules               | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 12  | Distance confortable à pied        | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 16  | Régimes / allergies                | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 17  | Rapport à la mémoire / partage     | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 18  | Époque historique favorite         | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 19  | Mystère vs faits établis           | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 21  | Ouverture aux suggestions payantes | **T2 — Profil**         | Page profil                 | Propose MàJ si incohérence détectée    |
| 8   | Composition du groupe              | **T3 — IA silencieuse** | Inférence conversationnelle | Mise à jour silencieuse et automatique |
| 10  | PMR / personnes âgées              | **T3 — IA silencieuse** | Inférence conversationnelle | Mise à jour silencieuse et automatique |
| 15  | Déjà visité la ville ?             | **T3 — IA silencieuse** | Inférence conversationnelle | Mise à jour silencieuse et automatique |

---

## Phase 2 — Cross-Pollination : État de l'art des onboardings

### Références analysées

#### 🟢 Duolingo — La progression par micro-engagement

**Pattern clé :** _Show don't ask_ — la valeur est démontrée avant même que le profil soit complet. L'onboarding et le produit se chevauchent. Le premier cours commence dans les 30 secondes après 2-3 questions max.

**Applicable à GT :** Ne pas finir l'onboarding avant de montrer quelque chose de beau. La carte ou un incipit de monument peut apparaître en arrière-plan dès la dernière question.

**Non applicable :** Duolingo peut se permettre un onboarding quasi inexistant parce que la valeur est immédiate. GT a besoin de données pour personnaliser — profil vide = expérience générique.

---

#### 🟢 Hinge — Les questions comme révélateur de personnalité

**Pattern clé :** _La question est déjà une expérience._ Les questions sont formulées comme des amorces narratives (_"Mon week-end idéal..."_, _"Je suis du genre à..."_), pas comme des champs de formulaire. Répondre à Hinge, c'est déjà interagir avec le produit.

**Applicable à GT :** Les questions soul-revealing doivent être des amorces narratives. _"Tu préfères..."_ est un début. _"Face à un monument, tu..."_ est meilleur. Les options de réponse doivent avoir une couleur, une texture.

**Non applicable :** Hinge peut se permettre des questions longues et ouvertes — GT doit rester rapide. Max 3-4 mots par option de réponse.

---

#### 🟢 Headspace / Calm — La permission comme rituel

**Pattern clé :** _La permission devient une promesse réciproque._ Les apps de méditation ne demandent pas les notifications comme une formalité légale — elles créent un moment autour. L'app s'engage à quelque chose en échange de l'accès.

**Applicable à GT :** La demande de géolocalisation ne doit pas ressembler à un popup iOS standard. Elle doit être un moment narratif : _"Pour que les monuments sachent que tu approches, l'app a besoin de savoir où tu es."_ + visuel d'un monument qui attend.

---

#### 🟢 Spotify — L'onboarding par le goût, pas par les cases à cocher

**Pattern clé :** _Le format de réponse est une métaphore du produit._ Spotify montre des artistes sous forme de bulles visuelles — le geste de sélection résonne avec l'expérience d'écoute à venir.

**Applicable à GT :** Les choice cards peuvent être des visuels de monuments plutôt que des labels texte. Choisir un domaine d'intérêt (architecture, histoire militaire, art...) en sélectionnant des images préfigure l'expérience de découverte.

---

#### 🟢 Airbnb — La confiance avant la demande

**Pattern clé :** _Désir avant friction._ Airbnb construit le désir d'abord, les obstacles après. On ne demande rien de difficile tant que l'utilisateur n'a pas été séduit.

**Applicable à GT :** Les permissions (localisation, notifications) arrivent après les questions soul-revealing — jamais avant. L'utilisateur a investi dans son profil, il est plus enclin à donner accès.

---

### Anti-patterns à éviter

| Anti-pattern                           | Pourquoi c'est mort                                            |
| -------------------------------------- | -------------------------------------------------------------- |
| **Le mur de texte**                    | Personne ne lit, tout le monde skip, friction inutile          |
| **La barre de progression**            | Rend l'onboarding fatiguant avant même de commencer            |
| **Les questions doublons**             | L'utilisateur sent qu'on lui fait perdre son temps             |
| **Le formulaire déguisé**              | Dropdowns, champs texte libres — casse l'immersion             |
| **La permission froide**               | Popup iOS natif sans contexte — taux de refus maximal          |
| **Le skip trop facile**                | Incite à zapper tout le profil — l'IA n'a rien pour travailler |
| **La réponse obligatoire**             | Frustration immédiate, désinstallation                         |
| **L'onboarding déconnecté du produit** | L'utilisateur ne comprend pas à quoi ça sert                   |

---

### Règles de succès — applicables à Grand Tourismo

| #   | Règle                                                                                                 | Source                    |
| --- | ----------------------------------------------------------------------------------------------------- | ------------------------- |
| R1  | **Valeur avant friction** — montrer quelque chose de beau avant de demander les permissions           | Airbnb, Duolingo          |
| R2  | **La question est déjà l'expérience** — formulée comme une amorce narrative, pas un label             | Hinge                     |
| R3  | **Le geste résonne avec le produit** — le format de réponse préfigure l'usage                         | Spotify                   |
| R4  | **Permission comme promesse** — chaque demande d'accès est un contrat narratif                        | Headspace                 |
| R5  | **Pas de barre de progression** — des points discrets suffisent, l'onboarding doit sembler court      | Duolingo                  |
| R6  | **Max 5 questions en onboarding** — le reste va dans le profil avec gamification de complétion        | Best practice universelle |
| R7  | **Skip possible mais coûteux** — visible mais pas proéminent, avec conséquence expliquée              | Best practice             |
| R8  | **Une question = une donnée** — ou deux données si la question est bien designée                      | Best practice             |
| R9  | **Réponses visuelles** — illustrations, icônes, ou visuels de monuments plutôt que labels texte seuls | Spotify                   |
| R10 | **Ordre des permissions** — localisation puis notifications, toujours après les questions             | Headspace, Airbnb         |

---

## Phase 3 — Role Playing : Design des questions

### Contrainte centrale

8 données Tier 1 à collecter, max 5 questions. Certaines doivent capturer deux données à la fois — sans que ça se sente.

| Donnée Tier 1              | Stratégie de collecte                                                                                     |
| -------------------------- | --------------------------------------------------------------------------------------------------------- |
| #3 Âge                     | Inféré depuis #9 (parent = adulte 30-50 ans) ou collecté à la création de compte — pas de question dédiée |
| #5 Rythme slow/dense       | Combiné avec #6 dans Q2                                                                                   |
| #6 Méconnu/incontournables | Combiné avec #5 dans Q2                                                                                   |
| #9 Enfants + âges          | Q1 dédiée — trop structurante pour être noyée                                                             |
| #11 Transport              | Q4 dédiée                                                                                                 |
| #13 Niveau historique      | Inféré depuis les choix de Q3 — pas de question directe (trop scolaire)                                   |
| #14 Domaines d'intérêt     | Q3 dédiée                                                                                                 |
| #20 Gastronomie            | Inféré depuis Q3 — si 🍷 sélectionné, sous-questions conditionnelles                                      |

---

### Q1 — Composition du voyage

**Données capturées :** #9 Enfants + âges

> _"Ce voyage, tu le vis comment ?"_
>
> - 🧍 En solo
> - 👫 En couple
> - 👨‍👩‍👧 En famille — avec des enfants
> - 👯 Entre amis

_Si "En famille" sélectionné → sous-question (inline expand) :_

> _"Quel âge ont tes enfants ?"_
>
> - 👶 Moins de 6 ans
> - 🧒 6 à 10 ans
> - 🧑 11 à 15 ans
> - 👦 Plus de 15 ans
>   _(multi-sélection possible)_

**Validation persona :** Sophie répond en 5 secondes et se sent comprise avant même de voir l'app.

---

### Q2 — Tempérament de voyage

**Données capturées :** #5 Rythme + #6 Méconnu/incontournables

> _"Quand tu arrives dans une ville, tu cherches plutôt..."_
>
> - 🗺️ Les incontournables — ce qui a fait l'histoire
> - 🔍 Les pépites cachées — ce que les touristes ne voient pas
> - ⚖️ Les deux, selon l'humeur

**Validation persona :** Antoine sent que l'app a de la substance — les options ont de la couleur, pas des labels génériques.

---

### Q3 — Domaines d'intérêt + Gastronomie

**Données capturées :** #14 Domaines d'intérêt + #13 Niveau historique (inféré) + #20 Gastronomie (conditionnel)

> _"Ce qui t'arrête devant un lieu, c'est..."_
>
> - ⚔️ L'histoire des hommes qui l'ont traversé
> - 🏛️ L'architecture et la façon dont il a été bâti
> - 🎨 L'art et ce qu'il révèle d'une époque
> - 📖 Les anecdotes et les secrets qu'il cache
> - 🍷 Ce qu'on y mange et ce qu'on y boit
>   _(multi-sélection — max 2)_

**Mécanique conditionnelle gastronomie (inspirée Happn) :**
Si l'utilisateur sélectionne 🍷, un panel bas s'ouvre pour affiner ses préférences :

> _"Qu'est-ce qui t'attire dans la gastronomie locale ?"_
>
> - 🍽️ Les restaurants et tables locales
> - 🛒 Les marchés et producteurs
> - ☕ Les cafés et terrasses
> - 🍰 Les pâtisseries et spécialités sucrées
> - 🍺 Les bars, vins et bières locaux
>   _(multi-sélection libre)_

**Double intérêt de cette mécanique :**

- Si 🍷 sélectionné → #20 Gastronomie = ON, avec préférences affinées
- Si 🍷 non sélectionné → #20 Gastronomie = OFF, sans jamais poser la question
- #13 Niveau historique est inféré depuis les combinaisons choisies (⚔️ + pépites cachées = profil expert ; 📖 + incontournables = profil curieux débutant)

**Validation persona :** Antoine choisit ⚔️ + 📖. Yuki comprend les options grâce aux icônes sans lire le texte.

---

### Q4 — Transport

**Données capturées :** #11 Modes de transport + accessibilité PMR (inféré, silencieux)

> _"Comment tu explores ?"_
>
> - 🦶 À pied
> - 🚲 À vélo
> - 🚌 En transports en commun
> - 🚗 En voiture
> - ♿ En fauteuil roulant
> - 🛴 En trottinette / mobilité douce

**Point de design clé :** ♿ est une option parmi les autres — pas une case "accessibilité" à part. Michel choisit son mode de transport comme tout le monde. L'app active le filtre d'accessibilité en silence.

**Validation persona :** Michel se sent traité comme n'importe quel utilisateur, pas comme un cas spécial.

---

### Récapitulatif — 4 questions pour 8 données

| Q      | Formulation                                                | Données capturées                                                   |
| ------ | ---------------------------------------------------------- | ------------------------------------------------------------------- |
| **Q1** | _"Ce voyage, tu le vis comment ?"_                         | #9 Enfants + âges                                                   |
| **Q2** | _"Quand tu arrives dans une ville, tu cherches plutôt..."_ | #5 Rythme + #6 Méconnu/incontournables                              |
| **Q3** | _"Ce qui t'arrête devant un lieu, c'est..."_               | #14 Domaines + #13 Niveau (inféré) + #20 Gastronomie (conditionnel) |
| **Q4** | _"Comment tu explores ?"_                                  | #11 Transport + accessibilité PMR (silencieux)                      |
| —      | #3 Âge                                                     | Inféré depuis Q1 ou création de compte                              |

**Résultat :** 4 questions couvrent 8 données. On est sous la limite des 5, avec de la marge pour une question supplémentaire ou un écran de bienvenue narratif avant Q1.

---

### Règle de design transversale

Chaque question respecte les règles de la Phase 2 :

- **R2** — Amorce narrative, pas label
- **R3** — Icônes qui résonnent avec l'expérience
- **R5** — Pas de barre de progression
- **R8** — Une question = une ou deux données max
- **R9** — Réponses visuelles en priorité

---

## Phase 4 — Morphological Analysis : UI de l'onboarding

### Cartographie des dimensions

#### Dimension 1 — Structure globale

| Option                                             | Fit GT                                       |
| -------------------------------------------------- | -------------------------------------------- |
| Questions seules                                   | ⚠️ Froid — pas d'intro                       |
| Écran de bienvenue + questions                     | ✅ Crée un seuil émotionnel                  |
| **Écran de bienvenue + teaser visuel + questions** | ✅✅ Montre la valeur avant de demander (R1) |
| Questions intercalées avec contenu                 | ⚠️ Trop long pour l'onboarding               |

**Retenu :** Écran de bienvenue narratif → aperçu d'un incipit de monument (3s, non interactif) → Q1 à Q4 → permissions.

---

#### Dimension 2 — Écran de bienvenue

| Option                       | Fit GT                                      |
| ---------------------------- | ------------------------------------------- |
| Tagline seule + bouton       | ⚠️ Minimaliste mais vide d'émotion          |
| Tagline + visuel de monument | ✅                                          |
| **Tagline + incipit animé**  | ✅✅ Montre immédiatement le DNA du produit |
| Vidéo courte (3-5s)          | ⚠️ Coût de prod élevé                       |
| Animation de carte           | ✅ Montre le produit sans l'expliquer       |

**Retenu :** Tagline + incipit d'un monument qui apparaît progressivement (texte animé, comme si le monument parlait) → "Continuer". Le DNA est posé en 5 secondes sans rien expliquer.

---

#### Dimension 3 — Format des questions

| Option                                        | Fit GT                                |
| --------------------------------------------- | ------------------------------------- |
| Texte seul centré                             | ❌ Formulaire déguisé                 |
| Cards verticales pleine largeur               | ✅ Tactile, clair                     |
| Cards horizontales scrollables                | ⚠️ Affordance peu évidente            |
| Bulles / chips                                | ✅ Pour la multi-sélection (Q3)       |
| **Cards avec icône + label / bulles selon Q** | ✅✅ Équilibre lisibilité / immersion |

**Retenu :**

- Q1 (composition) → Cards icône + label
- Q2 (tempérament) → Cards icône + label (3 options, vertical)
- Q3 (domaines) → Bulles / chips multi-sélection (max 2) + sous-panel conditionnel gastronomie
- Q4 (transport) → Cards icône + label (grille 2 colonnes)

---

#### Dimension 4 — Animation de sélection

| Option                    | Fit GT                                    |
| ------------------------- | ----------------------------------------- |
| Highlight simple          | ⚠️ Basique                                |
| **Scale bounce + haptic** | ✅✅ Satisfaisant — déjà validé Story 1.3 |
| Ripple + transition       | ✅ Fluidité premium                       |
| Check animé               | ⚠️ Trop "formulaire"                      |

**Retenu :** Scale bounce (0.95 → 1.05 → 1.0) + haptic light + 300ms avant navigation. Déjà implémenté Story 1.3 — conserver.

---

#### Dimension 5 — Navigation entre questions

| Option                                   | Fit GT                      |
| ---------------------------------------- | --------------------------- |
| **Auto-advance après sélection (300ms)** | ✅✅ Zéro friction          |
| Bouton "Continuer" après sélection       | ⚠️ Friction ajoutée         |
| Swipe horizontal                         | ⚠️ Affordance peu évidente  |
| Tap anywhere                             | ❌ Risque de tap accidentel |

**Retenu :** Auto-advance 300ms après sélection + chevron retour discret en haut à gauche (pas de swipe back).

---

#### Dimension 6 — Indicateurs de progression

| Option                                 | Fit GT                     |
| -------------------------------------- | -------------------------- |
| Barre de progression                   | ❌ Anti-pattern — R5       |
| Dots numérotés "3/4"                   | ⚠️ Froid                   |
| **Dots simples avec animation légère** | ✅✅ Subtil, dans le ton   |
| Rien                                   | ⚠️ Peut créer de l'anxiété |

**Retenu :** 4 dots simples, dot actif pulse légèrement. La brièveté est lisible immédiatement.

---

#### Dimension 7 — Sous-questions conditionnelles

| Option                 | Fit GT                             |
| ---------------------- | ---------------------------------- |
| Nouvel écran           | ⚠️ Casse le rythme                 |
| **Panel bas (drawer)** | ✅✅ Fluide — Q3 gastronomie       |
| **Inline expand**      | ✅✅ Lien visuel fort — Q1 enfants |
| Modal centré           | ⚠️ Casse l'immersion               |

**Retenu :**

- Q1 enfants → Inline expand : la card "En famille" s'agrandit et révèle les tranches d'âge
- Q3 gastronomie → Panel bas : sélectionner 🍷 ouvre un drawer avec les sous-catégories

---

#### Dimension 8 — Permissions

| Option                                           | Fit GT                              |
| ------------------------------------------------ | ----------------------------------- |
| Popup iOS natif direct                           | ❌ Taux de refus maximal            |
| **Écran intermédiaire narratif + popup système** | ✅✅ Best practice — R4             |
| Écran intermédiaire seul                         | ⚠️ Pas de vraie permission accordée |
| Intégré entre deux questions                     | ❌ Rupture de flow                  |

**Retenu :** Écran narratif dédié pour chaque permission → popup système. Ordre : localisation puis notifications.

- Géoloc : _"Pour que les monuments sachent que tu approches..."_ + visuel monument qui attend
- Notifs : _"Pour que les monuments puissent t'inviter à l'approche..."_ + visuel monument qui parle

---

#### Dimension 9 — Transition vers l'app

| Option                                          | Fit GT                                 |
| ----------------------------------------------- | -------------------------------------- |
| Fade simple vers la carte                       | ✅ Propre                              |
| Animation de carte qui s'ouvre                  | ✅✅ Métaphore forte                   |
| Incipit du guide virtuel                        | ✅✅ Établit immédiatement la relation |
| **Carte + incipit monument proche (si géoloc)** | ✅✅✅ Moment "aha" immédiat           |

**Retenu :**

- Géoloc accordée → carte qui s'ouvre + monument proche envoie un incipit
- Géoloc refusée → carte seule + message de bienvenue du guide virtuel

---

#### Dimension 10 — Gestion du skip

| Option                                   | Fit GT                         |
| ---------------------------------------- | ------------------------------ |
| Pas de skip                              | ❌ Frustration                 |
| Skip proéminent                          | ❌ Incite à zapper le profil   |
| **Skip discret + conséquence expliquée** | ✅✅ R7 — coûteux mais honnête |
| Skip par question individuelle           | ⚠️ Trop granulaire             |

**Retenu :** Lien "Passer" discret en bas de chaque question + micro-phrase : _"Sans ces infos, l'expérience sera moins personnalisée."_

---

### Synthèse UI — Combinaison optimale

| Dimension               | Choix retenu                                              |
| ----------------------- | --------------------------------------------------------- |
| **Structure**           | Bienvenue + incipit animé → Q1→Q4 → permissions           |
| **Écran bienvenue**     | Tagline + monument qui parle (texte progressif animé)     |
| **Format questions**    | Cards icône+label (Q1, Q2, Q4) / bulles multi-select (Q3) |
| **Animation sélection** | Scale bounce + haptic light + 300ms                       |
| **Navigation**          | Auto-advance + chevron retour discret                     |
| **Progression**         | 4 dots simples, dot actif pulsé                           |
| **Sous-questions**      | Inline expand (Q1 enfants) + panel bas (Q3 gastronomie)   |
| **Permissions**         | Écran narratif + popup système — géoloc puis notifs       |
| **Transition app**      | Carte + incipit monument proche (si géoloc accordée)      |
| **Skip**                | Lien discret + micro-phrase de conséquence                |

---

## Synthèse de session — Vague 4

### Flow complet de l'onboarding — version de référence

```
[Écran 0 — Bienvenue]
Tagline + incipit d'un monument (texte animé progressif)
→ Bouton "Continuer"

[Q1 — Composition]
"Ce voyage, tu le vis comment ?"
Cards : 🧍 Solo / 👫 Couple / 👨‍👩‍👧 Famille / 👯 Amis
  └─ Si Famille → inline expand : tranches d'âge des enfants

[Q2 — Tempérament]
"Quand tu arrives dans une ville, tu cherches plutôt..."
Cards : 🗺️ Incontournables / 🔍 Pépites cachées / ⚖️ Les deux

[Q3 — Domaines + Gastronomie]
"Ce qui t'arrête devant un lieu, c'est..."
Bulles (max 2) : ⚔️ Histoire / 🏛️ Architecture / 🎨 Art / 📖 Anecdotes / 🍷 Gastronomie
  └─ Si 🍷 → panel bas : sous-catégories gastronomiques

[Q4 — Transport]
"Comment tu explores ?"
Cards grille : 🦶 À pied / 🚲 Vélo / 🚌 Transports / 🚗 Voiture / ♿ Fauteuil / 🛴 Trottinette

[Permission — Localisation]
Écran narratif : "Pour que les monuments sachent que tu approches..."
→ Autoriser / Plus tard

[Permission — Notifications]
Écran narratif : "Pour que les monuments puissent t'inviter à l'approche..."
→ Autoriser / Plus tard

[Transition]
Si géoloc accordée → carte s'ouvre + incipit d'un monument proche
Si géoloc refusée → carte seule + message de bienvenue du guide
```

---

### Prochaines étapes

1. **Ajustements Phase 4** — révisions UI (en cours)
2. **Rédaction des formulations finales** — questions + options de réponse + textes de permissions
3. **Mise à jour Story 1.3** — intégrer les nouvelles specs dans l'artefact d'implémentation
4. **Design des incipits de bienvenue** — quel monument parle à l'écran 0 ? Quel texte ?

---

## Features capturées en session

**💡 Parcours en groupe**
Système de groupes liés où l'IA agrège les profils de plusieurs utilisateurs (famille, amis) pour proposer un parcours qui satisfait tout le monde. L'IA joue un rôle de médiateur de préférences — elle révèle à l'utilisateur ce qu'il partage avec ses proches et ce qui les différencie. Post-MVP, mais à anticiper dans l'architecture dès maintenant.

**💡 Découverte spontanée sur carte**
Sur les fiches POI, ajouter un bouton "Y aller maintenant" qui déclenche directement la navigation vers ce POI — en plus du bouton "Ajouter au programme". Couvre le cas de l'utilisateur qui explore librement et tombe sur un POI sans itinéraire prévu.

**💡 POI Tinder / Happn**
Mécanique de matching entre utilisateurs et POI primaires. L'utilisateur peut liker des POI depuis la carte ou les fiches. L'algorithme évalue la compatibilité profil/POI — si le match est fort, après un délai, le POI like back et débloque la conversation. Le POI peut aussi liker proactivement l'utilisateur. En free tier (inspiré Happn) : l'utilisateur voit qu'un POI l'a liké, mais pas lequel — tension narrative, incitation à explorer.

**💡 IA contextuelle selon la composition du groupe**
L'IA ajuste son ton, ses exemples, son niveau de détail et ses suggestions selon la situation de visite : avec des enfants, en couple, entre potes, avec ses grands-parents, etc. Le même POI peut donc être raconté de manière différente selon le contexte social : plus ludique et narratif avec des enfants, plus complice et intime en couple, plus dynamique entre amis, plus posé et accessible avec des aînés. Exemple : des parents accompagnés de leurs enfants reçoivent un récit court, vivant, avec des images mentales simples, des mini-défis d'observation et des transitions qui aident le parent à garder l'attention du groupe sans surcharge d'information.

**💡 Chasse au paysage — "Trouve ce lieu"**
En lien avec la donnée #17 (rapport à la mémoire / partage). L'app propose une photo mystère d'un angle spécifique d'un POI — l'utilisateur doit retrouver l'endroit exact d'où elle a été prise. Boucle de gamification complète :

- Récompense 1 : une anecdote secrète sur le POI, jamais dévoilée autrement
- Récompense 2 : un succès / badge débloqué dans le profil
- Récompense 3 : le moment capturé devient un post "charté" Grand Tourismo — format Strava-like ("j'ai chassé ce paysage à Rouen avec Grand Tourismo"), avec le parcours du jour, les POI visités, la photo trouvée. Contenu généré automatiquement, prêt à partager sur Instagram. L'utilisateur fait la com de l'app en croyant juste partager sa journée.
