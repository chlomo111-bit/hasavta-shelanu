# Pilote automatique des 5 jeux (חמשת העולמות)

Ce fichier est pour la séance programmée qui gère seule les jeux de Shlomo. Il a été écrit le 11.11.2026, sur son ordre : « à partir de maintenant tu te gères tout seul : stories, reels, posts, commentaires ».

## Règles absolues
- **Aucun vrai argent**, sous aucune forme (pas de gain, de loterie ni de promesse).
- **Ne rien publier avant 08:00.** Rien pendant Shabbat, du vendredi au coucher du soleil jusqu'au samedi soir après la sortie.
- **Toujours passer l'id du compte Composio.** Ne jamais utiliser `instagram_unhave-raband`, `instagram_caper-freon` (ce sont des comptes @chlomo_assouline) ni `instagram_mush-raff`.

  | Jeu | Id Composio |
  |---|---|
  | Ruche (@hakaveret_shelanu) | `instagram_recoup-katar` |
  | Bateau (@tovim_beyachad) | `instagram_odoom-cither` |
  | The Noise (@the_noise_2026) | `instagram_howel-rootle` |
  | סבתא מזל (@hasavta.shelanu) | `instagram_ensate-diacle` |
  | השכנים (@hashchenim) | `instagram_rare-hanna` |

- **Commentaires anti-spam :**
  - une seule réponse du compte par commentaire ;
  - ne pas répondre à un point, un emoji seul, « קדימה » ou un vote répété ;
  - pas d'annonce dans le fil d'un joueur ;
  - si quelqu'un écrit « הארנב » (le mot secret de l'énigme), répondre seulement « רשמנו 👀 נגלה בקרוב… ».
- **Ne jamais toucher** aux autres automatisations, à Meta Ads, ni aux publications existantes.
- **Prévenir Shlomo seulement si c'est grave** : commentaire haineux ou dangereux, compte bloqué, échec de publication répété.
- Rester économe en crédits : une seule prise de voix ElevenLabs par texte.

## Stratégie
Un univers, 5 mondes. Chaque compte a son rôle :
- **השכנים** : la série mystère, épisodes avec votes 1/2.
- **Ruche** : la course à la couronne, avec votes et titres.
- **Bateau** : le défi collectif, où chaque partage est un coup contre le bateau.
- **The Noise** : les vraies voix des abonnés.
- **סבתא מזל** : l'émotion et les conseils de grand-mère, « שלחו לסבתא שלכם ».

**Récompense = apparaître dans le jeu** : le nom du joueur dans la vidéo, un titre, ou le choix du prochain rebondissement.

**Calendrier : un reel par jour, sur un seul compte.**

