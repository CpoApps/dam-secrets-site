from pathlib import Path
from html import escape
root=Path(__file__).parent
base='https://cpoapps.github.io/dam-secrets-site/'
repo='https://github.com/CpoApps/dam-secrets-site'
pages={
'index.html': ('Dam Secrets / Whisker Secrets', 'A little memory. A little mischief.', '''
<p class="eyebrow">A card game for iPhone, iPad, and Mac</p>
<h1>Four hidden cards.<br>A table full of secrets.</h1>
<p class="lead">Remember your cards, trade carefully, and know when to knock. Dam Secrets and Whisker Secrets bring two animal editions to the same friendly table.</p>
<p>Play against one to five computer opponents, or use Apple Game Center for turn-based games with other players. Choose English, Dutch, or German. Local games work offline.</p>
<div class="actions"><a class="button" href="support.html">Game support</a><a class="button secondary" href="privacy.html">Privacy policy</a></div>
<h2>Two editions, three languages</h2>
<table><thead><tr><th>Language</th><th>Beavers</th><th>Cats</th></tr></thead><tbody><tr><td>English</td><td>Dam Secrets</td><td>Whisker Secrets</td></tr><tr><td>Nederlands</td><td>Bevergeheim</td><td>Pootjesgeheim</td></tr><tr><td>Deutsch</td><td>Bibergeheimnis</td><td>Pfotengeheimnis</td></tr></tbody></table>
<h2>The first TestFlight edition</h2>
<p>The initial release is being prepared for TestFlight. Beta access is managed through Apple; this site does not request your Apple Account password or distribute installation profiles.</p>
<p class="muted">An independent game by Sipke Lautenbach / CpoApps. The edition names are working titles. This app is not affiliated with the publishers of the physical games credited in its rule sources.</p>
'''),
'privacy.html': ('Privacy policy', 'Privacy policy for Dam Secrets and Whisker Secrets, including local saves, optional Game Center, TestFlight, and GitHub support.', '''
<p class="eyebrow">Privacy policy · Effective November 27, 2026</p>
<h1>Your cards. Your choices.</h1>
<p class="lead">Dam Secrets and Whisker Secrets are developed by Sipke Lautenbach / CpoApps. Local play needs no CpoApps account and works without Game Center.</p>
<p>This policy covers both editions on iPhone, iPad, and macOS, including the names Bevergeheim, Pootjesgeheim, Bibergeheimnis, and Pfotengeheimnis, and the initial 0.1.0 TestFlight release.</p>
<h2>Data on your device</h2>
<p>The app stores your local saved game, scores, game configuration, language, and preferences in its own device storage. Computer opponents and local rules run on your device. These local records are not sent to a CpoApps server. Device and operating-system backups may include app data according to your Apple settings.</p>
<h2>Optional Game Center multiplayer</h2>
<p>If you choose online play, Apple Game Center authenticates your gaming profile, finds or invites players, and stores the turn-based match. The app uses Game Center nicknames and game-scoped player identifiers to associate participants with their seats. Match records include player names and identifiers, match settings, turns, cards, scores, and results, so participants can continue the game on their devices.</p>
<p>Apple processes these records as the service provider, and participating players receive the shared match information through the app. The normal game interface shows only the cards each player is allowed to see. CpoApps does not operate a multiplayer server, export Game Center profiles to an advertising or analytics service, or receive your Apple Account password. Game Center features, profile visibility, account restrictions, and retention are controlled by Apple and your account settings.</p>
<p>You can play local games without signing in to Game Center. Review <a href="https://www.apple.com/legal/privacy/data/en/game-center/">Game Center &amp; Privacy</a> and <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a> for Apple’s handling of its services.</p>
<h2>No advertising or tracking</h2>
<p>The current app includes no advertising SDK, tracking technology, third-party analytics, developer-operated account service, or in-app purchases. CpoApps does not sell personal information or use gameplay records for targeted advertising. The app does not request your location, contacts, photos, camera, or microphone.</p>
<h2>TestFlight and diagnostics</h2>
<p>If you test the beta, Apple may process installation and testing information, crash reports, screenshots, and feedback, and share beta information with the developer under TestFlight’s terms and your settings. CpoApps can use this information to investigate bugs and improve the game. Review screenshots before submitting feedback, especially if they show player names.</p>
<h2>Support through GitHub Issues</h2>
<p>Support and privacy questions use our <a href="https://github.com/CpoApps/dam-secrets-site/issues">public GitHub issue tracker</a>. GitHub processes your account and submitted information under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>. CpoApps can read your issue and attachments to answer the request and investigate the problem.</p>
<p>Issues are public. Start with a general description and only the information needed to explain the problem. Do not post Apple Account details, passwords, Game Center identifiers, private invitation links, children’s personal information, or sensitive screenshots. You can also submit beta feedback through TestFlight using Apple’s controls.</p>
<h2>Retention, deletion, and your choices</h2>
<ul>
<li>Local settings and the latest saved game remain while the app’s data is retained. Starting another local game replaces the current local save.</li>
<li>Deleting the iPhone or iPad app removes its local application data, subject to backups and the difference between deleting and offloading an app. Removing only the macOS app may leave its preferences and app-container data on the Mac.</li>
<li>Removing the app or signing out does not by itself delete Game Center matches, Apple account records, backups, or previously submitted feedback. Use Apple’s service and account controls for those records.</li>
<li>CpoApps has no separate player account database to delete. For information you submitted directly in a support issue or feedback, <a href="https://github.com/CpoApps/dam-secrets-site/issues/new?template=privacy.yml">open a general privacy request</a>. We can explain the available controls or act on information we hold, subject to the platform’s tools and necessary recordkeeping.</li>
<li>Support information is kept while needed to answer or investigate a request. Public GitHub posts may remain accessible under GitHub’s retention and deletion controls. Removing a post may not remove copies made by others.</li>
</ul>
<h2>Children</h2>
<p>This is a general-audience card game. Local play does not ask for personal information. Game Center participation follows Apple’s account rules and parental restrictions. Support should be handled by an adult without posting a child’s personal information.</p>
<h2>This website</h2>
<p>This static support website is hosted by GitHub Pages. It has no analytics scripts, advertising, contact forms, embedded tracking services, or CpoApps cookies. GitHub may process ordinary hosting request information, including IP addresses, for service operation and security under its privacy statement. External links take you to that provider’s service.</p>
<h2>Contact and changes</h2>
<p>For support or a privacy question, <a href="https://github.com/CpoApps/dam-secrets-site/issues/new?template=privacy.yml">contact CpoApps through GitHub Issues</a>. This page and its effective date will be updated when the app’s data practices change.</p>
'''),
'support.html': ('Game support', 'Support and troubleshooting for Dam Secrets / Whisker Secrets on iPhone, iPad, and macOS. Contact CpoApps through GitHub Issues.', '''
<p class="eyebrow">Support · Dam Secrets / Whisker Secrets</p>
<h1>Let’s get your table playing.</h1>
<p class="lead">Help for both animal editions on iPhone, iPad, and Mac: Dam Secrets / Whisker Secrets, Bevergeheim / Pootjesgeheim, and Bibergeheimnis / Pfotengeheimnis.</p>
<div class="actions"><a class="button" href="https://github.com/CpoApps/dam-secrets-site/issues/new?template=support.yml">Report a problem</a><a class="button secondary" href="https://github.com/CpoApps/dam-secrets-site/issues">View known issues</a></div>
<p class="muted">Support uses GitHub Issues. Posts are public: do not include passwords, Apple Account details, Game Center identifiers, invite links, or private screenshots. Include your device, operating-system version, app version/build, edition, and the steps that caused the problem. TestFlight testers can also use Send Beta Feedback in TestFlight.</p>
<h2>At the table</h2>
<details><summary>How do I start a local game?</summary><p>Choose the beaver or cat edition, the number of computer opponents, difficulty, and rounds. Start the game, look at your two outside cards during the opening peek, then hide them. The in-app rules explain each action and the edition differences.</p></details>
<details><summary>What am I trying to do?</summary><p>Keep the total of your four cards low. Draw or take a numbered discard, decide what to keep, and remember the face-down cards. After your turn, knock when you think your total is lowest. Everyone else gets one final turn, then the cards are counted.</p></details>
<details><summary>How do I play online?</summary><p>Choose Play with friends and authenticate with Apple Game Center. Internet access and an account permitted to use multiplayer are required. Invite players or use matchmaking, and choose compatible edition and game settings. Turn-based play lets each participant return when it is their turn.</p></details>
<details><summary>Why can’t I sign in or find a game?</summary><p>Check your internet connection, Game Center sign-in, account restrictions, and the beta build installed on each device. Keep all players on a compatible build with the same edition, player count, and round count. Read any error shown in the app and use Refresh match when returning to an online table. Local computer games remain available offline.</p></details>
<details><summary>Can I leave and come back?</summary><p>The app keeps the current local game on that device. Use Continue from the lobby. Game Center holds online matches; open the match list to return to one. Leaving a screen differs from resigning: resignation ends your participation, so read the confirmation before choosing it.</p></details>
<details><summary>Are local games synchronized across devices?</summary><p>No. The local saved game belongs to its device. Game Center online matches use Apple’s service so participants can return to an online match on a compatible device signed in to their Game Center account.</p></details>
<details><summary>How do I change the language?</summary><p>Use the language control in the lobby or table menu. English, Dutch, and German are available. Each language has names for both editions; the selected language affects the interface while the rules and saved game stay the same.</p></details>
<details><summary>What information should a bug report contain?</summary><p>Tell us the device model, OS version, app version and build, edition, language, and whether it was a local or online game. List the actions immediately before the problem, what you expected, and what happened. Share only a screenshot that has been checked for private information. Please do not include player identifiers.</p></details>
<details><summary>How do I ask about privacy or data deletion?</summary><p>Read the <a href="privacy.html">privacy policy</a>, then <a href="https://github.com/CpoApps/dam-secrets-site/issues/new?template=privacy.yml">open a general privacy question</a> without sensitive information. Device saves, Apple Game Center records, and public support posts have different controls; the policy explains those differences.</p></details>
''')}
for filename,(title,desc,body) in pages.items():
 nav=''.join(f'<a href="{name}"'+(' aria-current="page"' if name==filename else '')+f'>{label}</a>' for name,label in [('index.html','Game'),('support.html','Support'),('privacy.html','Privacy')])
 html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(desc)}"><meta name="theme-color" content="#f8eed5"><title>{escape(title)} · CpoApps</title><link rel="canonical" href="{base+filename}"><link rel="icon" href="app-icon.png"><link rel="stylesheet" href="styles.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header><nav class="wrap" aria-label="Primary navigation"><a class="brand" href="index.html"><img src="app-icon.png" alt="">Dam Secrets</a><div class="nav-links">{nav}</div></nav></header><main id="main" class="wrap"><article>{body}</article></main><footer><div class="wrap footer-row"><span>© 2026 Sipke Lautenbach · CpoApps</span><span><a href="support.html">Support</a> · <a href="privacy.html">Privacy</a> · <a href="{repo}">GitHub</a></span></div></footer></body></html>
'''
 (root/filename).write_text(html)
