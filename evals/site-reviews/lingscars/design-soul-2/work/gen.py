#!/usr/bin/env python3
# Generates after2/index.html from captured inventory. Run: python3 -I gen.py
import json, html, re, os
ROOT = '/home/user/design-soul/evals/site-reviews/lingscars'
E = html.escape
L = 'https://www.lingscars.com'

offers = [
 ("Omoda","Omoda 7","SUV 1.5T SHS-P Noble Tech 5dr 1DHT","£4,087",60,"5,000",341,False,"omoda-7","/omoda-car-lease-deals/personal/7/suv-1-5t-shs-p-noble-tech-5dr-1dht/?offer=p-12-60-5000-n","SUV"),
 ("Audi","Audi A3","Saloon 1.5 TFSI 150 Black Edition 4dr S Tronic","£4,244",60,"5,000",354,False,"audi-a3","/audi-car-lease-deals/personal/a3/saloon-1-5-tfsi-150-black-edition-4dr-s-tronic-2/?offer=p-12-60-5000-n","Saloon"),
 ("Renault","Renault 5","Hatchback 110kW Roland Garros + Comfort Range 52kWh 5dr Auto","£3,374",48,"5,000",281,False,"renault-5","/renault-car-lease-deals/personal/5/hatchback-110kw-roland-garros-xplus-comfort-range-52kwh-5dr-auto/?offer=p-12-48-5000-n","Hatchback"),
 ("Cupra","Cupra Tavascan","SUV 210kW V2 77kWh 5dr Auto IDP","£5,194",60,"5,000",433,False,"cupra-tavascan","/cupra-car-lease-deals/personal/tavascan/suv-210kw-v2-77kwh-5dr-auto-idp/?offer=p-12-60-5000-n","SUV"),
 ("Volkswagen","Volkswagen Tiguan","SUV 1.5 eTSI 150 Black Edition 5dr DSG","£3,801",24,"5,000",317,True,"vw-tiguan","/volkswagen-car-lease-deals/personal/tiguan/suv-1-5-etsi-150-black-edition-5dr-dsg/?offer=p-12-24-5000-n","SUV"),
 ("Skoda","Skoda Kamiq","SUV 1.0 TSI Monte Carlo Edition 5dr","£2,793",36,"5,000",233,True,"skoda-kamiq","/skoda-car-lease-deals/personal/kamiq/suv-1-0-tsi-monte-carlo-edition-5dr/?offer=p-12-36-5000-n","SUV"),
 ("LEAPMOTOR","LEAPMOTOR C10","SUV 160kW 70kWh 5dr Auto 11 kWCh","£3,201",24,"5,000",267,True,"leapmotor-c10","/leapmotor-car-lease-deals/personal/c10/suv-160kw-70kwh-5dr-auto-11-kwch/?offer=p-12-24-5000-n","SUV"),
 ("Skoda","Skoda Kamiq","SUV 1.0 TSI Monte Carlo Edition 5dr DSG","£2,923",36,"5,000",244,True,"skoda-kamiq-dsg","/skoda-car-lease-deals/personal/kamiq/suv-1-0-tsi-monte-carlo-edition-5dr-dsg/?offer=p-12-36-5000-n","SUV"),
 ("Volkswagen","Volkswagen Polo","Hatchback 1.0 TSI Match 5dr DSG","£2,776",36,"5,000",231,False,"vw-polo","/volkswagen-car-lease-deals/personal/polo/hatchback-1-0-tsi-match-5dr-dsg/?offer=p-12-36-5000-n","Hatchback"),
 ("Kia","Kia Picanto","Hatchback 1.0 GT-Line S 5dr Auto","£2,787",48,"5,000",232,False,"kia-picanto","/kia-car-lease-deals/personal/picanto/hatchback-1-0-gt-line-s-5dr-auto/?offer=p-12-48-5000-n","Hatchback"),
 ("Changan","Changan Deepal S05","SUV 320kW Max 69kWh AWD 5dr Auto","£4,467",60,"5,000",372,False,"changan-deepal-s05","/changan-car-lease-deals/personal/deepal-s05/suv-320kw-max-69kwh-awd-5dr-auto/?offer=p-12-60-5000-n","SUV"),
 ("Mazda","Mazda 6E","Hatchback 190kW Takumi Plus 78kWh 5dr Auto","£2,405",24,"6,000",267,False,"mazda-6e","/mazda-car-lease-deals/personal/6e/hatchback-190kw-takumi-plus-78kwh-5dr-auto/?offer=p-9-24-6000-n","Hatchback"),
]

