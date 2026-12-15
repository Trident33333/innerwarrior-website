#!/usr/bin/env python3
"""Builds the innerwarrior.app static website into ./site"""
import os, sys
OUT = sys.argv[1]
DOMAIN = "https://innerwarrior.app"
EMAIL = "hello@innerwarrior.app"
CO = "Holistic Zone Pty Ltd"   # legal company: named only in the small print (footer, legal lines, structured data legalName)
ACN = "631 094 990"
UPDATED = "3 December 2026"
PRIVACY_UPDATED = "15 December 2026"
GSV = '<meta name="google-site-verification" content="DL-kONFa9h_Uyso3nr-1oJui4wGsS5x409KgvGO_4xs" />\n'

NAV = [("index.html", "Home"), ("about.html", "About"), ("support.html", "Support"),
       ("privacy.html", "Privacy"), ("terms.html", "Terms"), ("contact.html", "Contact")]

def page(fname, title, desc, body):
    nav = "".join(f'<a href="/{"" if f=="index.html" else f}"{" aria-current=page" if f==fname else ""}>{t}</a>' for f, t in NAV)
    path = "/" if fname == "index.html" else "/" + fname
    full_title = "Inner Warrior: acupressure for strength and calm" if fname == "index.html" else f"{title} | Inner Warrior"
    html = f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{path}">
{GSV if fname == "index.html" else ""}<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Inner Warrior">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/img/og-card.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Inner Warrior","legalName":"{CO}","url":"{DOMAIN}","email":"{EMAIL}","logo":"{DOMAIN}/img/icon-512.png","address":{{"@type":"PostalAddress","addressCountry":"AU"}},"brand":{{"@type":"Brand","name":"Inner Warrior"}}}}</script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><img src="/img/icon-192.png" alt="" width="38" height="38">Inner Warrior<sup class="tm">&trade;</sup></a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))">Menu</button>
  <nav class="nav" id="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="fgrid">
    <div>
      <a class="brand" href="/" style="color:#fff"><img src="/img/icon-192.png" alt="" width="38" height="38">Inner Warrior<sup class="tm">&trade;</sup></a>
      <p style="margin-top:12px">Acupressure, breathing and tapping rituals, guided by the Sage. Made in Australia.</p>
    </div>
    <div><h4>Inner Warrior</h4><ul>
      <li><a href="/">Home</a></li><li><a href="/about.html">About us</a></li><li><a href="/support.html">Support and FAQ</a></li><li><a href="/contact.html">Contact</a></li></ul></div>
    <div><h4>Legal</h4><ul>
      <li><a href="/privacy.html">Privacy policy</a></li><li><a href="/terms.html">Terms of use</a></li><li><a href="/support.html#safety">Safety notes</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
  </div>
  <div class="legal">&copy; 2026 Inner Warrior. All rights reserved. Inner Warrior is a business name of {CO} (ACN {ACN}), Australia. Inner Warrior&trade; is a trade mark of {CO}.<br>
  Inner Warrior shares general wellbeing information based on traditional Chinese practice. It is not medical advice and does not diagnose, treat, cure or prevent any condition.</div>
</div></footer>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)

def icon(path):
    return f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="#f28a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg></div>'