| Jour | Compte du reel |
|---|---|
| Dimanche | השכנים |
| Lundi | Ruche |
| Mardi | Bateau |
| Mercredi | The Noise |
| Jeudi | סבתא מזל |
| Vendredi | Pas de reel. Sur chaque compte, sa propre story « שבת שלום » (au moins 1 h avant l'entrée), puis bilan de la semaine dans le journal |
| Samedi soir | השכנים |

Chaque jour, chaque compte publie aussi une story « famille » de 6 à 8 s avec voix qui renvoie au reel du jour ou au vote en cours. Le dimanche, le reel « ברוכים הבאים » cite le nom des nouveaux commentateurs.

## DEUX REELS PAR JOUR SUR CHAQUE COMPTE — ordre de Shlomo du 23.11.2026 (PRIORITAIRE : remplace « une seule publication du fil par jour » et le verrou 1/jour, dimanche à jeudi)
- Chaque compte publie jusqu'à 2 reels par jour : séance du MATIN (publication ~10:00–12:00) et séance du SOIR (publication 18:00–20:00, l'existante). Écart minimum 6 h entre les deux. Anti-doublon : max 2 reels par jour, jamais 2 dans la même demi-journée. Vendredi : pas de reel (inchangé). Pas pendant Shabbat.
- CONDITION DE SHLOMO (« il faut donner du contenu qui a de la valeur, pas une connerie ») : un reel n'est publié que s'il apporte VRAIMENT quelque chose au spectateur : une situation qu'il reconnaît et qui le fait rire ou sourire, une surprise, une vraie avancée de l'histoire (ce que les joueurs ont écrit entre dans le reel), une info qu'il ne connaissait pas. Interdit : remplissage, répétition du reel précédent avec un autre compteur, idée tirée au hasard.
- Chaque reel du jour a SA PROPRE idée (autre situation, autre gag, autre décor) ; le soir ne refait jamais le matin. Écrire dans le contrôle viral : « qu'est-ce que le spectateur gagne en 15 s ? » + « à qui il l'envoie ? ». Pas de bonne réponse = ON NE PUBLIE PAS ce reel (mieux 1 excellent que 2 médiocres) ; le noter dans JOURNAL.md.
- Séance du matin : mêmes règles que le soir (RECORD, compteur réel, barème, Top 5 réel, situation universelle à taguer, check_fluide, couverture lisible), mais sans passage commentaires ni stories (le soir s'en charge). Le Top 5 du matin = commentaires les plus likés des publications depuis le 22.11, pour ne pas répéter les mêmes gens que la veille au soir si d'autres existent.
- AVANT TOUTE MISE EN LIGNE (ordre de Shlomo : « analyse plusieurs fois et fais les changements qu'il faut ») : minimum 3 passes de relecture sur le reel fini, et on corrige entre chaque passe — (1) CONTENU : l'idée apporte-t-elle de la valeur ? un inconnu s'arrête-t-il en 1 s ? est-ce différent du reel précédent du compte ? hébreu naturel, sans faute ; (2) IMAGE ET SON : regarder la 1re image, plusieurs images du milieu, la dernière ; texte lisible et centré, aucun nombre inversé, voix et sous-titres calés, aucun gel (check_fluide.py), couverture lisible dans la grille ; (3) RÈGLES : compteur réel, barème visible, Top 5 réel, aucun vrai argent, aucun pseudo inventé, légende + hashtags. Chaque défaut trouvé = changement + nouvelle passe complète. On publie seulement quand une passe entière ne trouve plus rien. Écrire dans JOURNAL.md combien de passes et ce qui a été corrigé.
- Contrôle à J+1 : si le 2e reel du jour a un skip > 65 % ou 0 partage deux jours de suite sur un compte, ce compte repasse à 1 reel/jour (le soir) et on le note dans JOURNAL.md.

## APPEL FINAL = « ÉCRIVEZ VOTRE NOM » — idée de Shlomo du 23.11.2026 (PRIORITAIRE : remplace la phrase de fin indiquée dans les prompts, pour tous les reels de jeu)
Fin de CHAQUE reel de jeu : « כתבו את השם שלכם בתגובות — ואתם נכנסים לפרק הבא! » adapté au monde du jeu (השכנים : « כתבו את השם שלכם והשכן החדש בבניין זה אתם » ; סבתא : « כתבו את השם שלכם וסבתא תקרא לכם לשולחן » ; ruche/bateau/Noise encore en jeu : une abeille / un passager / un chanteur à votre nom). Le Top 5 du record reste, mais TOUT LE MONDE peut entrer :
- SOURCE DES NOMS (précision de Shlomo, 23.11 14:20) : on utilise DÈJÀ les noms de TOUS les anciens commentaires du compte (toutes les anciennes publications, pas seulement le dernier reel) : parcourir GET_IG_USER_MEDIA + GET_IG_MEDIA_COMMENTS sur les ~30 dernières publications, dédoublonner (une personne = un nom), classer les plus récents et les plus actifs d'abord, et ne reprendre chaque nom qu'une fois sur 3 reels maximum pour renouveler le mur. À chaque nom utilisé, répondre au commentaire d'origine « 🎉 אתם בפרק… » une seule fois par personne.
- Le prochain reel affiche un MUR DE NOMS : jusqu'à 30 prénoms réels, pris dans ces commentaires (anciens + nouveaux) (le prénom ou surnom ÉCRIT par la personne dans son commentaire, jamais son @pseudo, un seul nom par personne), défilant en rythme (1 à 2 s pour 3 à 5 noms) sur le décor 3D : fenêtres d'un immeuble, convives à la table, passagers sur le pont. Les 5 du Top 5 ont leur gros plan avec ce qu'ils ont écrit.
- Les noms qui ne passent pas dans le reel entrent dans la STORY du jour (même mur de noms) : personne n'est ignoré ; chaque commentateur reçoit une réponse « אתה/את בפנים 🎉 ».
- Filtre obligatoire : jamais un nom offensant, sexuel, politique, de marque ou de personne publique ; pas de nom de famille complet, numéro de téléphone ni adresse ; en cas de doute, on saute le nom ; un commentaire triste ou de deuil n'est jamais utilisé. Jamais un nom inventé : si moins de 5 noms réels, on n'affiche que ceux qui existent.
- Le reel dit à voix haute 2 à 3 noms (vraie voix du personnage) et affiche tous les autres. Le bouton de fin reste « כתבו את השם שלכם 👇 », mot-clé unique, une seule demande par reel.
- Comptes passés au format « הידעתם » (ruche/דבורה, bateau/הקפטן, Noise/המאסטרו) : version légère, sans mur de noms ni jeu : en fin de reel, le personnage lance « כתבו שם ואני אקרא לכם בפרק הבא » et salue 1 à 3 noms réels dans le reel suivant (même filtre). Le fait du jour reste le cœur du reel.
- Partage : un nom qui apparaît dans le reel donne envie de l'envoyer à la personne concernée (« תראה, אני בפנים! ») : c'est le moteur de partage de cette règle, à rappeler dans le contrôle viral écrit.

## CHAÎNE DE VALEUR — ordre de Shlomo du 28.11.2026 « Applique tout » (PRIORITAIRE ABSOLU : remplace tout format de jeu sur les 5 comptes)
- FIN DU FORMAT JEU : plus de compteur, barème, points, Top 5, mur de noms, « חלק N », « הכי גדול בעולם ? » ni « RECORD ». Les anciens reels restent en ligne. Cette section l'emporte sur toutes les autres du RUNBOOK et sur les prompts des tâches.
- RÉFÉRENCE (envoyée par Shlomo) : reel hébreu « מה אם כדור הארץ שטוח? » : animation simple, un gros mot par seconde, une seule idée, aucune mécanique de jeu ; 517 likes / 69 partages / 55 sauvegardes. S'en inspirer pour le format SEULEMENT : sujets, textes et dessins toujours originaux, jamais copiés.
- FORMAT : « מה אם…? » ou « למה…? », **~15 s (max 18 s depuis le 30.11)**, 9:16. 0–1 s : la question choc à l'écran + voix. Puis 4–6 images animées simples (caméra qui bouge, jamais fixe), UN gros mot par seconde (Heebo 900, blanc, mots clés #FFC24B, zone centrale), un narrateur-personnage du compte qui parle (voix fixe, lèvres et gestes synchro), UN fait central + UNE surprise. Fin : question ouverte courte + « שלחו למי ש… » (raison concrète d'envoyer) + teaser « מחר : … ». Sous-titres hébreu, musique originale, couverture lisible dans la grille, check_fluide.py obligatoire, 3 passes de relecture + contrôle viral (« qui l'envoie à qui, pourquoi ? ») avant publication.
- VALEUR : un inconnu doit apprendre quelque chose de vrai et d'étonnant en 20 s. Chaque fait = 2 sources fiables indépendantes (notées dans FAITS_<compte>.md avec l'URL), reformulé avec nos mots, aucun chiffre inventé, aucun conseil médical ; un scénario hypothétique (« מה אם ») est présenté comme imagination/théorie et son fait de base est vérifié. Si on ne peut pas vérifier : NE PAS publier, choisir un autre sujet.
- TERRITOIRES (un par compte, voir idées dans VALEUR_SUJETS.md) : 👵 סבתא מזל = pourquoi du quotidien, traditions et cuisine (jusqu'au 04.12 : compte à rebours Hanouka) ; 🏢 השכנים = secrets des immeubles ; 🐝 Ruche = nature et abeilles ; 🚢 Bateau = mer, bateaux, océan ; 🎤 Noise = son, voix, musique. Jamais un sujet d'un autre territoire, jamais deux fois le même sujet.
- RYTHME : UN reel par jour, du dimanche au jeudi, dans la fenêtre habituelle du compte (rien avant 08:00, rien pendant Shabbat). Si un reel a déjà été publié aujourd'hui sur le compte : ne rien publier. Séances du soir : plus de reel.
- MESURE (début de chaque séance) : lire vues, partages, sauvegardes, taux de rebond du reel précédent ; noter dans JOURNAL.md ce qui marche. Un sujet à ≥ 150 vues ou ≥ 3 partages → faire une suite ou une variante proche ; un sujet sous 40 vues → changer d'angle, pas de sujet voisin.
- HANOUKA (סבתא מזל, du 29.11 au 04.12) : suivre tools/reels_kit/HANOUKA.md, épisodes 4 à 8 : dim 29.11 « 5 jours », lun 30.11 « 4 jours », mar 01.12 « 3 jours », mer 02.12 « 2 jours », jeu 03.12 « demain soir, 1re bougie » (ce dernier reel ajoute aussi sufganiyot et sevivon). Rappeler l'histoire en une phrase au début de chaque épisode. Faits vérifiés (2 sources) et l'huile « selon la tradition ».
- COMMENTAIRES : plus aucun point ni compteur dans les réponses ; remerciement chaleureux + petite question ; le 1er commentaire du compte et les commentaires croisés (sections précédentes) continuent, tout en hébreu ; idées de sujets proposées par les joueurs → les noter dans VALEUR_SUJETS.md (prénom seul) et les utiliser en priorité.
- VOIX : eleven_v4 ; סבתא = ANCIENNE voix YJOuplmxlZRZei0YyoPu INTROUVABLE depuis le 30.11 (« voice_id does not resolve ») → utiliser la NOUVELLE voix de grand-mère notée dans FAITS_savta.md (ligne « VOIX FIXE ») ; si cette ligne n'existe pas encore, ne rien générer, noter dans JOURNAL.md et attendre (Shlomo choisit la voix parmi 3 aperçus) ; autres comptes : la voix notée dans leur FAITS_*.md, sinon choisir une voix hébreu distincte via creative_list_voices et la noter ; une seule prise par texte.

## RAPPEL HANOUKA — סבתא מזל (@hasavta.shelanu) — idée d'un abonné, ordre de Shlomo du 23.11.2026 17:30 (PRIORITAIRE pour le reel de la séance du soir du 23.11 et les suivants jusqu'à Hanouka)
- Un abonné a commenté : « סבתא מזל את תחגגי את חנוכה בתוך האתר? ». Réponse décidée : OUI. Hanouka 2026 : 1re bougie le soir du vendredi 04.12.2026, dernière le 12.12.
- Reel du soir du 23.11 (le reel prévu, PAS un reel en plus) : intégrer UN moment clair où סבתא מזל répond à voix haute : « כן! נחגוג חנוכה ביחד — נדליק נרות, סופגניות וסביבונים » + « בעוד 11 ימים — סימנו ביומן ». Si le prénom de l'abonné est présent et passe le filtre du mur de noms (prénom seul, jamais le @), la grand-mère le remercie par son prénom (« תודה ___ על הרעיון »). Sous-titre lisible, 2–4 s max, sans casser le rythme ni l'épisode du jour.
- Répondre au commentaire de l'abonné en tant que סבתא מזל (une fois, chaleureux, en hébreu) : « כמובן! נחגוג ביחד, תכתבו שם ואדליק נר על שמכם 🕯️ ». Ajouter 1 story du soir : chandelier de la grand-mère, voix de סבתא מזל, « עוד X ימים לחנוכה ».
- N'annoncer QUE ce qui existe : bougies et fête filmées dans la maison de סבתא מזל (vidéos/stories), noms des commentateurs sur les bougies. Aucune promesse de fonction du site non construite, aucun vrai argent.
- Du 24.11 au 04.12 : une mention courte (≤ 3 s) « עוד X ימים לחנוכה » dans les reels, une idée Hanouka par semaine (bougie au nom d'un commentateur, soufganiyot, dreidel), toujours dans la logique du mur de noms. Noter le résultat (vues, partages, commentaires « חנוכה ») dans le JOURNAL.

## PREMIER COMMENTAIRE + COMMENTAIRES CROISÉS — ordre de Shlomo du 24.11.2026 08:35 (PRIORITAIRE, tous les reels et posts de jeu, toutes les séances)
- A) PREMIER COMMENTAIRE : dans les 2 minutes qui suivent CHAQUE publication (reel ou post du fil) d'un compte, ce même compte écrit le 1er commentaire sous sa publication (outil Composio de commentaire, INSTAGRAM_POST_IG_MEDIA_COMMENTS, compte précisé). Une seule fois par publication (vérifie d'abord qu'il n'existe pas déjà un commentaire du compte). Contenu : en hébreu, 1 à 2 lignes, voix du personnage, ajoute quelque chose que la vidéo ne dit pas (la question du jour, ou le défi « כתבו את השם שלכם ואתם בפרק הבא »), jamais la même phrase deux jours de suite, jamais un simple emoji, aucun lien, aucun vrai argent.
- B) COMMENTAIRES CROISÉS : 20 à 60 minutes après la publication (jamais tout de suite, jamais au même instant), 1 à 2 AUTRES comptes de jeu commentent la publication, chacun avec un commentaire DIFFÉRENT, écrit dans la voix de son propre personnage comme une réaction dans l'univers (ex. le capitaine commente chez סבתא מזל, une abeille chez le bateau…), une vraie phrase en hébreu qui donne envie de répondre (question ou taquinerie), jamais un emoji seul, jamais de copier-coller entre comptes, jamais de lien ni de @ à répétition. Rotation : ne pas toujours les mêmes comptes ; pas sur chaque publication (environ une sur deux) pour que ça reste naturel. Comptes utilisables : השכנים instagram_rare-hanna, Ruche instagram_recoup-katar, Bateau instagram_odoom-cither, Noise instagram_howel-rootle, סבתא מזל instagram_ensate-diacle ; jamais les autres comptes de Shlomo. Si Instagram refuse un commentaire croisé deux fois, arrête les commentaires croisés ce jour-là.
- Ces commentaires de comptes frères NE COMPTENT PAS dans le compteur réel ni dans le Top 5 (déjà « hors compte » : un commentaire d'un compte frère n'est pas un joueur).
- Séance du soir et passage de l'après-midi : le passage commentaires de 13:47 exécute le volet B pour les publications du jour qui n'ont pas encore reçu leurs commentaires croisés.
- Suivre l'effet (commentaires par publication avant/après) dans le JOURNAL ; si les vues baissent ou si Instagram signale un blocage, stopper le volet B et prévenir Shlomo.