slides = [
 ("mazda-6e","/mazda-car-lease-deals/personal/6e/hatchback-190kw-takumi-plus-78kwh-5dr-auto/?financeType=Personal+Contract+Hire&initialRental=9&contractLength=24&annualMileage=8000&includeMaintenance=false",
  "Mazda 6E 190kW Takumi Plus 78kWh 5dr Auto (350 mile range): £280 a month inc VAT. 24 month contract, 9 months upfront, 8000 miles a year. Business price £233 + VAT. Insane deal! Metallic crystal white pearl! A face looks out of the driver's window."),
 ("byd-dolphin-g","/byd-car-lease-deals/personal/dolphin-g/hatchback-1-5-dm-i-212-boost-5dr-auto/?tags=dealer+stock&financeType=Personal+Contract+Hire&initialRental=9&contractLength=36&annualMileage=8000&includeMaintenance=false",
  "BYD Dolphin G 1.5 PHEV DM-i 212 Boost 5dr Automatic: £222 a month inc VAT. 36 month contract, 9 months upfront, 8000 miles a year. Business price £185 + VAT. Pearl sunset orange! In stock now!"),
 ("leapmotor-b10","/leapmotor-car-lease-deals/personal/b10/suv-160kw-70kwh-5dr-auto/?financeType=Personal+Contract+Hire&initialRental=9&contractLength=24&annualMileage=8000&includeMaintenance=false",
  "LEAPMOTOR B10 160kW 70kWh 5dr Automatic: £237 a month inc VAT. 24 month contract, 9 months upfront, 8000 miles a year. Business price £193 + VAT. Metallic starry night blue!"),
 ("abarth-500e","/abarth-car-lease-deals/personal/500/convertible-114kw-turismo-42-2kwh-2dr-auto/?financeType=Personal+Contract+Hire&initialRental=9&contractLength=24&annualMileage=8000&includeMaintenance=false",
  "Abarth 500e 114kW Turismo 42.2kWh 2dr Automatic: £264 a month inc VAT. 24 month contract, 9 months upfront, 8000 miles a year. Business price £220 + VAT. Solid antidote white! Factory order."),
]

shouts = ["INSANE DEAL! METALLIC CRYSTAL WHITE PEARL!", "PEARL SUNSET ORANGE! IN STOCK NOW!", "METALLIC STARRY NIGHT BLUE!", "SOLID ANTIDOTE WHITE! FACTORY ORDER", "BUSINESS PRICE £233 + VAT"]

makes = [l.split(' | ') for l in open(ROOT+'/raw/links.txt').read().splitlines() if re.match(r'https://www.lingscars.com/[a-z-]+-car-lease-deals/ \| ', l)]
brand_order = "Abarth Aion|Alfa Romeo|Alpine|Audi|BMW|BMW Alpina|BYD|Changan|Chery|Citroen|Cupra|Dacia|DS|Fiat|Ford|Geely|Genesis|GWM|Honda|Hyundai|INEOS|Jaecoo|Jeep|KGM|Kia|Land Rover|LEAPMOTOR|Lepas|Lexus|Maxus|Mazda|Mercedes-Benz|MG Motor UK|MINI|Nissan|Omoda|Peugeot|Polestar|Porsche|Renault|SEAT|Skoda|smart|Subaru|Suzuki|Tesla|Toyota|Vauxhall|Volkswagen|Volvo"
names = ["Abarth","Aion","Alfa Romeo","Alpine","Audi","BMW","BMW Alpina","BYD","Changan","Chery","Citroen","Cupra","Dacia","DS","Fiat","Ford","Geely","Genesis","GWM","Honda","Hyundai","INEOS","Jaecoo","Jeep","KGM","Kia","Land Rover","LEAPMOTOR","Lepas","Lexus","Maxus","Mazda","Mercedes-Benz","MG Motor UK","MINI","Nissan","Omoda","Peugeot","Polestar","Porsche","Renault","SEAT","Skoda","smart","Subaru","Suzuki","Tesla","Toyota","Vauxhall","Volkswagen","Volvo"]
def slug(n): return re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
faq = json.load(open(ROOT+'/design-soul-2/work/faq.json'))