# ---------------- HOME ----------------
home = f"""
<section class="hero"><div class="wrap">
  <div>
    <div class="eyebrow">A daily ritual app, made in Australia</div>
    <h1>Awaken your inner warrior.</h1>
    <p class="lede">Inner Warrior turns traditional Chinese acupressure into a few calm minutes a day. The Sage shows you exactly where to press, breathes with you, and tells you the story behind every point.</p>
    <div class="btns"><a class="btn go" href="#how">See how it works</a><a class="btn" href="/contact.html">Get launch news</a></div>
    <div class="badge"><i></i>Coming soon to the App Store and Google Play</div>
  </div>
  <img class="hero-img" src="/img/sage-yintang.jpg" width="720" height="720" alt="The Sage, an old master in an orange robe, pressing the Yintang point between his eyebrows with two fingertips">
</div></section>

<section class="band"><div class="wrap">
  <h2 class="center">Small rituals. Steady strength.</h2>
  <p class="sub center">Some days you feel charged. Some days you feel flat. Inner Warrior meets you where you are, with a short routine chosen for how you feel right now.</p>
  <div class="grid g3">
    <div class="card">{icon('<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="8"/>')}<h3>Find the point</h3><p>Clear body maps, finger-width directions and a guiding animation show you exactly where each point is, and the Sage talks you through it.</p></div>
    <div class="card">{icon('<path d="M3 12h4l2-5 4 10 2-5h6"/>')}<h3>Tap and breathe</h3><p>Each 30-second Warrior Cycle pairs gentle fingertip tapping with a slow breathing rhythm, counted out by the Sage's voice.</p></div>
    <div class="card">{icon('<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>')}<h3>Grow every day</h3><p>Practice days and Warrior Cycles move you up the ranks, from Seeker to Master, with a secret level waiting for those who keep going.</p></div>
  </div>
</div></section>

<section class="band alt" id="how"><div class="wrap split">
  <img src="/img/screen-session.jpg" width="520" height="1125" alt="App screen: a Warrior Cycle on the Hegu point, with the Sage showing where to tap and a breathing cue">
  <div>
    <h2>How a ritual works</h2>
    <ol class="steps">
      <li><b>Tell the Sage how you feel</b><span>Calm, energy, focus, wind down, loosen up or steady strength. Pick the closest feeling and Inner Warrior suggests a routine from the tradition.</span></li>
      <li><b>Follow three points</b><span>A routine is usually three points and takes about four minutes. Each point shows where it is, how to tap, and a short story about it.</span></li>
      <li><b>Breathe with the cycle</b><span>Tap with your index and middle fingertips while the ring fills and the Sage counts your breath in and out.</span></li>
      <li><b>Check in and rest</b><span>Rate how you feel before and after, and watch your progress grow over the days.</span></li>
    </ol>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2 class="center">Inside the app</h2>
  <p class="sub center">Designed for one hand, a few minutes, and anywhere you are.</p>
  <div class="shots">
    <figure><img src="/img/screen-today.jpg" width="520" height="1125" alt="Today's ritual screen showing the Calm routine" loading="lazy"><figcaption>Today's ritual</figcaption></figure>
    <figure><img src="/img/screen-session.jpg" width="520" height="1125" alt="Guided point session for Hegu" loading="lazy"><figcaption>Guided points</figcaption></figure>
    <figure><img src="/img/screen-cycle.jpg" width="520" height="1125" alt="Warrior Cycle complete screen" loading="lazy"><figcaption>Warrior Cycles</figcaption></figure>
    <figure><img src="/img/screen-journey.jpg" width="520" height="1125" alt="Journey screen showing rank 1 of 6, Seeker" loading="lazy"><figcaption>Your journey</figcaption></figure>
  </div>
</div></section>

<section class="band alt"><div class="wrap split">
  <img src="/img/sage-float.jpg" width="480" height="480" alt="The Sage floating cross-legged in meditation, surrounded by soft smoke" loading="lazy">
  <div>
    <h2>Meet the Sage</h2>
    <p>The Sage is your guide. He greets you each morning, walks you through every point in his calm voice, and shares the traditional stories behind places like Yintang, the Hall of Impression, and Zusanli, the Leg Three Miles.</p>
    <p>As you practise, your own warrior grows with you through the ranks:</p>
    <div class="ranks"><span>Seeker</span><span>Student</span><span>Adept</span><span>Guardian</span><span>Master</span><span>Sage</span></div>
    <p>A quick five elements quiz (Wood, Fire, Earth, Metal and Water) helps you discover which family of feelings and routines suits you best.</p>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2 class="center">What's included</h2>
  <div class="grid g2" style="margin-top:28px">
    <div class="card"><h3>Free</h3><p>Daily rituals for calm and energy, body maps and press animations, a point story each day, 7-day challenges, and the full avatar journey to Master.</p></div>
    <div class="card"><h3>Inner Warrior Premium</h3><p>Every routine, including those for your element, every point story, 7 and 30-day challenges with streaks, full progress history and the secret level. Offered as an optional monthly or yearly subscription through the app store.</p></div>
  </div>
</div></section>

<section class="band alt"><div class="wrap narrow center">
  <h2>Private by design</h2>
  <p class="sub">Your check-ins, reflections and progress stay on your phone. Reminders are opt-in and set up on your phone. No account is needed.</p>
  <div class="btns" style="justify-content:center"><a class="btn" href="/privacy.html">Read our privacy policy</a></div>
  <p class="note" style="margin-top:32px;text-align:left">Inner Warrior offers general wellbeing information based on traditional Chinese practice. It is not medical advice and does not diagnose or treat any condition. Some points are traditionally avoided in pregnancy, and the app's Safety check can lock them for you. See our <a href="/support.html#safety">safety notes</a>.</p>
</div></section>
"""
page("index.html", "Home", "Inner Warrior turns traditional Chinese acupressure, tapping and breathing into a few calm minutes a day, guided by the Sage. Made in Australia.", home)