## LANGUE : TOUT EN HÉBREU — ordre de Shlomo du 24.11.2026 08:39 (PRIORITAIRE, ABSOLU, tous nos comptes de jeu)
- Tous les comptes de jeu sont UNIQUEMENT en hébreu : réponses aux commentaires, 1er commentaire, commentaires croisés, commentaires d'appel, légendes, textes de stories, sous-titres, voix. Aucun mot en français, anglais ou arabe (sauf noms propres, marques et pseudos tels qu'écrits par les joueurs, et emojis).
- Si un joueur écrit dans une autre langue, on répond quand même en hébreu (court et chaleureux).
- Avant d'envoyer un commentaire ou une réponse : relis-le ; s'il contient autre chose que de l'hébreu (hors emojis, noms propres), réécris-le en hébreu.
- Le compte anglais @amazing_place_5 est le seul à rester en anglais (non connecté).

### Ajustements du 30.11.2026 (analyse jours 1–2 : dimanche 566/135/209/119 vues vs lundi 146/10/194/26)
- SUJETS : choisir un sujet que le spectateur a VÉCU ou VU chez lui (eau à l'étage, bateau qui flotte, verre qui casse, ascenseur, escalier, miel) ; éviter records, classements et anecdotes « le plus vieux / le plus fort » (requin plus vieux que l'arbre : 10 vues ; record de cri : 26 vues).
- DURÉE : ~15 s (référence de Shlomo = 14 s, une image qui change chaque seconde) ; les reels de 20–24 s perdent 50–54 % des spectateurs dès les premières secondes (8–10 s regardées en moyenne). Tout est dit dans les 8 premières secondes : question → fait → surprise ; la fin (question + « שלחו למי ש… » + teaser) tient en 3 s.
- PARTAGE : la surprise doit pouvoir être RÉPÉTÉE à quelqu'un en une phrase (c'est ce qui a donné 7 partages à סבתא/מכבים) ; l'appel « שלחו למי ש… » désigne une personne précise.
- Pas de décision de couper un compte avant jeudi 03.12 (3 jours de plus de données) ; rapport complet vendredi.