def offer_html(i,o):
    make,name,der,init,months,miles,price,stock,img,url,body = o
    model = name.split(' ',1)[1] if ' ' in name else name
    tilt = ['t1','t2','t3','t4'][i%4]
    st = '<span class="stock">In stock</span>' if stock else ''
    return f'''<li class="offer {tilt}" data-make="{E(make)}" data-model="{E(model)}" data-body="{body}" data-price="{price}">
<a class="poster-card" href="{L}{E(url)}">
<span class="o-head"><span class="o-name">{E(name)}</span><span class="o-der">{E(der)}</span></span>
<span class="o-price"><span class="money">£{price}</span><span class="o-unit">per month inc VAT</span></span>
<span class="o-body"><img src="assets/{img}.webp" alt="" width="500" height="333" loading="lazy">{st}
<span class="blocks"><span class="blk b-con">{months} month contract</span><span class="blk b-up">{init} initial payment</span><span class="blk b-mi">{miles} miles per annum</span></span></span>
</a></li>'''

nav = f'''<nav class="nav" aria-label="Main">
<ul>
<li><details><summary>Car leasing</summary><ul>
<li><a href="{L}/leasing/personal-car-leasing-deals/">Personal Car Leasing</a></li>
<li><a href="{L}/leasing/business-car-leasing-deals/">Business Car Leasing</a></li>
<li><a href="{L}/leasing/short-term-car-lease-deals/">Short-Term Car Leasing</a></li>
<li><a href="{L}/leasing/poor-credit/">Poor Credit Car Leasing</a></li>
<li><a href="https://docs.google.com/spreadsheets/d/1VKNHrQgBBGl_9c5rYO1_coKbjFYAIXm26njaFQrGTBw/edit?gid=0#gid=0">Poor Credit Used Car Leasing</a></li>
<li><a href="{L}/leasing/short-term-business-car-leasing-deals/">Flexible Business Car Leasing</a></li></ul></details></li>
<li><details><summary>Van leasing</summary><ul>
<li><a href="{L}/van-lease-deals/">All van lease deals</a></li>
<li><a href="{L}/leasing/short-term-van-lease-deals/">Short Term Van Lease Deals</a></li>
<li><a href="{L}/leasing/flexible-business-van-leasing-deals/">Flexible Business Van Leasing</a></li></ul></details></li>
<li><details><summary>Manufacturers</summary><ul>
<li><a href="{L}/audi-car-lease-deals/">Audi</a></li><li><a href="{L}/bmw-car-lease-deals/">BMW</a></li><li><a href="{L}/volkswagen-car-lease-deals/">Volkswagen</a></li><li><a href="{L}/skoda-car-lease-deals/">Skoda</a></li><li><a href="{L}/renault-car-lease-deals/">Renault</a></li><li><a href="{L}/car-manufacturers/">More Car Manufacturers</a></li></ul></details></li>
<li><details><summary>About Us</summary><ul>
<li><a href="{L}/about-us/">About us</a></li><li><a href="https://museum.lingscars.com/staff">Meet the team</a></li><li><a href="https://uk.trustpilot.com/review/lingscars.com">Trustpilot Reviews</a></li><li><a href="https://museum.lingscars.com/faq">FAQ'S</a></li><li><a href="https://museum.lingscars.com/">Museum</a></li></ul></details></li>
<li><a class="top" href="https://customer.lingscars.com/lingo">Your Account</a></li>
<li><a class="top" href="{L}/contact/">Contact Us</a></li>
</ul></nav>'''