# ---------------- ABOUT ----------------
about = f"""
<div class="phead"><div class="wrap narrow"><h1>About us</h1><p>The story and values behind Inner Warrior.</p></div></div>
<div class="wrap narrow prose">
  <h2 style="margin-top:0">Inner Warrior</h2>
  <p><b>Inner Warrior</b> is an Australian wellbeing app that brings traditional Chinese acupressure, gentle tapping and slow breathing together into short daily rituals anyone can follow.</p>
  <p>We believe self-care should be simple, calm and a little bit magical. Instead of long lessons or complicated charts, Inner Warrior gives you a guide, the Sage, who shows you where to press, breathes with you, and shares the stories that have travelled with each point for centuries.</p>

  <h2>What we stand for</h2>
  <ul>
    <li><b>Respect for the tradition.</b> Every point, routine and story is drawn from traditional Chinese practice and explained in plain words.</li>
    <li><b>Safety first.</b> Points that are traditionally avoided in pregnancy are clearly marked, and the app can lock them and swap in safe alternatives.</li>
    <li><b>Privacy by design.</b> We collect as little as we can. Your practice history stays on your phone.</li>
    <li><b>Honesty.</b> Inner Warrior is a wellbeing companion, not a medical treatment, and we say so clearly.</li>
  </ul>

  <h2>Details</h2>
  <dl class="facts">
    <dt>Name</dt><dd>Inner Warrior</dd>
    <dt>Country</dt><dd>Australia</dd>
    <dt>App</dt><dd>Inner Warrior for iPhone and Android</dd>
    <dt>Website</dt><dd><a href="{DOMAIN}">innerwarrior.app</a></dd>
    <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
  </dl>

  <h2>Where we're up to</h2>
  <p>Inner Warrior is in final testing and is coming soon to the Apple App Store and Google Play. If you'd like to hear when it launches, or you're a practitioner, partner or member of the press, we'd love to hear from you at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
"""
page("about.html", "About us", "The story and values behind Inner Warrior, a daily acupressure, tapping and breathing app made in Australia.", about)

