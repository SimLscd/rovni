"""Écrit les six pages du site. python3 fabrique.py"""
import pathlib
MAIL="simlscd.dev@gmail.com"; BASE="https://simlscd.github.io/rovni/"; ICI=pathlib.Path(__file__).parent
def page(lang,nom,titre,sous,corps):
    fr=lang=="fr"; r="../" if fr else ""; f="" if nom=="index" else nom+".html"
    nav=[("index","Accueil" if fr else "Home"),("support","Assistance" if fr else "Support"),("privacy","Confidentialité" if fr else "Privacy")]
    liens="".join(f'<a href="{"./" if n=="index" else n+".html"}"{" aria-current=page" if n==nom else ""}>{t}</a>' for n,t in nav[1:])
    autre=f'<a href="{"../" if fr else "fr/"}{f}" lang="{"en" if fr else "fr"}" hreflang="{"en" if fr else "fr"}">{"English" if fr else "Français"}</a>'
    h=f'''<!doctype html>
<html lang="{lang}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre if nom=="index" else titre+" · Rovni Widget"}</title>
<meta name="description" content="{sous}">
<meta name="theme-color" content="#2B6BFF">
<link rel="canonical" href="{BASE}{"fr/" if fr else ""}{f}">
<link rel="icon" href="{r}icone.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}style.css">
<header>
<nav class="haut"><a class="marque" href="./"><img src="{r}rovni.svg" alt="" width="34" height="34">Rovni Widget</a>{liens}{autre}</nav>
<div class="titre"><h1>{titre}</h1><p>{sous}</p></div>
</header>
<main>
{corps.strip()}
</main>
<footer>© 2026 Simon Lascaud</footer>
</html>
'''
    d=ICI/("fr" if fr else ""); d.mkdir(exist_ok=True); (d/(nom+".html")).write_text(h,encoding="utf-8")
m=f'<a href="mailto:{MAIL}">{MAIL}</a>'
APPLE_EN="https://www.apple.com/legal/privacy/"; EULA="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

page("en","index","Widgets for every part of your day","Rovni brings widgets to your iPhone and iPad Home Screen and Lock Screen: time, weather, activity, music, calendar and more.",f'''
<h2>Made to be looked at</h2>
<p>Pick a collection, choose a color, and add the widget to your Home Screen. Buttons on many widgets work right there, without opening the app: log a glass of water, check off a reminder, start a timer or play a quick game.</p>
<h2>Your data stays with you</h2>
<p>Rovni has no account and no server. Your data goes straight from each service to your device. <a href="privacy.html">Read the privacy policy</a>.</p>
<h2>Need a hand?</h2>
<p><a href="support.html">See the answers to common questions</a>, or write to {m}.</p>
''')
page("fr","index","Des widgets pour chaque moment de ta journée","Rovni pose des widgets sur l’écran d’accueil et l’écran verrouillé de ton iPhone et de ton iPad : heure, météo, activité, musique, calendrier et bien d’autres.",f'''
<h2>Faits pour être regardés</h2>
<p>Choisis une collection, une couleur, puis pose le widget sur ton écran d’accueil. Beaucoup de widgets ont des boutons qui marchent sur place, sans ouvrir l’app : ajouter un verre d’eau, cocher un rappel, lancer un minuteur ou jouer une partie.</p>
<h2>Tes données restent chez toi</h2>
<p>Rovni n’a ni compte ni serveur. Tes données vont directement de chaque service à ton appareil. <a href="privacy.html">Lire la politique de confidentialité</a>.</p>
<h2>Besoin d’aide ?</h2>
<p><a href="support.html">Vois les réponses aux questions courantes</a>, ou écris à {m}.</p>
''')