flat = ''.join(f'<li>{a}</li>' for a in re.findall(r'<a [^>]*>[^<]*</a>', nav))
menu_m = f'<details class="menu-m"><summary>Menu</summary><ul>{flat}<li><a href="https://wa.me/447457406295">Chat to us on WhatsApp</a></li></ul></details>'
model_opts = ''.join(f'<option value="{E(o[1].split(" ",1)[1])}" data-make="{E(o[0])}">{E(o[0])} {E(o[1].split(" ",1)[1])}</option>' for o in {(o[0],o[1]):o for o in offers}.values())
make_opts = ''.join(f'<option>{E(n)}</option>' for n in names)

wall_posters = ''.join(f'<a class="poster p{i+1}" href="{L}{E(u)}"><img src="assets/slide-{s}.webp" srcset="assets/slide-{s}-800.webp 800w, assets/slide-{s}.webp 1600w" sizes="{"(max-width: 820px) 92vw, 900px" if i==0 else "(max-width: 820px) 30vw, 300px"}" alt="{E(a)}" width="1600" height="900"{" fetchpriority=\"high\"" if i==0 else ""}></a>' for i,(s,u,a) in enumerate(slides))

wall_parts = re.findall(r'<a class="poster.*?</a>', wall_posters)
wall_lead = wall_parts[0]
wall_rest = ''.join(wall_parts[1:])
tick_items = ''.join(f'<li>{E(x)}</li>' for x in shouts)

doors = [
 ("electric","Electric","/leasing/electric/","LING's ELECTRIC DEALS: the caricature on a rocket truck",
  "Switch to electric car leasing and enjoy zero emissions, lower costs, and instant power! ⚡ Say goodbye to petrol, diesel, and high maintenance."),
 ("in-stock","In Stock","/leasing/in-stock/","LING's IN STOCK DEALS: the caricature on a motorbike",
  "WANNA LEASE FAST? ⏩ Our best deals are on in-stock cars, ready to roll! These beauties are already ordered, factory-confirmed, and just WAITING for you."),
 ("special-offers","Special Offers","/leasing/special-offers/","LING's SPECIAL OFFERS: the caricature in a tank",
  "At LINGsCARS, we’re OBSESSED with bringing you the BEST car lease deals! Whether it’s for business, personal use, or just to look fancy, we’ve got you covered."),
]
doors_html = ''.join(f'''<li class="door d-{k}"><a href="{L}{u}"><img src="assets/tile-{k}.webp" alt="{E(alt)}" width="1000" height="563" loading="lazy"><span class="door-text"><span class="door-head">{E(h)}</span><span class="door-copy">{E(c)}</span></span></a></li>''' for k,h,u,alt,c in doors)

why = [
 ("Real People. No Scripts. No Nonsense.","When you contact us, you'll speak to someone who actually knows what they're talking about. No call centres. No sales robots. Just friendly people who'll help you find the right car, not the most expensive one."),
 ("We Love Saving You Money","We spend our days hunting down the best leasing offers from manufacturers and finance companies. If there's a better deal to be had, we'll do our best to find it."),
 ("You're Not Just Another Order Number","Whether you're leasing your first car or your fifteenth, you'll get the same honest advice and personal service. That's why so many of our customers come back every few years when it's time for their next lease."),
 ("Simple From Quote To Keys","No confusing jargon or hidden surprises. We keep you updated from enquiry through to delivery, so you know exactly what's happening every step of the way."),
]
def curly(t): return t.replace("'", "’")
why_html = ''.join(f'<div class="why-item"><h3>{E(curly(h))}</h3><p>{E(curly(p))}</p></div>' for h,p in why)
faq_html = ''.join(f'<details class="q"><summary>{E(curly(q))}</summary>' + ''.join(f'<p>{E(curly(p))}</p>' for p in a) + '</details>' for q,a in faq)
brands_html = ''.join(f'<li><a href="{L}/{slug(n)}-car-lease-deals/">{E(n)}</a></li>' for n in names)