# ---------------- SUPPORT ----------------
faq = [
 ("What is Inner Warrior?", "A mobile app with short daily rituals that combine traditional Chinese acupressure points, gentle fingertip tapping and slow breathing. The Sage guides you through each step by voice."),
 ("Do I need any experience?", "No. Each point comes with a body map, finger-width directions and a short animation."),
 ("How long does a ritual take?", "Most routines are three points and take about four minutes. A single Warrior Cycle is around 30 seconds."),
 ("How do I tap?", "Use your index and middle fingertips together. Tap in a light, steady rhythm, about two taps a second, firm but comfortable and never hard enough to hurt. Breathe slowly and keep your shoulders soft."),
 ("Do I need an account?", "No. There is no sign-up. Your progress is kept in the app on your phone."),
 ("Where is my progress stored?", "On your phone. Your check-ins, ratings, reflections, avatar and progress are kept in the app on your device. Deleting the app removes them."),
 ("How do I cancel Premium?", "Premium subscriptions are managed by your app store. On iPhone, open Settings, tap your name, then Subscriptions. On Android, open the Google Play Store, tap your profile icon, then Payments and subscriptions, then Subscriptions. Cancelling stops the next renewal and you keep Premium until the end of the period you paid for."),
 ("How do I ask for a refund?", "Refunds for app store purchases are handled by Apple or Google under their policies. On iPhone, visit reportaproblem.apple.com. On Android, request it through Google Play. If you have trouble, email us and we will help."),
 ("How do I turn off reminders?", "Open Settings in the app and switch daily check-ins off, or block notifications for Inner Warrior in your phone's settings."),
 ("How do I delete my data?", "Use Settings, then Start fresh in the app to wipe everything on your phone, or simply delete the app. To remove your email address or reminder details from our services, email us and we will delete them."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
support = f"""
<div class="phead"><div class="wrap narrow"><h1>Support</h1><p>Answers to common questions, safety notes, and how to reach us.</p></div></div>
<div class="wrap narrow prose">
  <div class="card" style="margin-bottom:32px"><h3>Need a hand?</h3><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> and a real person will reply, usually within two business days (Australian time). Please include your phone model and what you were doing when the problem happened.</p></div>
  <h2 style="margin-top:0">Frequently asked questions</h2>
  {faq_html}

  <h2 id="safety">Safety notes</h2>
  <h3>If you're pregnant</h3>
  <ul>
    <li><b>LI4 (Hegu)</b> on the hand and <b>SP6 (Sanyinjiao)</b> above the inner ankle are traditionally avoided during pregnancy. Skip them.</li>
    <li>Other points traditionally avoided in pregnancy include GB21 on the shoulder, and BL60 and BL67 on the foot. They aren't used in the app.</li>
    <li>Skip pressing the lower belly (CV6) and the lower back (BL23 area), or check with your midwife or doctor first.</li>
    <li>Turn on the Safety check in the app's Settings to lock these points and swap in safe alternatives.</li>
    <li>Talk to your midwife or doctor before starting any acupressure while pregnant.</li>
  </ul>
  <h3>Skip a point if</h3>
  <ul>
    <li>The skin is broken, bruised, swollen, infected or has a varicose vein.</li>
    <li>The area was recently injured or operated on.</li>
    <li>It hurts. Ease off or stop.</li>
  </ul>
  <p>Inner Warrior is designed for adults 18 and over. If you have a medical condition or take regular medication, check with your doctor first.</p>
  <p class="note">Inner Warrior shares general wellbeing information based on traditional Chinese practice. It is not medical advice and does not diagnose, treat, cure or prevent any condition. If you're struggling, talk to your GP or a registered health professional. In an emergency in Australia, call 000. For crisis support, call Lifeline on 13 11 14.</p>
</div>
"""
page("support.html", "Support", "Inner Warrior support: frequently asked questions, safety and pregnancy notes, subscriptions and how to contact us.", support)

# ---------------- CONTACT ----------------
contact = f"""
<div class="phead"><div class="wrap narrow"><h1>Contact us</h1><p>We'd love to hear from you.</p></div></div>
<div class="wrap narrow prose">
  <div class="grid g2">
    <div class="card"><h3>Email</h3><p><a href="mailto:{EMAIL}" style="font-size:20px;font-weight:700">{EMAIL}</a></p><p style="margin-top:8px">For app support, feedback, partnerships, press and privacy requests.</p></div>
    <div class="card"><h3>Who we are</h3><p><b style="color:var(--ink)">Inner Warrior</b><br>Made in Australia</p></div>
  </div>
  <h2>Before you write</h2>
  <ul>
    <li>Looking for help with the app? Our <a href="/support.html">support page</a> answers the most common questions.</li>
    <li>Questions about your data? See our <a href="/privacy.html">privacy policy</a>, or email us to ask for your details to be deleted.</li>
    <li>Billing questions? Subscriptions are managed by Apple or Google. The <a href="/support.html">support page</a> explains how to cancel or ask for a refund.</li>
  </ul>
  <p>We reply to every message, usually within two business days (Australian time).</p>
  <div class="btns"><a class="btn go" href="mailto:{EMAIL}?subject=Inner%20Warrior">Email us</a></div>
</div>
"""
page("contact.html", "Contact", "Contact the Inner Warrior team at hello@innerwarrior.app.", contact)

# ---------------- PRIVACY ----------------
privacy = f"""
<div class="phead"><div class="wrap narrow"><h1>Privacy policy</h1><p>Last updated {PRIVACY_UPDATED}</p></div></div>
<div class="wrap narrow prose">
  <p>This policy explains how Inner Warrior ("we", "us") handles information when you use the Inner Warrior app and this website. Inner Warrior is a self-care app made in Australia, and we collect as little as we can. We handle personal information in line with the Australian Privacy Principles in the <i>Privacy Act 1988</i> (Cth).</p>

  <h2>The short version</h2>
  <ul>
    <li>Your practice history stays on your phone. We don't receive it.</li>
    <li>No account and no sign-up. The app doesn't use your location or contacts. The camera is used only for the optional calm check (Premium, with one free try), and the video is never recorded or sent.</li>
    <li>Reminders and emails are optional, and you can turn them off at any time.</li>
    <li>We never sell your personal information.</li>
  </ul>

  <h2>Kept on your phone only</h2>
  <ul>
    <li>Your check-ins, ratings, reflections, Warrior Cycles, avatar, element quiz result and Safety check answer are stored in the app on your phone. We don't receive them.</li>
    <li>If you match your avatar's colours from a photo, the photo is read on your phone and is never kept or uploaded.</li>
    <li>The calm check (Premium, with one free try) uses your camera for about 30 seconds to estimate your pulse from tiny colour changes in your face or fingertip. The video is read on your phone, frame by frame, and is never recorded, kept or uploaded. Only the before and after results are saved, on your phone, unless you ask us to email your result to you (see Email below). It is a wellbeing guide, not a medical measurement.</li>
  </ul>

  <h2>Reminders</h2>
  <p>If you turn on daily check-ins, the reminders are scheduled by the app on your phone. No reminder details are sent to us or anyone else. Turning reminders off, or blocking notifications in your phone's settings, stops them.</p>

  <h2>Email</h2>
  <p>Email is optional. After a calm check, you can tap "Email me my result". We then send your email address and your result as words (Zen, Calmer or Restless, never your pulse) to our email service, which runs on Cloudflare, and the email is delivered by Resend. If you don't tick "Send me reminders and tips", your address is used only for that one email and isn't added to our list.</p>
  <p>If you tick "Send me reminders and tips", we keep your email address, the date you agreed, and simple practice counts (how many days you practised and whether you have Premium). We use them to send a short weekly note while you're practising, a gentle note if you've been away for a week or more, and the occasional note about Premium. We send at most one email every two days, and stop after two "we miss you" notes until you practise again. We don't keep your calm results. Every email has a one-tap unsubscribe link.</p>
  <p>If you email us directly, we use your address and message only to reply to you.</p>

  <h2>Giveaways</h2>
  <p>If you enter a free Inner Warrior giveaway on this website, we keep your first name, email address, state or territory, the link to your entry post, the date you entered, and how many friends entered through your referral link, to run the draw, contact winners and post prizes. Entries are stored by our email service on Cloudflare, and your "You're in the draw" email is delivered by Resend. If you win, we ask for a postal address by email so we can send your prize. We delete giveaway entries within 3 months after the draw, except winners' details, which we keep as long as the law requires for trade promotions. Ticking "Also send me Inner Warrior tips and news" is optional and makes no difference to the draw.</p>

  <h2>Payments</h2>
  <p>If you subscribe to Inner Warrior Premium, payment is handled by Apple (App Store) or Google (Google Play). We never see or store your card details. We use RevenueCat to check whether your subscription is active so the app can unlock Premium. RevenueCat receives an anonymous app ID and your store purchase records, but not your name, email or card details.</p>

  <h2>Health information</h2>
  <p>Your Safety check (pregnancy) answer stays on your phone and is never sent to us. Your calm check result is health information, so it is sent only if you ask us to email it to you, and only as a word, never your pulse. We don't keep it after the email is sent. Inner Warrior offers general wellbeing information only, not medical advice.</p>

  <h2>This website</h2>
  <p>This website does not use advertising or tracking cookies and does not ask you for personal information. Our hosting provider may keep standard server logs (such as IP address and browser type) for security and reliability. Fonts are loaded from Google Fonts.</p>

  <h2>Who we share information with</h2>
  <p>We share information only with the service providers named above (Apple, Google, RevenueCat and, if you ask for an email, Cloudflare and Resend), and only so they can provide their service to you. Some of these providers store data outside Australia, including in the United States and the European Union. We may also disclose information if required by law. We never sell personal information.</p>

  <h2>Children</h2>
  <p>Inner Warrior is designed for adults 18 and over. It is not directed at children, and we do not knowingly collect personal information from them.</p>

  <h2>Your choices and rights</h2>
  <ul>
    <li>Delete the app, or use Settings, then Start fresh, to remove everything stored on your phone.</li>
    <li>Unsubscribe from emails using the link in any email.</li>
    <li>Ask us at any time to access, correct or delete any information we hold about you.</li>
    <li>If you're unhappy with how we've handled your information, contact us first. You can also complain to the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au" rel="noopener">oaic.gov.au</a>.</li>
  </ul>

  <h2>Security and retention</h2>
  <p>We keep the little information we hold only for as long as we need it for the purpose above, and we use reputable providers that protect it with industry-standard security.</p>

  <h2>Changes to this policy</h2>
  <p>If we change this policy, we'll update the date at the top of this page and, for significant changes, let you know in the app.</p>

  <h2>Contact</h2>
  <p>Inner Warrior, Australia. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <p>Inner Warrior is a business name of {CO} (ACN {ACN}), Australia.</p>
</div>
"""
page("privacy.html", "Privacy policy", "How Inner Warrior handles information in the app and on this website.", privacy)

# ---------------- TERMS ----------------
terms = f"""
<div class="phead"><div class="wrap narrow"><h1>Terms of use</h1><p>Last updated {UPDATED}</p></div></div>
<div class="wrap narrow prose">
  <p>These terms apply to the Inner Warrior app and this website, provided by Inner Warrior ("we", "us"). By using Inner Warrior you agree to these terms. If you download the app from the Apple App Store or Google Play, that store's terms also apply.</p>

  <h2>1. Wellbeing information, not medical advice</h2>
  <p>Inner Warrior shares general wellbeing information based on traditional Chinese practice, including acupressure, tapping and breathing. It is not medical advice and does not diagnose, treat, cure or prevent any condition. It is not a substitute for care from a doctor or registered health professional. If you are pregnant, have a medical condition or take regular medication, check with your doctor before using acupressure. Stop if anything hurts. Please read our <a href="/support.html#safety">safety notes</a>.</p>

  <h2>2. Using the app</h2>
  <ul>
    <li>You must be at least 18 years old.</li>
    <li>Use the app only for personal, non-commercial purposes.</li>
    <li>Don't copy, modify, resell or reverse-engineer the app or its content.</li>
  </ul>

  <h2>3. Inner Warrior Premium</h2>
  <p>Some features need an optional Premium subscription. Prices are shown in the app before you buy. Subscriptions are billed by Apple or Google and renew automatically at the end of each period unless you cancel at least 24 hours before renewal. You can manage or cancel your subscription in your App Store or Google Play account settings. Refunds are handled by Apple or Google under their policies.</p>

  <h2>4. Our content</h2>
  <p>The Inner Warrior name, logo, the Sage character, artwork, voice recordings, stories and app design belong to us or our licensors and are protected by copyright and trademark law.</p>

  <h2>5. Your responsibility</h2>
  <p>You are responsible for how you use the techniques shown in the app. Press gently, skip any point where the skin is broken, swollen or recently injured, and stop if you feel pain or discomfort.</p>

  <h2>6. Australian Consumer Law</h2>
  <p>Nothing in these terms excludes, restricts or modifies any consumer guarantee, right or remedy you have under the Australian Consumer Law that cannot be excluded. Subject to that, and to the extent permitted by law, we provide the app "as is", and we are not liable for any indirect or consequential loss arising from your use of it.</p>

  <h2>7. Changes and availability</h2>
  <p>We may update the app and these terms from time to time. If we make significant changes we'll let you know in the app. We may change or stop features, and we'll give reasonable notice where we can.</p>

  <h2>8. Governing law</h2>
  <p>These terms are governed by the laws of Australia.</p>

  <h2>9. Contact</h2>
  <p>Inner Warrior, Australia. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <p>Inner Warrior is a business name of {CO} (ACN {ACN}), Australia.</p>
</div>
"""
page("terms.html", "Terms of use", "Terms of use for the Inner Warrior app and website.", terms)

# ---------------- 404 ----------------
page("404.html", "Page not found", "This page could not be found.", """
<div class="phead"><div class="wrap narrow"><h1>Page not found</h1><p>Even the Sage can't find this one.</p></div></div>
<div class="wrap narrow prose"><div class="btns"><a class="btn go" href="/">Back to home</a><a class="btn" href="/support.html">Support</a></div></div>
""")

with open(os.path.join(OUT, "CNAME"), "w") as f: f.write("innerwarrior.app")
open(os.path.join(OUT, ".nojekyll"), "w").close()
with open(os.path.join(OUT, "robots.txt"), "w") as f: f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = ["/", "/about.html", "/support.html", "/contact.html", "/privacy.html", "/terms.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>2026-11-30</lastmod></url>\n" for u in urls) + "</urlset>\n")
print("built", OUT)