def qr(l): return "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in l)
page("en","support","Support","A question, a bug, an idea for a widget? Write to us.",f'''
<div class="contact"><p>Email {m}. Include your device model, your iOS version and, if you can, a screenshot.</p></div>
<h2>Common questions</h2>
{qr([
("How do I add a Rovni widget?","Touch and hold an empty area of the Home Screen, tap Edit, then Add Widget, and search for “Rovni”. Choose a size and tap Add Widget. To change what it shows, touch and hold the widget and tap Edit Widget."),
("How do I add one to the Lock Screen?","Touch and hold the Lock Screen, tap Customize, choose Lock Screen, then tap the area below the time and pick Rovni."),
("A widget shows old data. What can I do?","iOS decides when widgets refresh, usually every 15 minutes to a few hours. Opening Rovni refreshes them. Also check that you have allowed the access the widget needs in Settings, Apps, Rovni Widget."),
("What does Rovni+ include?","The app is free with a selection of widgets. Rovni+ unlocks all the others, with a yearly subscription or a one-time lifetime purchase. The price is shown in the app, in your currency, before you buy."),
("I bought Rovni+ and it is still locked.","Open the Rovni+ page in the app and tap Restore Purchases. Use the same Apple Account you bought it with."),
("How do I cancel my subscription?","On your device, open Settings, tap your name, then Subscriptions, and choose Rovni. Rovni+ stays active until the end of the period you paid for. Deleting the app does not cancel a subscription. The lifetime purchase is not a subscription: there is nothing to cancel."),
("How do I get a refund?",'Apple handles payments and refunds. Make your request at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.'),
])}
<p style="margin-top:28px"><a href="privacy.html">Privacy policy</a> · <a href="{EULA}">Terms of use</a></p>
''')
page("fr","support","Assistance","Une question, un bug, une idée de widget ? Écris-nous.",f'''
<div class="contact"><p>Écris à {m}. Indique ton modèle d’appareil, ta version d’iOS et, si tu peux, joins une capture d’écran.</p></div>
<h2>Questions courantes</h2>
{qr([
("Comment ajouter un widget Rovni ?","Touche longuement une zone vide de l’écran d’accueil, touche Modifier, puis Ajouter un widget, et cherche « Rovni ». Choisis une taille et touche Ajouter le widget. Pour changer ce qu’il affiche, touche longuement le widget, puis Modifier le widget."),
("Comment en poser un sur l’écran verrouillé ?","Touche longuement l’écran verrouillé, touche Personnaliser, choisis Écran verrouillé, puis touche la zone sous l’heure et prends Rovni."),
("Un widget affiche de vieilles données. Que faire ?","iOS décide du moment où les widgets se mettent à jour, en général de toutes les 15 minutes à quelques heures. Ouvrir Rovni les met à jour. Vérifie aussi que tu as autorisé l’accès dont le widget a besoin dans Réglages, Apps, Rovni Widget."),
("Que contient Rovni+ ?","L’app est gratuite avec une sélection de widgets. Rovni+ débloque tous les autres, avec un abonnement annuel ou un achat unique à vie. Le prix s’affiche dans l’app, dans ta monnaie, avant l’achat."),
("J’ai acheté Rovni+ et tout est encore verrouillé.","Ouvre la page Rovni+ dans l’app et touche Restaurer mes achats, avec le compte Apple qui a servi à l’achat."),
("Comment résilier mon abonnement ?","Sur ton appareil, ouvre Réglages, touche ton nom, puis Abonnements, et choisis Rovni. Rovni+ reste actif jusqu’à la fin de la période payée. Supprimer l’app ne résilie pas l’abonnement. L’achat à vie n’est pas un abonnement : il n’y a rien à résilier."),
("Comment être remboursé ?",'Apple gère les paiements et les remboursements. Fais ta demande sur <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.'),
])}
<p style="margin-top:28px"><a href="privacy.html">Politique de confidentialité</a> · <a href="{EULA}">Conditions d’utilisation</a></p>
''')