legal_links = [("Code of Conduct","code-of-conduct"),("Cookie Policy","cookie-policy"),("Information Notice","information-notice"),("Vulnerable Persons Policy","vulnerable-persons-policy"),("Initial Disclosure Document","initial-disclosure-document"),("Terms & Conditions","terms-conditions"),("Treat Customers Fairly","treat-customers-fairly"),("Complaints Policy","complaints-policy"),("Privacy Policy","privacy-policy"),("Commission Disclosure","commission-disclosure")]
legal_html = ''.join(f'<li><a href="{L}/{s}/">{E(n)}</a></li>' for n,s in legal_links)
LEGAL = "LINGsCARS.com Limited is registered in England and Wales under company number: 06178634 [15 Riverside Studios Amethyst Road, Newcastle Business Park, Newcastle Upon Tyne, Tyne And Wear, NE4 7YL] LINGsCARS.com Limited is authorised and regulated by the Financial Conduct Authority, under FCA number: 721481. We act as a credit broker not a lender. We work with a number of carefully selected credit providers who may be able to offer you finance for your purchase. (Written Quotation available upon request). Whichever lender we introduce you to, we will typically receive commission from them (either a fixed fee or a fixed percentage of the amount you borrow) this will not affect the rate you are offered or the amount you will pay back. The lenders we work with could pay commission at different rates. All finance is subject to status and income. Terms and conditions apply. Applicants must be 18 years or over. We are only able to offer finance products from these providers. LINGsCARS.com Limited are registered with the Information Commissioner's Office under registration number: Z1098490"

page = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LINGsCARS.com: Car Leasing, Business &amp; Personal Deals</title>
<meta name="description" content="UK car leasing deals from Newcastle. Ling’s special offers, electric and in-stock deals, personal and business. Ring 0191 460 9444.">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#search">Skip to the search</a>
<header class="mast">
<a class="logo" href="{L}/"><img src="assets/lingscars-logo.webp" alt="LINGsCARS.com, no-nonsense car leasing" width="800" height="255"></a>
{nav}
{menu_m}
<div class="call"><a class="phone" href="tel:01914609444">0191 460 9444</a><a class="wa" href="https://wa.me/447457406295">Chat to us on WhatsApp</a></div>
</header>

<main id="main">
<section class="wall" aria-labelledby="h-wall">
<h1 id="h-wall" class="shout"><span>UK car leasing deals</span> <span>from Newcastle</span></h1>
{wall_lead}
<div class="posters">{wall_rest}</div>
<form class="finder" id="search" action="{L}/leasing/personal-car-leasing-deals/" aria-label="Find a deal">
<fieldset class="pair tabs"><legend class="visually-hidden">Car or van</legend>
<label><input type="radio" name="vehicle" value="car" checked><span>I want a car</span></label>
<label><input type="radio" name="vehicle" value="van"><span>I want a van</span></label></fieldset>
<fieldset class="pair sw"><legend class="visually-hidden">Personal or business</legend>
<label><input type="radio" name="type" value="personal" checked><span>Personal</span></label>
<label><input type="radio" name="type" value="business"><span>Business</span></label></fieldset>
<div class="selects">
<label><span class="visually-hidden">Make</span><select name="make" id="f-make"><option value="">All makes</option>{make_opts}</select></label>
<label><span class="visually-hidden">Model</span><select name="model" id="f-model"><option value="">All models</option>{model_opts}</select></label>
<label><span class="visually-hidden">Body style</span><select name="body"><option value="">All body styles</option><option>Hatchback</option><option>Saloon</option><option>SUV</option></select></label>
<label><span class="visually-hidden">Budget</span><select name="budget"><option value="">Any budget</option><option value="250">Up to £250 a month</option><option value="300">Up to £300 a month</option><option value="400">Up to £400 a month</option></select></label>
</div>
<button class="go" type="submit">Get deals</button>
</form>
</section>