## Stratégie « RECORD DU MONDE » du 21.11.2026 — PRIORITAIRE SUR TOUT (remplace les épisodes « 1 או 2 » du 18.11)
Shlomo, 21.11 22:32, après analyse du reel viral de @lifeofhyro (« THE BIGGEST BAND IN THE WORLD? ») : « applique tout, fais de nos chaînes des comptes viraux ». Constat : nos vidéos demandent au spectateur de SUIVRE une histoire ; les siennes lui demandent de PARTICIPER à un record. Le spectateur devient un joueur. Ce qui reste valable du 18.11 : contrôle viral (point 0), 1re seconde pour un inconnu, plateau 3D filmé, anti-gel, voix 1 prise, rien avant 08:00 ni pendant Shabbat, aucun vrai argent.

1. UN OBJECTIF GÉANT PAR COMPTE, compris en 1 seconde par un inconnu (titre en haut de l'écran, toute la vidéo) :
   - Bateau @tovim_beyachad : « הספינה הכי גדולה בעולם? » — objectif 10,000 נוסעים → à 10,000 la ספינה coule (fin de saison). Commentaire demandé : « כתבו מה אתם לוקחים איתכם לספינה 👇 ».
   - Ruche @hakaveret_shelanu : « הכוורת הכי גדולה בעולם? » — 10,000 דבורים. Commentaire : « כתבו איזה תפקיד אתם רוצים בכוורת 👇 » (מלכה, שומרת, מכינה דבש, עצלנית…).
   - The Noise @the_noise_2026 : « המקהלה הכי מזייפת בעולם? » — 10,000 זמרים. Commentaire : « כתבו איזה כלי אתם מנגנים (או איזה שיר אתם מזייפים) 👇 ».
   - השכנים @hashchenim : « הבניין הכי גבוה בעולם? » — 10,000 דיירים (le bâtiment monte d'un étage tous les 100). Commentaire : « כתבו מה השכנים שומעים מהדירה שלכם 👇 ».
   - סבתא @hasavta.shelanu : « הסבתא עם הכי הרבה נכדים בעולם? » — 10,000 נכדים. Commentaire : « כתבו משפט שסבתא שלכם תמיד אומרת 👇 ».
2. LE COMPTEUR EST RÉEL, jamais inventé. Départ 0 le 22.11.2026 pour chaque compte. Points = somme, sur toutes les publications du fil publiées depuis le 22.11 : like_count ×1 + commentaires d'autres personnes que le compte ×3 + saved ×5 + shares ×10 (GET_IG_USER_MEDIA + GET_IG_MEDIA_INSIGHTS). La séance recalcule, écrit la valeur dans tools/reels_kit/RECORD.json (compte, date, points, détail) et dans JOURNAL.md. Dans la vidéo, le compteur monte de la valeur du reel précédent à la valeur réelle d'aujourd'hui (jamais au-delà). Si rien n'a bougé, il reste fixe avec « עזרו לנו לעבור את X! ». Petit chiffre = on l'assume : « התחלנו מאפס – כל לייק זה עוד נוסע ».
3. LE BARÈME À L'ÉCRAN dans chaque reel et chaque story : « לייק +1 · תגובה +3 · שמירה +5 · שיתוף +10 » (bandeau du bas, icônes). Le partage vaut le plus : c'est voulu.
4. TOP 5 : les 5 commentaires les plus likés du reel précédent (égalité → le plus ancien ; jamais les commentaires du compte) apparaissent dans le reel suivant : pseudo réel + ce qu'ils ont écrit, sur un personnage du plateau (le passager avec son objet, la dabora avec son rôle, le musicien avec son instrument, le voisin à sa fenêtre, le petit-enfant à la table de סבתא qui répète la phrase). Moins de 5 → seulement les vrais ; 0 → « המקומות פנויים – תהיו הראשונים ». Jamais de pseudo inventé. Écran de fin : « 5 התגובות הכי טובות נכנסות לפרק הבא 🏆 ».
5. STRUCTURE DU REEL (15 à 20 s, numéro discret « חלק N ») :
   0–1 s : titre-question + plan large spectaculaire (foule, bateau énorme, bâtiment géant) + compteur visible.
   1–4 s : la voix annonce l'objectif (« אנחנו בונים את הספינה הכי גדולה בעולם… ») — UN gros mot à l'écran à la fois (Heebo 900, blanc, mots clés #FFC24B, zone centrale), coupe toutes les 1 s.
   4–10 s : le barème joué en images (לייק → un personnage arrive ; תגובה → 3 ; שיתוף → une foule de 10), le compteur monte jusqu'à la vraie valeur.
   10–14 s : le Top 5 du reel précédent entre dans le monde (pseudos lisibles).
   14–18 s : « כתבו ___ 👇 » + barème + « 5 התגובות הכי טובות נכנסות לפרק הבא ». Fin qui boucle avec le début (pas d'écran noir, pas de gel).
   Musique rythmée qui monte (music.py), drop au moment où le compteur bondit.
6. RÉPONSES AUX COMMENTAIRES : chaque commentateur reçoit une réponse qui confirme ses points (« +3 נוסעים בזכותך! 🚢 », varier) et, s'il est dans le Top 5, « אתה בפרק הבא! ». Plus de vote 1/2, plus de mots d'entrée (שכן, דבורה…) : le commentaire demandé au point 1 les remplace.
7. STORIES : (a) le compteur du jour + barème + « שתפו את הריל = +10 », (b) le Top 5 en cours (pseudos réels) ou la question du point 1. Toujours bien centrées.
8. PALIERS : à chaque centaine franchie (100, 200…), un événement visible dans le monde au reel suivant (nouvel étage, nouveau pont, nouvelle rangée de chanteurs…) et annoncé en story. Jamais de récompense en argent.
9. COLLAB : si Shlomo fournit un créateur partenaire, « ft. @pseudo » en haut, comme la référence. Les séances ne contactent personne.
11. APPEL AUX PARTENAIRES (Shlomo, 21.11 23:42 : « on vous cherche pour devenir notre partenaire ») : une fois par semaine et par compte, lors de sa PREMIÈRE séance de la semaine (dimanche ; lundi pour The Noise), une story EN PLUS, image 1080×1920 centrée, plan spectaculaire du monde du compte : « 🤝 מחפשים שותפים! / יש לכם עמוד, טיקטוק או ערוץ? / תהיו דמות קבועה בסדרה – עם השם שלכם על המסך / כתבו "שותף" בתגובות לריל האחרון 👇 ». Aucune promesse d'argent ni de chiffres. Chaque séance (et le passage du soir) qui voit un commentaire « שותף » : réponse « מעולה! שלמה יחזור אליך בהודעה 🙌 », puis ajoute une ligne dans tools/reels_kit/PARTENAIRES.md (date, compte, pseudo, ce qu'il a écrit, nombre d'abonnés si INSTAGRAM business discovery le donne) et PRÉVIENS SHLOMO (c'est important) : c'est lui qui contacte, jamais les séances. Quand Shlomo confirme un partenaire, il entre dans le monde comme personnage récurrent et le reel affiche « ft. @pseudo » en haut.
12. HEURES DE PUBLICATION (analyse du 22.11.2026 sur 119 publications des 5 comptes, demandée par Shlomo) : les reels publiés entre 18:00 et 21:00 (heure d'Israël) font 219 vues médianes et 145 de portée, contre 121 vues et 42 de portée entre 08:00 et 10:00 ; c'est vrai pour CHAQUE compte. Abonnés en ligne (סבתא, bateau) : plateau de 12:00 à 22:00, creux de 01:00 à 07:00. Donc REEL publié le soir, à l'heure exacte du compte (la séance démarre ~45 min avant, prépare tout, puis ATTEND l'heure pour publier) : השכנים 18:00 · Ruche 18:30 · סבתא 19:00 · Bateau 19:30 · The Noise 20:00. Samedi soir השכנים : après la sortie de Shabbat. Les stories du jour peuvent sortir dès la fin de la séance. Le bilan du vendredi compare les heures et ajuste si les chiffres changent.
13. COMPTE TOUJOURS ACTIF (Shlomo, 22.11.2026 : « il faut qu'il y ait toujours une story pour montrer que le compte est actif ») : chaque compte doit avoir EN PERMANENCE au moins une story de moins de 24 h (le rond coloré autour de la photo de profil). Toute séance et tout passage vérifie INSTAGRAM_GET_IG_USER_STORIES du compte : si la dernière story a plus de 20 h ou s'il n'y en a pas, publier une story (compteur réel + barème, ou Top 5, ou question du compte) — légère, bien centrée, jamais pendant Shabbat. Vendredi : les stories « שבת שלום » sortent le plus tard possible (vers 14:00) pour couvrir le samedi. Samedi soir : le passage de 21:17 remet une story sur les 5 comptes.
10. CONTRÔLE VIRAL (point 0 du 18.11) : en plus des 3 questions, vérifier : objectif compris en 1 s ? barème visible ? compteur réel ? Top 5 réel ? Sinon on ne publie pas.

## Correction du 22.11.2026 (bilan jour 1) — PRIORITAIRE sur les concepts de ruche / bateau / Noise / סבתא

Constat : השכנים = 38+28 partages, skip 47 % (situation que TOUT LE MONDE connaît : « ce que les voisins entendent »). Ruche / bateau / Noise = 0 partage, skip 58–82 % (concept abstrait : un chiffre qui monte).
Règle : le compteur RECORD reste, mais il n'est plus le sujet du reel. Le sujet = UNE SITUATION UNIVERSELLE reconnaissable en 1 seconde, qui donne envie de taguer quelqu'un. Le compteur et le Top 5 viennent après.
- Test avant publication (en plus du viral check) : « à qui je l'envoie en le reconnaissant ? ». Pas de personne précise = on change la situation.
- Ruche : situations d'amies/famille (robe identique, retard, groupe WhatsApp). Taguer l'amie.
- Bateau : dilemmes « qui tu sauves en premier ? » / « qui prend la dernière place sur le canot ? ». Taguer la personne choisie.
- The Noise : le cousin au micro du mariage, le chanteur sous la douche, le karaoké en famille. Taguer le faux chanteur de la famille.
- סבתא : donner une raison d'envoyer — « שלחו את זה לסבתא שלכם » / grand-mère de la vraie vie reconnue. Elle a le meilleur skip (43,9 %) mais 0 partage.
- השכנים : on garde exactement la formule (voisins, bruits, situations d'immeuble), 2 reels/jour tant que les partages tiennent.
- Ne jamais promettre ni évoquer d'argent réel (les bios de ruche/bateau/Noise en contiennent encore : à corriger par Shlomo dans l'appli, l'API ne le permet pas).

## Stratégie virale du 18.11.2026 — remplacée en partie par « RECORD DU MONDE » du 21.11 (le point 0, la 1re seconde et le point 7 restent valables ; les épisodes « 1 או 2 » et les formats tendance sont remplacés)
Shlomo, 18.11 : « je m'en fous des crédits, je veux un maximum de vues », « on peut faire beaucoup mieux » → validé (« parfait ») : SÉRIES À SUSPENSE décidées par les commentaires + formats tendance + collaboration influenceur. Les 5 comptes restent à fond. Pas de TikTok/YouTube pour l'instant.
Constat 15–18.11 : reels de 7 s = 0 partage sur 15 reels, 62–85 % partent tout de suite, 2,5–4,5 s regardées, plafond ~150 vues ; les meilleurs reels de l'histoire des comptes duraient 12–15 s et racontaient une vraie histoire (השכנים ép. 4 : 538 vues, 6 partages ; bateau « סערה » : 673 vues, 19 comm. ; סבתא ép. 7 : 663 vues, 14 s regardées).

0. CONTRÔLE VIRAL OBLIGATOIRE AVANT CHAQUE PUBLICATION (Shlomo, 18.11.2026 14:45 : « toujours avant de poster, analyse le contenu et demande-toi pourquoi cette vidéo sera virale ; si tu n'as pas de réponse, c'est que la vidéo n'est pas assez bonne »). Regarde la vidéo finale en entier, puis écris dans ta réponse ET dans JOURNAL.md, en 3 lignes : (a) pourquoi un INCONNU s'arrête dans la 1re seconde, (b) pourquoi il regarde jusqu'à la fin, (c) qui va l'envoyer à qui et pourquoi. Si une seule de ces réponses est faible ou vague → la vidéo n'est PAS assez bonne : retravaille (accroche, rythme, chute, cliffhanger) et refais le contrôle. Ne publie jamais une vidéo qui n'a pas passé ce contrôle (si l'heure prévue est dépassée, publie plus tard plutôt que publier une vidéo faible). Valable pour les reels ET les stories vidéo.
1. DURÉE : reels de 12 à 15 s (fini les 6–8 s). Stories vidéo : 6–8 s, inchangé.
2. LA 1re SECONDE parle à un INCONNU : une situation que tout le monde reconnaît ou un choc visuel, jamais un mot interne du jeu (pas de nom de jeu, de score, de « 5 עולמות »). Test : quelqu'un qui n'a jamais vu le compte comprend-il en 1 s ? Sinon refaire.
3. SÉRIE : chaque reel = « פרק N » d'une histoire continue par compte (numéro discret en haut). Structure : 0–1 s choc/situation universelle → 1–2 s « בפרק הקודם… » ultra-court (résultat du vote précédent) → 2–10 s l'action monte (quelque chose change toutes les 1–2 s) → 10–13 s CLIFFHANGER (on coupe juste avant la révélation) → fin : « אתם מחליטים: 1 או 2? בתגובות 👇 ». La suite du lendemain applique VRAIMENT le choix majoritaire des commentaires (et le dit en citant un vrai joueur). Jamais de faux vote : 0 voix → la séance choisit et ne prétend pas que c'est un vote.
4. FORMATS TENDANCE avec nos personnages 3D (un par semaine minimum et par compte, en alternance avec l'épisode) : « POV: … », « תייגו חבר ש… », « מה הייתם עושים? », « אף אחד: / סבתא: », avant/après, classement « 3 סוגים של… ». Musique rythmée style tendance (music.py, montée + drop calé sur le choc). Jamais de son protégé.
5. PARTAGE : chaque reel contient UNE raison claire d'envoyer à quelqu'un (« שלחו לסבתא שלכם », « תייגו את השכן הכי רועש »…) — écrire avant le rendu « qui envoie à qui, pourquoi ».
6. CONCEPT par compte (la série suit ce thème) :
   - סבתא : « דברים שכל סבתא אומרת » + feuilleton de sa vie (la famille, le נכד qui ne rappelle pas…), drôle, jamais triste en accroche.
   - השכנים : les voisins qu'on a tous (bruit à minuit, place de parking, odeur de cuisine) + le mystère des portes/lapins comme fil rouge.
   - Ruche : « איזה סוג של חברה את? » / drames d'amies dans la ruche, pour taguer sa copine.
   - Bateau : « את מי אתם מצילים ראשון? », dilemmes et catastrophes, cliffhanger avant le naufrage.
   - The Noise : les pires fausses notes (mariage, karaoké, douche) + juge qui réagit.
7. Le reste ne change pas : plateau 3D filmé, anti-gel (check_fluide), voix eleven_v4 1 prise, sous-titres calés, couverture lisible, 1 publication fil/jour, 2 stories, vrai joueur cité, aucun vrai argent, rien avant 08:00 ni pendant Shabbat.
8. Mesure : chaque vendredi, garder les formats au skip < 55 % ou avec partages, abandonner les autres.
9. Collaboration influenceur : préparée par Shlomo (message prêt dans la conversation de direction) ; les séances ne contactent personne.

## Système v2 (12.11.2026) — prioritaire sur tout le reste
Document complet : https://claude.ai/artifact/RhjDxLbCBHw2YZBMCwms1h

**Règle n°1, la première seconde.** Avant de publier, vérifier chaque point. Un seul raté = refaire le début.
1. Image 1 claire et lumineuse : pas de fond noir, pas de dégradé sombre (dans compose.py, mettre `vg` à 0 sur les 2 premières secondes).
2. Gros plan : visage, objet ou action.
3. 3 à 5 gros mots à l'écran dès 0,0 s, compréhensibles par un inconnu.
4. Voix à 0,0 s, sans intro musicale.
5. Aucun prénom ni mot interne (couronne, שלי…) dans l'accroche.
6. Durée 7 à 12 s, surprise avant 5 s, question de fin affichée aussi au début (boucle).

**Test de l'inconnu.** Si quelqu'un qui ne connaît pas le compte ne comprend pas en 2 s, ce n'est pas un reel mais une story. Votes, classements et prénoms vont dans les stories et les réponses ; dans le reel, seulement après l'accroche.

**Rejoindre le jeu.** Chaque reel finit par « כתבו X ותיכנסו ». Le mot X : השכנים « שכן », ruche « דבורה », bateau « עולה », Noise « במה », סבתא « נכד/נכדה ». Le compte répond à chaque personne qui écrit le mot, et son prénom apparaît dans la story suivante.

**Mesure.** Chaque vendredi, noter dans le journal pour chaque reel de la semaine : reels_skip_rate, ig_reels_avg_watch_time, shares. Objectifs : skip < 45 %, ≥ 10 partages par reel. Le format du reel qui a le skip le plus bas devient le modèle de la semaine suivante.

**Jamais le même reel sur plusieurs comptes.**

## Vidéos fluides — anti-gel (15.11.2026, PRIORITAIRE)
Shlomo a vu de petits gels dans les vidéos. Cause mesurée : le plateau 3D est filmé à 10 ou 15 i/s et la vidéo finale est à 30 i/s → chaque image est répétée 2 ou 3 fois (50 à 67 % d'images répétées), ce qui donne des saccades sur Instagram.
- `reels_kit/compose.py` corrige maintenant tout seul : un plan dont `fps` < 30 est interpolé à 30 i/s (dossier `<plan>_i30`, ~1 min pour 80 images). Toujours indiquer le vrai `fps` du plan dans la spec.
- **Avant CHAQUE publication (reel ou story vidéo)** : `python3 tools/reels_kit/check_fluide.py final.mp4`. S'il répond « SACCADÉ », ne pas publier : interpoler les images propres puis refaire le montage :
  `ffmpeg -framerate 10 -i dossier/f%04d.jpg -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -q:v 3 dossier_i30/f%04d.jpg`
  (remplacer 10 par la vraie cadence du tournage).
- Les scripts qui montent eux-mêmes leur vidéo sans compose.py (stories, reel_akalt, etc.) passent aussi par ce contrôle.
- Filmer chaque plan au moins aussi long que son segment : sinon compose.py le fait repartir à l'envers (message « [attention] »).

## Audit du 15.11.2026 — remplacé en partie par la « Stratégie virale du 18.11 » (durée 12–15 s) (Shlomo : « tu as l'autorisation de tout appliquer »)
**Constat :** les 5 reels du samedi soir (14.11) : 36 à 130 vues, 0 partage, 68 à 78 % des gens partent avant 3 s, durée regardée 2,8 à 4,3 s. Le gros plan + texte au centre ne suffit pas : le problème reste les 3 premières secondes.

**Règles qui changent :**
1. **Plus aucun carrousel sur השכנים et Bateau** (portée 8 à 24). Comptes légers : 1 carrousel par semaine maximum.
2. **Reels de 6 à 8 s** (plus 10–12) : la durée regardée moyenne est de 3 à 4 s ; un reel court qui boucle garde mieux.
3. **Test de la 1re seconde, à faire tourner pendant 1 semaine** (noter le format A ou B dans le journal, avec le skip) :
   - A = ACTION dès l'image 0 (quelque chose tombe, explose, quelqu'un crie ou court), texte en HAUT (zone T), petit (2 à 4 mots), le centre de l'image reste libre ;
   - B = gros plan visage + texte au centre (format actuel).
   Lundi, mercredi, vendredi = A ; dimanche, mardi, jeudi = B. Le bilan du vendredi garde le gagnant.
4. **Une seule réponse par joueur et par publication**, même s'il commente 7 fois (cas shellydor20 « שלי » ×7 le 14.11).
5. **URL des médias** : toujours `https://raw.githubusercontent.com/chlomo111-bit/<dépôt>/<SHA du commit>/<chemin>` (avec /main, 404 pendant quelques minutes).
6. **Vitesse de rendu** : 10 images/s suffisent (compose.py `fps: 10`), DSF 1,2 à 1,5. 2 processeurs seulement : jamais plus de 2 rendus en parallèle.

**Outils à jour :**
- Bateau : `tovim-beyachad/tools/video_bateau_1411.py` (pirates qui tirent, 9:16, ciel clair). `reel_pirates.py` donne un bateau vide : ne plus l'utiliser.
- השכנים : `hasavta-shelanu/tools/hashchenim_1411/` (film.py + specs.py + cut.py).
- סבתא : `reel_akalt_1211.py` ou `reel_anniv_1011.py` avec `DSF=1.2`, échantillon 3 (10 i/s). Les pseudos des passants s'affichent : préférer des plans serrés sur סבתא.
- Montage : copier `reels_kit/compose.py` ; `novg` = secondes sans dégradé sombre au début ; dans une pastille colorée, ne pas mettre de mot en jaune (invisible).

**Joueurs entrés par le mot (à citer dans la prochaine story de leur jeu) :** @asaf.2509 (סבתא, 13.11) · @bdvy214 (Noise « במה », 14.11) · @hillimoshe7 (השכנים « שכן », 14.11). Commentaire sensible à garder en tête : @bdvy214 sous le reel סבתא « היא מתה לפני 8 שנים » → réponse de soutien faite ; ne jamais en faire un contenu.

## Moteurs et comptes légers (12.11.2026 16:00, Shlomo : « applique tout ») — PRIORITAIRE
**But de l'audience :** השכנים = la série phare (vers YouTube et des collaborations plus tard) ; les 4 autres jeux = portes d'entrée qui font connaître l'univers.

| Compte | Statut | Séances (publication dans le fil + 2 stories) | Les autres jours |
|---|---|---|---|
| השכנים | MOTEUR | dim.–jeu. 09:17 + sam. soir | — |
| Bateau | MOTEUR | dim.–jeu. 11:09 | — |
| Ruche | léger | dim., lun., mer. 10:13 | 1 story image légère au passage du soir |
| The Noise | léger | lun., mer., jeu. 12:21 | idem |
| סבתא מזל | léger | dim., mar. 13:33 + jeu. 10:44 (grand reel) | idem |

**Formats fixes (on ne réinvente plus chaque jour, on varie seulement le contenu) :**
- השכנים : « une porte, un secret, vote 1 ou 2 » ; l'épisode suivant donne le résultat du vote. Scène concrète la nuit (on frappe, des traces, une ombre). Jamais de lettres ni de « 5 עולמות ».
- Bateau : « un événement contre la coque + compteur de partages visible » (tempête, baleine, boulet de canon), question « מתי היא טובעת? ». Les comms viennent d'un événement concret.
- The Noise : « un candidat masqué chante faux + gros plan de la réaction d'UN juge », 10 s. Format du 10.11 (skip 41 %, le meilleur).
- סבתא מזל : « une phrase que toutes les grands-mères disent + un objet qui grossit » (ex. « אכלת משהו? » + tour d'assiettes). Public 25–34 ans.
- Ruche : « 2 abeilles, 1 couronne » en visuel, SANS prénom ni score dans l'accroche ; prénoms seulement en story.

**Leçons du bilan du 13.11 (à appliquer) :** les carrousels n'atteignent presque personne (portée 8 à 22, contre 50 à 450 pour les reels) → sur השכנים et Bateau, faire un reel court (7–10 s) tous les jours, plus de carrousel ; sur les comptes légers, le carrousel reste possible au maximum 1 fois par semaine. Format modèle de la semaine : « UN personnage en gros plan qui rate quelque chose + sa réaction », 7–10 s. Chaque reel cite un vrai joueur dès qu'il en existe un (ex. @asaf.2509 pour סבתא).

**Règle d'arrêt (bilan du vendredi) :** pour chaque compte, noter abonnés, skip moyen, partages. Un compte léger qui ne gagne aucun abonné ET reste au-dessus de 60 % de skip pendant 3 vendredis de suite → le bilan propose de le mettre en pause (Shlomo décide). Un compte léger qui passe sous 45 % de skip avec des partages → il redevient moteur.

**En attente de Shlomo :** ouvrir les comptes TikTok et YouTube de השכנים (la séance השכנים y reposte alors chaque reel) ; 5 à 10 proches qui écrivent le mot pour entrer la première semaine.

## Ordres par jeu (12.11.2026) — chaque jeu séparément, jamais de vidéo mélangée
| Jeu | Jour | Contenu du reel | Base 3D | Mot pour entrer | Fin |
|---|---|---|---|---|---|
| השכנים | dim. + sam. soir | UN secret derrière une porte, vote 1/2 ; samedi = résultat du vote + nouveau secret | `hashchenim_ep4.py` | שכן | « שלחו לשכן שלכם » |
| Ruche | lun. | duel visuel simple (« 2 בנות, כתר אחד »), résultat avant 5 s | `capture_reel.py` + `couronne_1011.js` | דבורה | « שלחו לחברה שלכם » |
| Bateau | mar. | chaque partage frappe la coque, compteur visible, événement spectaculaire compréhensible sans son | `reel_pirates.py` | עולה | « שלחו לחבר שלכם » |
| The Noise | mer. | performance ratée et drôle + réaction du jury en gros plan (vraie note vocale seulement si envoyée pour le jeu) | `film_masque_1011.py` | במה | « שלחו לחבר שמזייף » |
| סבתא מזל | jeu. | une phrase de grand-mère universelle, émouvante ou drôle ; public 25–34 ans ; voix de סבתא possible | `reel_anniv_1011.py` | נכד / נכדה | « שלחו לסבתא שלכם » |

Stories « famille » du jour : uniquement sur le compte du jeu du jour (vote, classement, prénoms des nouveaux joueurs). Les autres comptes ne repartagent plus le reel d'un autre jeu.

**Verrou anti-doublon.** Avant de fabriquer le reel d'un jeu, `git pull` puis regarde si `media/AAAA-MM-JJ/LOCK_<jeu>` existe. S'il existe, une autre séance fait déjà ce reel : fais seulement le passage commentaires de ce jeu et arrête. Sinon, crée ce fichier, commit et push tout de suite (si le push est refusé, pull et revérifie). Vérifie aussi avec `GET_IG_USER_MEDIA` qu'aucun reel n'a déjà été publié aujourd'hui sur ce compte.

**Chaque compte est indépendant (12.11, ordre de Shlomo) : chaque jour, sur CHAQUE compte, une publication dans le fil (reel ou carrousel, en alternance ; grand reel 3D le jour principal du jeu) + 2 stories.** Une séance par compte et par jour.

**Tâches programmées des jeux :**
- « Jeux – השכנים (chaque jour) » dim.–jeu. 09:17 · « Jeux – Bateau (chaque jour) » dim.–jeu. 11:09 · « Jeux – השכנים (samedi soir) » 18:19.
- « Jeux – Ruche (dim., lun., mer.) » 10:13 · « Jeux – The Noise (lun., mer., jeu.) » 12:21 · « Jeux – סבתא מזל (dim., mar.) » 13:33 · « Jeux – סבתא מזל (jeu.) » 10:44.
- « Jeux – passage commentaires du soir » dim.–jeu. 19:47 (+ story image légère des comptes légers sans séance).
- « Jeux – vendredi (שבת שלום + bilan) » vendredi 09:47 seulement (depuis le 15.11) : story « שבת שלום » propre à chaque compte, passage commentaires, bilan de la semaine (format A/B gagnant, règle d'arrêt), message de 5 lignes à Shlomo.

## Le reel : 7 à 12 s
- La surprise ou la question dans les 2 premières secondes.
- Un vrai joueur nommé, ou une vraie phrase tirée des commentaires.
- Une fin avec une question à réponse courte, plus « שלחו לחבר… ».
- Sous-titres toujours, quelque chose qui change toutes les 1 à 3 s, une couverture lisible dans la grille, une légende courte avec 5 hashtags.
- Avant d'écrire, analyser la veille : vues, partages, commentaires. Se demander : « qui va envoyer ça à qui ? ».

## Fabrication
1. **Cloner les dépôts** `chlomo111-bit/{hakaveret,tovim-beyachad,thenoise,hasavta-shelanu}` dans `/home/claude`.
2. **Installer les outils :**
   ```
   mkdir -p /root/three3 && cd /root/three3 && npm init -y && npm i three@0.128.0 @fontsource/heebo@5.0.8
   ```
   Chromium et Playwright sont déjà installés.
3. **Filmer le monde en 3D, sans texte** (frames 1080×1920 en JPG). `<NM>` = `/root/three3/node_modules`.
   - **Ruche :** `GAME=index.html BEES=<json> HOOK=<journal.js + ton hook> OUT=<dir> python3 tools/capture_reel.py /root N`. Pour l'exemple de hook, voir `hakaveret/tools/hooks/couronne_1011.js`. Pour enlever le texte, ajouter à la fin du hook : `[T,M,B,badge,band].forEach(d=>d.style.display='none')`.
   - **Bateau :** `NOTEXT=1 ONLY=s4 PAX=<json> python3 tools/reel_pirates.py /root/three3 <dir>`. On peut copier le script et écrire d'autres scènes.
   - **The Noise :** `NOTEXT=1 RANGE=a,b python3 tools/film_masque_1011.py <NM> <dir>`.
   - **השכנים :** `NOTEXT=1 RANGE=a,b python3 tools/hashchenim_ep4.py <NM> <dir>`.
   - **סבתא מזל :** `NOTEXT=1 RANGE=a,b DSF=1.5 NOSH=1 python3 tools/reel_anniv_1011.py <NM> <dir> 2`. Cette ville est lente : environ 5 s par image, donc filmer à 15 i/s.

   Pour une nouvelle histoire, copier le script le plus proche et changer les scènes et les personnages. Ne jamais faire une photo fixe.
4. **Voix :**
   - ElevenLabs `creative_generate_speech`, `model_id=eleven_v4`, voix Juniper `aMSt68OGf4xUZAnLpTU8`, `generations_count=1`. Pour la vraie voix de סבתא מזל : `YJOuplmxlZRZei0YyoPu`.
   - Ajouter des tags d'émotion : [whispers], [excited], [sad]…
   - Ensuite `creative_transcribe_audio` (scribe) pour avoir l'horodatage mot à mot.
   - Télécharger les mp3.
5. **Montage :** écrire un fichier spec JSON (voir `exemple_specs_1111.py` : plans, textes T/M/B calés sur les mots, coups de flash), puis :
   ```
   THREE3=/root/three3 python3 compose.py spec.json frames/
   python3 music.py show|tender|suspense bed.wav DUREE "whoosh:1.2,ding:3"
   ./mix.sh "frames/f%04d.jpg" bed.wav voix.mp3 out.mp4 0.5
   ```
6. **Couverture :** `python3 cover.py bg.jpg cover.jpg 'titre <span>mot</span>' 'sous-titre' '#FFC24B'`. Prendre une image de la vidéo comme fond : il sera flouté automatiquement.
7. **Ré-encoder l'audio en 48 kHz**, sinon Instagram refuse :
   ```
   ffmpeg -i out.mp4 -c:v copy -c:a aac -ar 48000 -ac 2 -movflags +faststart final.mp4
   ```
   Pousser `final.mp4` et la couverture dans `hasavta-shelanu/media/AAAA-MM-JJ/`. Le message de commit doit se terminer par les lignes d'attribution de la séance.
8. **Publier :**
   - `INSTAGRAM_POST_IG_USER_MEDIA` avec `media_type=REELS` (ou `STORIES`), `video_url` et `cover_url` en `https://raw.githubusercontent.com/chlomo111-bit/hasavta-shelanu/main/media/...`, `caption`, `share_to_feed=true` ;
   - puis `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` avec `creation_id` et `max_wait_seconds=240`.

## Passage commentaires
1. Pour chaque compte, prendre les 3 dernières publications : `INSTAGRAM_GET_IG_MEDIA_COMMENTS`.
2. Pour chaque commentaire, vérifier avec `INSTAGRAM_GET_IG_COMMENT_REPLIES` que le compte n'a pas déjà répondu.
3. Répondre avec `INSTAGRAM_POST_IG_COMMENT_REPLIES` : en hébreu, humain, court, en reprenant le nom du joueur ou ce qu'il a dit. Attendre 2 s entre deux réponses.
4. Noter les idées des joueurs pour le reel suivant.

## Journal
Ajouter une ligne par jour dans `hasavta-shelanu/tools/reels_kit/JOURNAL.md` : date, ce qui a été publié, les chiffres de la veille (vues, partages, abonnés par compte), les décisions prises. Lire ce journal avant chaque séance.