page("en","privacy","Privacy policy","Rovni has no account, no server, no ads and no tracking.",f'''
<p class="doux">Last updated: December 30, 2026</p>
<h2>In short</h2>
<ul>
<li>We never receive what your widgets show: no health data, no calendar, no photos, no location.</li>
<li>The only information about you that reaches us is your Rovni+ purchase, without your name or email.</li>
<li>The services you connect receive requests straight from your device, never through us.</li>
</ul>
<h2>Who is responsible</h2>
<p>Rovni Widget is published by Simon Lascaud, based in France. Contact: {m}.</p>
<h2>What stays on your device</h2>
<p>Rovni asks for each permission only when a widget needs it, and you can say no.</p>
<ul>
<li><b>Health:</b> steps, activity, workouts, heart, sleep, mindfulness and water are read to draw your widgets. If you log water in a widget, it is saved in the Health app. Health data never leaves your device.</li>
<li><b>Calendar and reminders:</b> shown in your widgets. They stay on your device, unless you turn on the daily brief (see below).</li>
<li><b>Photos:</b> only the ones you choose, copied on your device.</li>
<li><b>Apple Music:</b> the current song, to show and control it.</li>
<li><b>What you type:</b> notes, dates, lists and settings.</li>
<li><b>Keys and sign-ins</b> for the services you connect, kept in the iOS Keychain.</li>
</ul>
<h2>Location</h2>
<p>If you tap the button to find your city, Rovni reads your location once and rounds it to about one kilometer. You can also type the name of a city instead. The city is stored on your device. Its coordinates are sent to Apple to get the weather and, if you use the fuel price widget, to the French government’s open data service (data.economie.gouv.fr).</p>
<h2>Purchases</h2>
<p>Apple handles payment: we never see your card. To know whether Rovni+ is active, the app uses <a href="https://www.revenuecat.com/privacy">RevenueCat</a>, which acts on our behalf. RevenueCat receives a random identifier, the purchase and its status, your country, and technical information such as the app version and device type. We also use this to count sales and compare offers. It is not linked to your name or email. RevenueCat processes data in the United States. The legal basis is the contract you enter into when you buy, and our legitimate interest in measuring sales.</p>
<h2>Services your widgets contact</h2>
<p>To show public information, your device contacts the service that provides it. Like any website, that service sees your IP address. This happens only for the widgets you use.</p>
<ul>
<li><b>Public information:</b> <a href="{APPLE_EN}">Apple Weather</a>, CoinGecko, Frankfurter, Hacker News, the news feed you choose, Lichess, Wikimedia, Free Use Bible API, Nager.Date, USGS, NOAA, The Space Devs, CelesTrak and data.economie.gouv.fr.</li>
<li><b>Accounts you choose to connect or follow:</b> Slack, Linear, GitHub, Stripe, Spotify, YouTube, X, Bluesky, Mastodon, and Claude or OpenAI usage. Your device talks to them directly, with your own key. Their privacy policies apply.</li>
</ul>
<h2>Daily brief with Claude</h2>
<p>The daily brief is off until you set it up with your own Anthropic key. If you do, your device sends the day’s events, reminders and weather to Anthropic, which writes the summary. Nothing else is sent, and never your health data. Remove the key to stop. <a href="https://www.anthropic.com/legal/privacy">Anthropic’s privacy policy</a> applies.</p>
<h2>No ads, no tracking</h2>
<p>Rovni contains no advertising and no tracking tool. We do not sell data.</p>
<h2>How long data is kept</h2>
<p>What is on your device stays until you delete it or remove the app. Keys kept in the Keychain can outlast the app: disconnect the service in Rovni first to erase them. Purchase records are kept as long as Rovni+ is offered and as accounting law requires.</p>
<h2>Your rights</h2>
<p>You can ask to access, correct, delete or receive your data, or object to its use, by writing to {m}. Purchases carry no name, so we may ask for the date and order number to find yours. You can also contact your data protection authority; in France, the <a href="https://www.cnil.fr">CNIL</a>.</p>
<h2>Children</h2>
<p>Rovni is not aimed at children, and we do not knowingly collect their data.</p>
<h2>This website</h2>
<p>These pages use no cookies. They are hosted by GitHub, which may record your IP address for security. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version is posted here with its date.</p>
''')
page("fr","privacy","Politique de confidentialité","Rovni n’a ni compte, ni serveur, ni publicité, ni pistage.",f'''
<p class="doux">Dernière mise à jour : 30 décembre 2026</p>
<h2>En bref</h2>
<ul>
<li>Nous ne recevons jamais ce que montrent tes widgets : ni santé, ni calendrier, ni photos, ni position.</li>
<li>La seule information sur toi qui nous parvient est ton achat de Rovni+, sans ton nom ni ton e-mail.</li>
<li>Les services que tu connectes reçoivent des demandes directement de ton appareil, jamais par nous.</li>
</ul>
<h2>Qui est responsable</h2>
<p>Rovni Widget est édité par Simon Lascaud, en France. Contact : {m}.</p>
<h2>Ce qui reste sur ton appareil</h2>
<p>Rovni demande chaque autorisation seulement quand un widget en a besoin, et tu peux refuser.</p>
<ul>
<li><b>Santé :</b> les pas, l’activité, les séances, le cœur, le sommeil, la méditation et l’eau sont lus pour dessiner tes widgets. Si tu ajoutes de l’eau dans un widget, elle est enregistrée dans l’app Santé. Les données de santé ne quittent jamais ton appareil.</li>
<li><b>Calendrier et rappels :</b> affichés dans tes widgets. Ils restent sur ton appareil, sauf si tu actives le brief du jour (voir plus bas).</li>
<li><b>Photos :</b> seulement celles que tu choisis, copiées sur ton appareil.</li>
<li><b>Apple Music :</b> le morceau en cours, pour l’afficher et le contrôler.</li>
<li><b>Ce que tu écris :</b> notes, dates, listes et réglages.</li>
<li><b>Les clés et connexions</b> des services que tu relies, gardées dans le trousseau d’iOS.</li>
</ul>
<h2>Position</h2>
<p>Si tu touches le bouton pour trouver ta ville, Rovni lit ta position une seule fois et l’arrondit à environ un kilomètre. Tu peux aussi taper le nom d’une ville. La ville est gardée sur ton appareil. Ses coordonnées sont envoyées à Apple pour obtenir la météo et, si tu utilises le widget des carburants, au service de données ouvertes de l’État (data.economie.gouv.fr).</p>
<h2>Achats</h2>
<p>Apple gère le paiement : nous ne voyons jamais ta carte. Pour savoir si Rovni+ est actif, l’app utilise <a href="https://www.revenuecat.com/privacy">RevenueCat</a>, qui agit pour notre compte. RevenueCat reçoit un identifiant tiré au hasard, l’achat et son état, ton pays, et des informations techniques comme la version de l’app et le type d’appareil. Nous nous en servons aussi pour compter les ventes et comparer les offres. Rien n’est relié à ton nom ni à ton e-mail. RevenueCat traite les données aux États-Unis. La base légale est le contrat conclu lors de l’achat, et notre intérêt légitime à mesurer les ventes.</p>
<h2>Les services que tes widgets contactent</h2>
<p>Pour montrer une information publique, ton appareil contacte le service qui la fournit. Comme n’importe quel site, ce service voit ton adresse IP. Cela n’arrive que pour les widgets que tu utilises.</p>
<ul>
<li><b>Informations publiques :</b> <a href="{APPLE_EN}fr/">Apple Weather</a>, CoinGecko, Frankfurter, Hacker News, le flux d’actualités que tu choisis, Lichess, Wikimedia, Free Use Bible API, Nager.Date, USGS, NOAA, The Space Devs, CelesTrak et data.economie.gouv.fr.</li>
<li><b>Les comptes que tu choisis de relier ou de suivre :</b> Slack, Linear, GitHub, Stripe, Spotify, YouTube, X, Bluesky, Mastodon, et la consommation Claude ou OpenAI. Ton appareil leur parle directement, avec ta propre clé. Leurs politiques de confidentialité s’appliquent.</li>
</ul>
<h2>Brief du jour avec Claude</h2>
<p>Le brief du jour est éteint tant que tu ne le règles pas avec ta propre clé Anthropic. Si tu le fais, ton appareil envoie les rendez-vous, les rappels et la météo du jour à Anthropic, qui écrit le résumé. Rien d’autre n’est envoyé, et jamais tes données de santé. Retire la clé pour arrêter. <a href="https://www.anthropic.com/legal/privacy">La politique d’Anthropic</a> s’applique.</p>
<h2>Ni publicité, ni pistage</h2>
<p>Rovni ne contient ni publicité ni outil de pistage. Nous ne vendons aucune donnée.</p>
<h2>Durée de conservation</h2>
<p>Ce qui est sur ton appareil y reste jusqu’à ce que tu l’effaces ou supprimes l’app. Les clés du trousseau peuvent survivre à l’app : déconnecte d’abord le service dans Rovni pour les effacer. Les traces d’achat sont gardées tant que Rovni+ existe et aussi longtemps que la loi comptable l’exige.</p>
<h2>Tes droits</h2>
<p>Tu peux demander à consulter, corriger, effacer ou recevoir tes données, ou t’opposer à leur usage, en écrivant à {m}. Les achats ne portent aucun nom : nous pourrons te demander la date et le numéro de commande pour retrouver le tien. Tu peux aussi saisir la <a href="https://www.cnil.fr">CNIL</a>.</p>
<h2>Enfants</h2>
<p>Rovni ne s’adresse pas aux enfants, et nous ne collectons pas sciemment leurs données.</p>
<h2>Ce site</h2>
<p>Ces pages n’utilisent aucun cookie. Elles sont hébergées par GitHub, qui peut enregistrer ton adresse IP pour des raisons de sécurité. Voir <a href="https://docs.github.com/fr/site-policy/privacy-policies/github-general-privacy-statement">la déclaration de GitHub</a>.</p>
<h2>Changements</h2>
<p>Si cette politique change, la nouvelle version paraît ici avec sa date.</p>
''')