<div class="ticker" id="ticker">
<button class="tick-btn" type="button" aria-pressed="false" data-play="Play the shouting" data-pause="Pause the shouting">Pause the shouting</button>
<div class="tick-window"><ul class="tick-track">{tick_items}</ul><ul class="tick-track" aria-hidden="true">{tick_items}</ul></div>
</div>

<section class="offers" aria-labelledby="h-offers">
<div class="offers-in">
<h2 id="h-offers" class="shout">LING<span class="lc">’s</span> special offers</h2>
<p class="result" id="result" role="status">All 12 special offers.</p>
<ul class="offer-grid">{''.join(offer_html(i,o) for i,o in enumerate(offers))}</ul>
</div>
</section>

<section class="doors" aria-label="Electric, in stock and special offers">
<ul class="door-list">{doors_html}</ul>
</section>

<section class="why" aria-labelledby="h-why">
<div class="why-in">
<h2 id="h-why" class="ink-shout">Why Choose LING<span class="lc">s</span>CARS?</h2>
<div class="why-grid">{why_html}</div>
</div>
<figure class="north">
<img src="assets/gen-tyne-bridge.webp" alt="Cartoon of the Tyne Bridge at night with a car transporter full of new cars crossing it, under a sky of paisley swirls." width="1536" height="1024" loading="lazy">
<figcaption><span class="north-head">Proudly North East. Delivering Across The UK.</span><span class="north-copy">We’re based in the North East, but we deliver lease cars to customers right across mainland UK. You get local service with nationwide deals.</span></figcaption>
</figure>
</section>

<section class="faq" aria-labelledby="h-faq">
<div class="faq-in">
<h2 id="h-faq" class="ink-shout">Frequently Asked Questions</h2>
<div class="q-list">{faq_html}</div>
</div>
</section>

<section class="brands" aria-labelledby="h-brands">
<div class="brands-in">
<h2 id="h-brands" class="shout">Browse by brand</h2>
<p class="brands-sub">Pick a brand to see our best deals.</p>
<ul class="brand-list">{brands_html}</ul>
</div>
</section>

<section class="ring" aria-labelledby="h-ring">
<div class="ring-in">
<h2 id="h-ring" class="ring-head">Contact us</h2>
<a class="ring-number" href="tel:01914609444">0191 460 9444</a>
<p class="ring-hours">Mon-Fri 9am-5:30pm</p>
<p class="ring-links"><a href="mailto:sales@lingscars.com">sales@lingscars.com</a> <a href="https://wa.me/447457406295">Chat to us on WhatsApp</a></p>
</div>
</section>
</main>

<footer class="foot">
<div class="foot-in">
<nav class="foot-col" aria-labelledby="h-legal"><h2 id="h-legal">Legal &amp; Compliance</h2><ul>{legal_html}</ul></nav>
<nav class="foot-col" aria-labelledby="h-quick"><h2 id="h-quick">Quick Links</h2><ul><li><a href="{L}/leasing/personal-car-leasing-deals/">All Car leasing Deals</a></li></ul>
<h2 class="foot-sub">Information</h2><ul><li><a href="{L}/about-us/">About Us</a></li><li><a href="{L}/meet-the-team/">Meet The Team</a></li><li><a href="{L}/faq">FAQ's</a></li></ul></nav>
<div class="foot-col social"><h2>Follow</h2><ul><li><a href="https://www.facebook.com/lingscars">Facebook</a></li><li><a href="https://x.com/LINGsCARS">X</a></li><li><a href="https://www.instagram.com/lings_cars/">Instagram</a></li><li><a href="https://www.linkedin.com/company/lingscars-com">LinkedIn</a></li><li><a href="https://www.youtube.com/@LINGsCARS">YouTube</a></li></ul>
<img class="bvrla" src="assets/bvrla.webp" alt="BVRLA Leasing Broker" width="400" height="224" loading="lazy"></div>
<p class="legal">{E(LEGAL)}</p>
<p class="powered"><a href="https://motorcomplete.co.uk/">Powered by motorcomplete</a></p>
</div>
</footer>
<script src="app.js" defer></script>
</body>
</html>
'''
open(ROOT+'/after2/index.html','w').write(page)
print('ok', len(page))
