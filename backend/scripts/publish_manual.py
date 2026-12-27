"""
GlobalPulse AI - Manual Article Publisher / Updater
Safely publishes or updates handwritten articles on GlobalPulse with idempotent operations.
Usage:
  python backend/scripts/publish_manual.py --dry-run   (Default: validates candidates & state without modifying DB)
  python backend/scripts/publish_manual.py --apply     (Applies updates/inserts to DB and pings IndexNow)
"""

import sys
import os
import argparse
from pathlib import Path
from datetime import datetime, timezone
from typing import Dict, Any, List

# Auto re-exec into backend/venv if executed with system python
_venv_py_linux = Path(__file__).resolve().parent.parent / "venv" / "bin" / "python"
_venv_py_win = Path(__file__).resolve().parent.parent / "venv" / "Scripts" / "python.exe"
_venv_py = _venv_py_linux if _venv_py_linux.exists() else (_venv_py_win if _venv_py_win.exists() else None)

if _venv_py and Path(sys.executable).resolve() != _venv_py.resolve():
    os.execv(str(_venv_py), [str(_venv_py)] + sys.argv)

# Safe Unicode output on Windows
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Ensure backend directory and root are in sys.path
SCRIPT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = SCRIPT_DIR.parent
ROOT_DIR = BACKEND_DIR.parent

for p in (ROOT_DIR, BACKEND_DIR, SCRIPT_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

try:
    from database import SessionLocal
    from models import Article, ArticleStatus
    from services.indexing_service import notify_search_engines_new_article
except ImportError:
    from backend.database import SessionLocal
    from backend.models import Article, ArticleStatus
    from backend.services.indexing_service import notify_search_engines_new_article


MANUAL_ARTICLES: List[Dict[str, Any]] = [
    {
        "slug": "public-domain-day-2027-what-enters-january-1",
        "title": "Public Domain 2027: Dracula, Frankenstein and More",
        "category": "Entertainment",
        "meta_description": "Dracula, Frankenstein, Nancy Drew books and As Time Goes By enter the US public domain on 1 January 2027. See what you can use and what stays protected.",
        "summary": "• Works from 1931 and sound recordings from 1926 become free to use in the United States on 1 January 2027.\n• The list includes the films Dracula, Frankenstein and City Lights, plus Pluto and Babar.\n• Only the original versions are free, and other countries follow different rules.",
        "image_url": "https://theglobalpulseai.com/articles/public-domain-2027.png",
        "content": """On 1 January 2027, a new batch of books, films, songs and artworks enters the public domain in the United States. That means anyone there can copy, share and adapt them without asking permission or paying a copyright fee. The new arrivals are works from 1931 and sound recordings from 1926, according to [Duke University's Center for the Study of the Public Domain](https://cspd.law.duke.edu/publicdomainday/2027).

Films

The best known names are horror classics: Dracula with Bela Lugosi and Frankenstein with Boris Karloff. The novels behind them were already free. What is new is the material the 1931 films added.

Also on the list:

City Lights, starring Charlie Chaplin
Fritz Lang's M
The Public Enemy
Dr. Jekyll and Mr. Hyde
Monkey Business, with the Marx Brothers
A dozen Mickey Mouse shorts, including The Moose Hunt, where the dog is first called Pluto

Books and characters

The Good Earth by Pearl S. Buck
The Waves by Virginia Woolf
Sanctuary by William Faulkner
The Glass Key by Dashiell Hammett
The Sittaford Mystery by Agatha Christie
The Joy of Cooking, first edition
Two Nancy Drew books: The Secret at Shadow Ranch and The Secret of Red Gate Farm
Histoire de Babar, which introduced Babar the elephant

The literary version of The Shadow also joins them.

Music and art

Songs include As Time Goes By, All of Me, Mood Indigo, Minnie the Moocher and Goodnight, Sweetheart.

Among the artworks is Salvador Dalí's The Persistence of Memory, the painting with the melting clocks.

What you still cannot use

This is where people can get into trouble.

You can use (in the US)

Still protected or restricted

The original 1931 Frankenstein film
New material in later sequels and remakes
The words and music of a 1931 song
Later recordings of that song
The 1931 version of a book
New translations and added material
An early version of a character
Later additions, and possibly trademarks

Songs need extra care. The composition and the recording have separate copyrights. You could record your own version of As Time Goes By, but that does not make someone else's recording of it free.

Donald Duck fans will have to wait. The familiar Donald does not enter until 2030, according to the Duke center.

Outside the United States

These dates apply to US law. Other countries count differently. The Duke center notes that The Sittaford Mystery stays under copyright in some places until 2047. If you publish or sell to readers outside the US, check the law where they are.

Before you use a work

1. Confirm that the version in front of you is the 1931 original.
2. Check whether the name or character is also protected by a trademark.
3. Check the rules in the countries where you will distribute it.
4. For anything commercial, ask a lawyer.

## What we do not know yet

- Which studios, publishers or independent creators will release new versions of these works.
- How rights holders will respond where trademarks or later material are involved.

Sources

[Duke Center for the Study of the Public Domain: Public Domain Day 2027](https://cspd.law.duke.edu/publicdomainday/2027)
[Duke Center: US copyright terms and public domain chart](https://cspd.law.duke.edu/publicdomainday/chart/)""",
    },
    {
        "slug": "sonos-black-friday-2026-best-deals-arc-ultra-beam-ace",
        "title": "Sonos Black Friday 2026: Best Deals on Arc Ultra, Beam, Ace",
        "category": "AI & Tech",
        "meta_description": (
            "Sonos Black Friday 2026 deals: Arc Ultra $849, Beam $339, Ace $229 in the US, plus UK prices at Currys. What is discounted, until when, and what to check."
        ),
        "summary": (
            "• Sonos is offering up to 25% off select soundbars, speakers, headphones and subwoofers through 30 November 2026, with US deals including Arc Ultra at $849 and Beam (Gen 2) at $339.\n"
            "• Tom's Guide highlights the Sonos Ace headphones at $229 ($120 off) as their lowest price ever, alongside multi-room bundles like the Ultimate Immersive Set at $2,199.\n"
            "• UK shoppers can find Currys discounts including Arc Ultra at £799 (£200 off), Beam (Gen 2) at £339 (£110 off) and Sub Mini at £339 (£90 off)."
        ),
        "image_url": "https://theglobalpulseai.com/articles/sonos-black-friday.png",
        "content": """Black Friday is on 27 November, and Sonos has already cut prices on its soundbars, speakers and headphones. Here are the prices reported by MacRumors and Tom's Guide on 19 and 25 November, with US deals first and UK deals after. Prices and stock can change quickly, so confirm the figure at checkout.

## Sonos Black Friday 2026: the short version

MacRumors reports that Sonos is offering up to 25% off select products through 30 November. The listed discounts cover speakers, soundbars, headphones and subwoofers, with several multi-room bundles included.

## US deals

These sale prices appear in MacRumors' list of Sonos.com offers. The regular prices are our arithmetic, sale price plus the listed discount, and Tom's Guide's Amazon figures mostly match them:

| Product | Sale price | Discount |
|---|---|---|
| Arc Ultra (soundbar) | $849 | $250 off |
| Beam (Gen 2) | $339 | $160 off |
| Ray (soundbar) | $169 | $50 off |
| Sonos Ace (headphones) | $229 | $120 off |
| Move 2 | $399 | $100 off |
| Era 100 | $179 | $40 off |
| Roam 2 | $139 | $40 off |
| Sub Mini | $399 | $100 off |
| Sub 4 | $719 | $180 off |

MacRumors also lists bundles, such as the Immersive Set with Beam at $1,096 ($340 off) and the Ultimate Immersive Set with Arc Ultra at $2,199 ($797 off).

Tom's Guide labels the Sonos Ace at $229 as its lowest price ever. It says the Era 100 at $179 is not the lowest price it has seen.

## UK deals

Tom's Guide lists these UK offers at Currys, with the regular price shown in brackets:

- **Arc Ultra:** £799 (was £999), £200 off
- **Beam (Gen 2):** £339 (was £449), £110 off
- **Ray:** £169 (was £199), £30 off
- **Roam 2:** £139 (was £179), £40 off
- **Sub Mini:** £339 (was £429), £90 off

## Which Sonos product should you look at?

- **Home cinema:** The Arc Ultra and Beam (Gen 2) are the soundbars with the biggest cuts in dollars. The Ray is the cheaper option.
- **Music in a room:** The Era 100 and Move 2 are the speaker deals in the lists above.
- **Headphones:** Tom's Guide calls the Ace's $229 price its lowest ever.

## Before you buy

- **Check the price at checkout.** Tom's Guide shows two different prices for the Ace, the Beam Gen 2 and the Sub Mini in different sections of the same page, so the price depends on the version and retailer.
- **Compare retailers.** The same Sonos product can be priced differently on Sonos.com and Amazon in the US and at Currys in the UK.
- **Check the end date.** MacRumors gives 30 November for the Sonos offers. Tom's Guide gives no end dates for its listings.
- **Buy from an authorised seller** if you want the manufacturer's warranty.

## What we do not know yet

- Whether any price will drop further on 27 November or Cyber Monday.
- Sonos UK prices on Sonos.com. The sources we checked list UK prices at Currys only.

This article is for information only and is not a recommendation to buy.

Sources: MacRumors, Sonos Black Friday sale (19 November 2026); Tom's Guide, best Sonos Black Friday deals (25 November 2026).""",
    },
    {
        "slug": "nvidia-reinstates-jensen-huang-ceo-stock-jumps-31-percent",
        "title": "Nvidia Reinstates Jensen Huang as CEO; Stock Jumps 31%",
        "category": "AI & Tech",
        "meta_description": (
            "Nvidia's board reinstated Jensen Huang as CEO on 23 November, six days after saying it would not. Shares rose about 31%. What changed and what is unclear."
        ),
        "summary": (
            "• Nvidia reinstated Jensen Huang as president, CEO and board member on 23 November 2026 after a unanimous board vote, reversing its 17 November stance.\n"
            "• Nvidia shares jumped about 31.5% to $165.05 on 23 November, lifting the Nasdaq by 6.5% and the S&P 500 by 4.7%, before cooling more than 5% on 24 November.\n"
            "• An independent board committee is investigating reports of a foreign intelligence effort targeting Huang, while Nvidia formed a National Security and Export Control Committee and continues cooperating with ongoing inquiries."
        ),
        "image_url": "https://theglobalpulseai.com/articles/nvidia-huang-returns.png",
        "content": """Nvidia announced on Monday 23 November 2026 that Jensen Huang has been reinstated as president, chief executive officer and a member of the board, effective immediately. The move reverses the position the chairman gave on 17 November, and Nvidia shares rose about 31% that day. Here is what Nvidia said, how the market and analysts reacted, and what remains unclear.

## What Nvidia announced

According to Nvidia's filing with the US Securities and Exchange Commission, the board voted unanimously to reinstate Huang after discussions with him, saying it was satisfied with his candor and ability to lead. The board also said it received input from senior US government levels and concluded that the reinstatement poses no national security risk.

Other points from the release:

- **Board chair:** Harvey C. Jones, who remains chair, said: "The Board believes Jensen is the right person to lead NVIDIA."
- **Colette Kress:** The interim CEO continues as chief financial officer, and the release thanks her for her service.
- **Huang's statement:** He said he takes the role "with the greatest humility and renewed commitment."
- **Investigation:** A committee of independent directors is investigating reports that Huang was the target of a foreign intelligence effort. Huang says he supports the probe and will cooperate. Nvidia has not published further details.
- **New oversight:** A National Security and Export Control Committee, made up only of independent directors, will oversee trade compliance and national security risks. Nvidia is also searching for a Chief Compliance Officer.
- **Investigations:** Nvidia says it will keep cooperating with ongoing government investigations and inquiries.

## How it got here

In a filing dated 12 November, Nvidia said Huang had resigned as CEO and board member, and named Kress interim CEO. On 17 November, at the start of Nvidia's earnings call, chairman Harvey Jones said the board "unanimously accepted his resignation and does not intend to reinstate Jensen as CEO," according to the South China Morning Post. Six days later the board reversed course. Yahoo Finance reported that President Trump had publicly urged the board to reinstate Huang the day before the announcement. We did not see the original comments.

## The market reaction

Nvidia shares closed up about 31.5% at $165.05 on 23 November, according to a market recap by US Brief that cites Yahoo Finance and CNBC. The recap calls it Nvidia's biggest one-day gain since May 2003. The Nasdaq Composite rose about 6.5%, the S&P 500 about 4.7% and the Dow about 3%, and the Nasdaq and S&P 500 had their biggest daily gains since April 2025.

Yahoo Finance reported that Nvidia had fallen for six straight days before the announcement, and that other AI-linked stocks rose as well, including TSMC, Arm and Micron. CNBC reported on 24 November that Nvidia shares fell more than 5% as the rally cooled. We could not open the full CNBC article.

## What analysts said

According to Yahoo Finance, several analysts reacted to the news:

- **Bernstein** upgraded Nvidia to Outperform from Neutral with a $200 price target, 11 days after downgrading it. Analyst Stacy Rasgon said the ongoing investigations may limit the stock's valuation for now. The team called the board's on-and-off response "clown-like."
- **Citi's Atif Malik** raised his target to $240 and said the reinstatement "removes the key overhang created by the CEO transition."
- **KeyBank's John Vinh** called it a "significantly positive development" but is waiting for more detail on the board investigation and an SEC accounting inquiry.
- **Stifel's Ruben Roy** said Huang's return removes key-person risk, but the investigations could still weigh on the stock.

## What we do not know yet

- What the independent committee's investigation will find, and when.
- Whether the SEC accounting inquiry mentioned by analysts leads to any action.
- How Nvidia shares will trade in the coming weeks. They moved sharply in both directions within days.

This article is for information only and is not investment advice.

Sources: NVIDIA Form 8-K and press release (23 November 2026, sec.gov); South China Morning Post (17 November 2026); Yahoo Finance, "Nvidia soars as board reinstates Jensen Huang" and "Wall Street analysts cheer Jensen Huang's return" (23 November 2026); US Brief market recap (23 November 2026); CNBC headline (24 November 2026).""",
    },
    {
        "slug": "robert-pattinson-new-james-bond-what-we-know",
        "title": "Robert Pattinson Is the New James Bond: What We Know",
        "category": "Entertainment",
        "meta_description": (
            "Robert Pattinson was named the new 007 on 16 November. Director, writer, release timing and what is still unconfirmed, including who will play M."
        ),
        "summary": (
            "• Amazon MGM Studios confirmed Robert Pattinson as James Bond on 16 November 2026, with Denis Villeneuve directing and Steven Knight writing the script.\n"
            "• No release date has been confirmed, though reports point to a 2028 release with filming expected to start in 2027.\n"
            "• No other cast has been announced; reports of other actors in contention and who will play M remain unconfirmed."
        ),
        "image_url": "https://theglobalpulseai.com/articles/bond-new-007.png",
        "content": """Robert Pattinson is the next James Bond. Amazon MGM Studios announced the casting on 16 November 2026, ending years of speculation about who would succeed Daniel Craig as 007. Here is what has been confirmed, what has only been reported, and what nobody has said yet.

## Who is the new James Bond?

Amazon MGM Studios confirmed that Pattinson will play James Bond in its next 007 film. ITV reports that he is 40. Craig played Bond from *Casino Royale* in 2006 to *No Time To Die* in 2021, five films in all.

In the studio's announcement, Pattinson said: "James Bond is one of the most legendary characters in cinema, and to be entrusted with 007 is the honour of a lifetime." Mike Hopkins, head of Prime Video and Amazon MGM Studios, said the studio "proudly introduce[s] Robert Pattinson as the next 007."

## Who is making the film?

According to Amazon MGM Studios:

- **Director:** Denis Villeneuve. He said "there can only be one 007."
- **Writer:** Steven Knight, who wrote the script.
- **Producers:** Amy Pascal (Pascal Pictures) and David Heyman (Heyday Films). They called Pattinson "the perfect Bond for our times."
- **Executive producer:** Tanya Lapointe.

It is the first Bond film since Amazon gained creative control of the franchise. In March 2025, Amazon MGM Studios closed a joint venture with Barbara Broccoli and Michael G. Wilson under which it took creative control of the James Bond property.

## When will the new Bond film be released?

There is no official date. Amazon's announcement does not give a release date or a filming start. Heart reported on 17 November that "everything points towards 2028" and that production is expected to begin in 2027, but it said no exact dates have been given. ITV also reports that filming is expected next year, with a 2028 release. Treat both as expectations, not confirmed dates.

## Who else is in the film?

No other cast has been confirmed. We found nothing from Amazon on who will play M or any other role, so any report naming other actors should be treated as rumour for now.

## Who else was in the running?

ITV reports that Jack Lowden, Josh O'Connor and Callum Turner were reportedly also in contention. Amazon has not commented on other candidates, so this is reporting, not confirmation.

## What is Pattinson doing before Bond?

Amazon says Pattinson is set to appear in *Dune: Part Three* and is in production on *The Batman Part II*. How those schedules fit around Bond has not been explained.

## Quick answers

**Who is the new 007 actor?** Robert Pattinson, announced by Amazon MGM Studios on 16 November 2026.

**Who is directing?** Denis Villeneuve, with a script by Steven Knight.

**Who is the new M?** Not announced.

**When does it come out?** Not confirmed. Reports point to 2028.

## What we do not know yet

- The film's title and exact release date.
- Who will play M and the rest of the cast.
- When filming begins.

Sources: Amazon MGM Studios announcement via Amazon News (16 November 2026) and its Bond updates page; ITV News (16 November 2026); Heart (17 November 2026).""",
    },
    {
        "slug": "2027-predictions-economist-imf-gartner-what-to-expect",
        "title": "2027 Predictions: Economist, IMF and Gartner Forecasts",
        "category": "AI & Tech",
        "meta_description": (
            "What will 2027 bring? The IMF forecasts 3.4% global growth, Gartner names 10 tech trends and The Economist flags 10 risks, from AI debt to Taiwan."
        ),
        "summary": (
            "• The IMF forecasts 3.4% global growth in 2027 while warning of risks from AI-linked debt, bond yields, and workplace disruption affecting 40% of jobs.\n"
            "• The Economist highlights ten major themes including post-Trump politics, Iran conflict risks, commercial space milestones, and rising AI scrutiny.\n"
            "• Gartner names ten strategic tech trends for 2027 spanning AI reasoning models, autonomous exposure remediation, and coding agent harnesses."
        ),
        "image_url": "https://theglobalpulseai.com/articles/2027-predictions.png",
        "content": """What will 2027 look like? Three widely cited outlooks, from The Economist, the International Monetary Fund (IMF) and Gartner, were published between October and November 2026. This guide sums up what each says about the economy, technology and global risks, and where they agree. These are forecasts, not facts, and all of them can change.

Disclosure: this article summarises published reports. The predictions belong to the organisations named, not to us.

## The economy: the IMF expects 3.4% growth

In its World Economic Outlook, released on 13 October 2026, the IMF forecast global growth of 3.1% in 2026, up from 3.0% in its July forecast, and 3.4% in 2027. It said growth was 3.5% in 2025.

The IMF listed several risks:

- Rising debt, including borrowing linked to AI.
- A possible correction in AI-related stock prices.
- Rising bond yields and high borrowing costs for governments.
- Cyberthreats that could disrupt financial systems.

The forecast also assumes oil averaging $96 a barrel and shipments through the Strait of Hormuz resuming by March. IMF Managing Director Kristalina Georgieva described AI's effect on jobs as "a slow moving tsunami, but a tsunami nonetheless," and estimated that about 40% of jobs worldwide will be augmented, downgraded or eliminated. Silvana Tenreyro, the IMF's director of research, said "The outlook is highly uneven."

## The world: ten themes from The Economist

According to a Türkiye Today summary of The Economist's *The World Ahead 2027*, published on 17 November 2026, the magazine's ten themes include:

- **Politics beyond Trump.** The race to succeed him gains prominence. Editor Tom Standage wrote: "The post-Trump era is beginning. But don't expect the president to go quietly."
- **The Iran conflict.** It could disrupt energy flows, fertiliser supplies and food security.
- **Extreme weather.** More heat, drought and wildfires are expected, with renewables possibly gaining ground.
- **AI scrutiny.** Rising corporate debt and opaque financing could raise the risk of an AI market crash.
- **France and Europe.** A possible Marine Le Pen victory could strain the Franco-German partnership.
- **Borrowing costs.** Rising government debt and higher bond yields are pressuring developed economies.
- **China and Taiwan.** Xi Jinping is reportedly seeking to have China's military ready to capture Taiwan by 2027.
- **Weight-loss drugs.** Wider use of treatments such as Ozempic could shift spending towards clothing, cosmetics and fitness.
- **The commercial space race.** SpaceX's Starship is expected to begin regular satellite launches, and the first private space station is set to launch.
- **Hollywood.** Studios are looking for new audiences as low-budget YouTuber productions challenge traditional filmmaking.

We read a summary of the report, not the full text, so check The Economist for the details behind each theme.

## Technology: Gartner's ten trends

On 20 October 2026, Gartner announced its top strategic technology trends for 2027 at its IT Symposium/Xpo. The list is:

1. Large Quantitative Models, for analysing numerical data.
2. Speech Reasoning Models, voice AI that reasons directly on audio.
3. World Models, which let machines simulate outcomes before acting.
4. AI Context Platforms, which give AI agents the knowledge to make decisions.
5. Agent Coding Harness, a control system for autonomous coding agents.
6. AI Agent Identity, controls linking agents to their credentials and actions.
7. Autonomous Exposure Remediation, which finds and fixes security vulnerabilities automatically.
8. Sovereign Tech, designed so organisations can exit critical providers.
9. Disposable Applications, software meant to be retired once its need ends.
10. Wetware as a Service, remote access to biological systems that perform computation.

Gartner makes two predictions along the way. By 2027, it says organisations prioritising semantics in AI-ready data will improve agentic AI accuracy by up to 80% and cut costs by up to 60%. By 2028, it says 25% of enterprise security breaches will trace back to AI agent abuse.

## Where the forecasts agree

- **AI is both the engine and the risk.** The IMF and The Economist both flag AI-linked debt and a possible market correction, while Gartner focuses on AI agents and their security.
- **Borrowing costs matter.** The IMF and The Economist both point to bond yields and government debt.
- **Energy and geopolitics.** The IMF's oil assumption and The Economist's Iran theme both depend on how the conflict develops.

## What we do not know

- Whether growth reaches the IMF's 3.4%. The forecast depends on assumptions about oil and shipping that could change.
- Whether any single event on The Economist's list happens. It describes themes to watch, not certainties.
- How quickly the Gartner trends reach businesses outside large organisations.

This article is for information only and is not investment advice.

Sources: IMF World Economic Outlook, October 2026 (imf.org; coverage by NBC New York, 13 October 2026); Gartner press release, "Gartner Identifies the Top Strategic Technology Trends for 2027" (20 October 2026); Türkiye Today summary of The Economist's The World Ahead 2027 (17 November 2026).""",
    },
    {
        "slug": "black-friday-2026-gaming-deals-what-is-cheaper",
        "title": "Black Friday 2026 Gaming Deals: What Is Actually Cheaper",
        "category": "AI & Tech",
        "meta_description": (
            "Black Friday is 27 November. Early US gaming deals on DualSense, Switch 2 and more are live, "
            "but GTA 6 is not discounted. Here is what is listed and what to check."
        ),
        "summary": (
            "• Black Friday 2026 falls on 27 November with early US deals already live across PlayStation, Xbox and Nintendo accessories.\n"
            "• Nintendo Switch 2 Mario Kart World bundles and DualSense controllers see notable early discounts, while GTA 6 has no game-level discounts.\n"
            "• Shoppers should compare retailers, check price history, and confirm seller details before purchasing amid fluctuating stock."
        ),
        "content": """Black Friday 2026 falls on Friday 27 November, and early gaming deals are already live in the US. Here is what GamesRadar and PC Guide currently list, what is not discounted, and what to check before you buy. All prices below are US dollars from US retailers, so UK and other regions will differ.

## Key dates

GamesRadar says the main event is 27 November, and that Nintendo's Black Friday deals start on Sunday 22 November. PC Guide lists Cyber Monday as 30 November. GamesRadar's live blog was last updated on 20 November, and prices can change quickly.

## PlayStation and Xbox deals listed

- **DualSense controller:** $74.99 down to $54.99 at Amazon. Some colours, including Cobalt Blue and Techno Red, were out of stock at the time, and the GTA 6 special edition is excluded.
- **DualSense Edge:** listed at $169, with no retailer stated.
- **Resonance: A Plague Tale Legacy (PS5):** $59.99 down to $39.99 at Amazon.
- **Nacon Revolution X Unlimited (Xbox):** $199.99 down to $149.99 at Amazon.
- **PlayStation Access Controller:** $59.99, down from $89.99 at Amazon, ending 1 December, according to PC Guide.

## Nintendo Switch 2 deals

GamesRadar says the Mario Kart World bundle is $549.99 at Amazon now, and is expected to be $499.99 from Sunday, with Mario Kart World included and three months of Switch Online. Six physical games are expected to drop by $20 on Sunday at Amazon, including Donkey Kong Bananza at $49.99 and Metroid Prime 4 Beyond at $39.99. These are listed as upcoming, not confirmed live.

## Is GTA 6 on sale?

Not on the pages we checked. GamesRadar mentions no discount on the game, and PC Guide says not to expect big savings on the game itself in its first weeks. PC Guide says savings are more likely on console bundles, console discounts, or retailer gift cards and store credit. Its GTA 6 deals section lists only accessories and other games.

## Other retailer offers

GamesRadar lists Best Buy at up to 60% off PlayStation items, Walmart accessories from $4.99, Target at up to 30% off accessories, Woot at up to 29% off Switch games, and PS Direct at up to $30 off controllers. Some Amazon offers are for Prime members only.

## Before you buy

- **Check stock and price history.** Several discounted items sold out or went back up within hours, and GamesRadar notes a game price rose about an hour after a brief drop.
- **Compare retailers.** Some offer coupons, gift cards or bonus subscriptions.
- **On Walmart,** GamesRadar suggests filtering to items sold by Walmart itself to avoid unreliable third-party sellers.
- **Dates conflict.** PC Guide shows different "last checked" dates on the same page, so confirm the price at checkout.

## What we do not know yet

- Which deals will be best on 27 November. Retailers often hold stock back and rotate offers.
- UK prices. The sources we checked list US dollars only.

Sources: GamesRadar, early Black Friday deals for gamers live blog (updated 20 November 2026); PC Guide, GTA 6 Black Friday deals 2026 (updated 17 November 2026).""",
    },
    {
        "slug": "anthropic-record-ipo-81-billion-first-day-nasdaq",
        "title": "Anthropic's Record $81.3B IPO: What Happened on Day One",
        "category": "AI & Tech",
        "meta_description": (
            "Anthropic raised a record $81.3B in its Nasdaq IPO on 19 November. "
            "Offer price, first-day move, valuation figures, the risks analysts flag, and what is unclear."
        ),
        "summary": (
            "• Anthropic raised a record $81.3B in its Nasdaq debut under ticker ANT, selling 980 million shares at $83 each.\n"
            "• Shares surged 34% at open to $111.50 before settling 17% higher at $97.17 amid broader market declines.\n"
            "• Reported risks include lack of profitability, $6.2B in debt, heavy long-term infrastructure commitments, and proposed bipartisan AI disclosure legislation."
        ),
        "content": """Anthropic, the AI company behind the Claude models, began trading on the Nasdaq on Thursday 19 November 2026 under the ticker ANT, after raising $81.3 billion in what is described as the largest initial public offering on record. Here is what the main reports say about the numbers, the first-day trading and the risks, and what is still unclear.

Disclosure: this article was drafted with the help of Claude, an AI model made by Anthropic, the company it covers. Every figure below comes from the cited sources.

## The offering

According to CBS News, Anthropic sold 980 million Class A shares at $83 each, above an original range of $70 to $78 that was raised amid strong demand. The $81.3 billion raised is ahead of the roughly $75 billion SpaceX raised in its June IPO. CBS reports that about 7.4% of shares are available for public trading, per Renaissance Capital.

CBS also reports that Anthropic plans to raise a further $26 billion from companies including AMD, Broadcom, Google, Microsoft and Nvidia, which would bring total fundraising to about $107 billion.

## First day of trading

- **Open:** $111.50, about 34% above the offer price.
- **Intraday high:** $114.99, which valued the company at more than $2 trillion at the peak, per CBS.
- **Close:** $97.17, up 17% from the offer price.

The debut came on a weak day for the broader market. CBS reports the Nasdaq fell about 2.3%, the Dow more than 1,100 points and the S&P 500 about 2%.

## Why the valuation figures differ

Different outlets quote different valuations because they use different share prices. Seoul Economic Daily reports about $1.5 trillion at the offer price, about $1.75 trillion at the first-day close, and up to about $2.01 trillion at the intraday peak. The same report says Morningstar analyst Malik Ahmed Khan put fair value at $92 per share, about 5% below the close.

## What analysts and experts said

Dan Ives of Yorkville Ives & Co. called the IPO an "A-plus success," according to CBS. Jay Ritter of the University of Florida said that "both the jump from the offer price and the high volatility are not surprising." Sam Grelck of Truist Advisory Services said the IPO should not be seen as a verdict on AI, but that the reception could show investor appetite for the AI theme.

## The risks reported

CBS lists several risks:

- Anthropic has not yet turned a profit, and the article gives no revenue figures.
- It had $6.2 billion in debt as of 30 September and commitments of nearly $1 trillion on chips and AI infrastructure through 2045.
- A Truist study of 32 of the largest IPOs found more than half of them saw shares fall at least 50% at some point in their first year.
- Wider concerns include AI company debt and returns, possible political scrutiny of the AI boom, and the departure of Jensen Huang from Nvidia.

The Neuron's 20 November roundup also reports that four US senators introduced bipartisan legislation requiring public companies to disclose more AI-related information, prompted in part by the IPO. We did not verify this with a primary source.

## What we do not know yet

- How ANT will trade in the coming weeks. Early trading was volatile.
- Revenue and profit figures, which the CBS article does not give.
- Whether the proposed AI disclosure bill will advance.

This article is for information only and is not investment advice.

Sources: CBS News, Anthropic shares gain 17% on first day of trading (updated 19 November 2026); Seoul Economic Daily, Anthropic debuts at $1.75 trillion (21 November 2026); Forbes Middle East, Anthropic IPO raises record $81.3B (headline and opening price only); The Neuron, Everything that happened in AI today (20 November 2026).""",
    },
    {
        "slug": "gta-6-uk-prices-editions-where-to-buy",
        "title": "GTA 6 in the UK: Prices, Editions and Where to Buy",
        "category": "Entertainment",
        "meta_description": (
            "GTA 6 is out now in the UK on PS5 and Xbox. Prices, editions, what we found on Asda and Tesco, "
            "reported retailer deals and what to check before you buy."
        ),
        "summary": (
            "• GTA 6 is available in the UK for £69.99 (Standard Edition code-in-a-box) and £89.99 (Ultimate Edition digital).\n"
            "• Asda offered a £59.97 deal via loyalty coupon (now expired), while Tesco listings remain unconfirmed.\n"
            "• Codes are region-locked on PlayStation, physical copies lack discs, and early launch access is single-player only."
        ),
        "content": """Grand Theft Auto VI launched on 19 November 2026 on PlayStation 5 and Xbox Series X|S, according to Rockstar Games. If you are in the UK and have not bought it yet, this guide covers the confirmed price, the two editions, what we could and could not confirm about Asda and Tesco, and deals reported by UK shoppers.

Updated 22 November 2026 with Asda and retailer-deal details.

## When did GTA 6 unlock in the UK?

Rockstar listed 19 November as the launch date and said pre-load began on 10 November. PC Gamer reported that the rollout is rolling rather than simultaneous: pre-loaded copies unlock at midnight local time on 19 November in each region, which means players in New Zealand get in first. In the UK, that points to the start of 19 November, though Rockstar has not published an exact unlock time in the pages we checked.

## GTA 6 prices and editions in the UK

Retailer trackers from TechRadar and GamesRadar list two editions:

- **Standard Edition:** £69.99 in the UK ($79.99 in the US). The physical version is a code in a box, with no disc inside, according to TechRadar and the Rockstar Store listing.
- **Ultimate Edition:** £89.99 in the UK ($99.99 in the US). GamesRadar says it is sold through the PlayStation and Xbox digital stores only, and TechRadar says a physical Ultimate box had not been spotted.

Both trackers were last updated before launch (TechRadar in June, GamesRadar in August), so treat the figures as the recommended prices and confirm the current price at checkout.

## Does Asda sell GTA 6?

Partly confirmed. A deal posted on HotUKDeals lists "Grand Theft Auto VI" at **£59.97** at Asda for the PS5 and Xbox Series X|S code-in-a-box versions, using a coupon in the Asda Rewards app. The listing says it was in-store only and for "selected accounts," and the page now states that the deal is no longer available.

A search also returns an Asda George product page titled "Grand Theft Auto VI - PS5 (Code in Box)". We could not load that page, so we cannot confirm its current price or stock. Check Asda directly before travelling to a store.

## Does Tesco sell GTA 6?

We could not confirm it. We searched for a Tesco listing and found no Tesco price or stock page in the results, so we are not stating one. Check the Tesco website or app, and compare it with the retailers below.

## Other UK retailers and deals

GamesRadar and TechRadar list Amazon UK, Argos, GAME, Currys, Very, ShopTo, John Lewis, Smyths Toys and the PlayStation Store for the Standard Edition, mostly at £69.99. Amazon UK was shown at £67.99 in the August update.

HotUKDeals also lists these offers, which may have changed or ended:

- **AO:** the PS5 code-in-a-box version at £64 for AO members, with free delivery.
- **ShopTo:** the Standard Edition plus an Ultimate upgrade at £81.80 using ShopTo credit, which the listing compares with paying £89.99 directly through the PlayStation Store.

These come from deal listings, not from the retailers' own pages, so confirm the price at checkout.

## Pre-order bonuses

The Rockstar Store said orders placed before 20 November included the Vintage Vice City Pack, "while supplies last". That window has now closed, so check with the retailer whether it still applies to your order. TechRadar and GamesRadar add that digital pre-orders on the PlayStation Store or Xbox included one free month of GTA+.

## Bundles

GamesRadar and TechRadar listed EE bundles of a PS5 Slim with GTA 6 at around £588 to £603 and a PS5 Pro with GTA 6 at around £808 to £843 in their trackers, with prices moving between updates. Check the current price, as bundle deals change often.

## Before you buy

- **PlayStation Store codes are region-locked.** GamesRadar notes that a code bought in one region only works there, while Xbox codes are not restricted in the same way.
- **There is no PC version yet.** PC Gamer says Rockstar has not announced a PC date.
- **Launch is single-player.** PC Gamer reports that the online mode is not part of the launch.
- **It is an adult game.** The Rockstar Store lists an ESRB Mature rating.
- **Check your boxed code.** Dexerto reported that some buyers received boxes with a missing or already-used code. If yours does not work, contact the retailer first.

## Quick answers

**Is GTA 6 on PS5 and Xbox?** Yes, Rockstar names PS5 and Xbox Series X|S.

**What is the cheapest way to buy it in the UK?** The listed price is £69.99 for the Standard Edition. Deal listings have shown lower prices, such as £59.97 at Asda with a coupon (in store, selected accounts, now ended) and £64 at AO for members. Check prices at checkout.

**Does Tesco have it?** We could not confirm a Tesco listing.

Sources: Rockstar Games (rockstargames.com newswire and store.rockstargames.com), PC Gamer live launch coverage (18 November 2026), TechRadar GTA 6 pre-order tracker (updated 27 June 2026), GamesRadar where to pre-order GTA 6 (updated 24 August 2026), HotUKDeals GTA VI deal pages (Asda, AO, ShopTo listings), Dexerto (15 November 2026).""",
    },
    {
        "slug": "economic-outlook-2027-imf-oecd-world-bank-forecasts",
        "title": "2027 Economic Outlook: IMF, OECD, World Bank Compared",
        "category": "AI & Tech",
        "meta_description": (
            "IMF 3.4%, OECD 3.0%, World Bank 2.8%: three 2027 global growth forecasts compared, why they differ, and the energy, debt and AI risks all three flag."
        ),
        "summary": (
            "• The IMF forecasts 3.4% global growth for 2027, the OECD 3.0% and the World Bank 2.8%, a 0.6-point gap between the highest and lowest.\n"
            "• The forecasts differ partly because of publication dates, energy price assumptions and, possibly, how national growth rates are weighted.\n"
            "• All three flag Middle East energy risks, rising bond yields and debt, and the chance that AI investment disappoints."
        ),
        "image_url": "https://theglobalpulseai.com/articles/economic-outlook-2027.png",
        "content": """Three major institutions have published global growth forecasts for 2027, and they do not agree. The IMF expects 3.4%, the OECD 3.0% and the World Bank 2.8%. This guide puts the numbers side by side, explains why they differ and lists the risks all three flag. These are forecasts, not facts, and the assumptions behind them can change.

## The forecasts side by side

| Institution | Published | 2026 growth | 2027 growth |
|---|---|---|---|
| IMF | 13 October 2026 | 3.1% | 3.4% |
| OECD | 23 September 2026 | 2.9% | 3.0% |
| World Bank | 11 June 2026 | 2.5% | 2.8% |

CGTN reports that the IMF's 2027 figure is unchanged from its July forecast. Euronews reports that the OECD raised its 2026 forecast by 0.1 percentage point and trimmed 2027 by 0.1. The World Bank said growth should recover to 2.8% in 2027, still 0.4 percentage points below the 2010s average.

The gap between the highest and lowest 2027 forecast is 0.6 percentage points (our arithmetic).

## Why the numbers differ

- **Different dates.** The World Bank published in June, before the OECD and the IMF. Its forecast assumed the worst energy disruptions would ease in July, while the IMF assumes oil and gas shipments through the Strait of Hormuz resume by March.
- **Different weights, possibly.** The IMF has explained that the weights used to add up national growth rates make a big difference to global growth, because purchasing power parity weights give developing countries such as China and India a larger share of the world economy than market exchange rates do. The gap is not new: for 2025 the IMF reports 3.5% growth and the World Bank 2.9%. We did not confirm which weights each institution uses, so treat this as a possible explanation, not a proven one.
- **Different energy assumptions.** The IMF assumes oil averages $96 a barrel in 2026, and the World Bank projects Brent at $94. The OECD says an assumed fall in energy prices in 2027 is projected to help stabilise global growth.

## Inflation and the big economies

- **Inflation:** The IMF expects global headline inflation of 4.7% in 2026, easing to 4.1% in 2027. The World Bank expects 4.0% in 2026, up from 3.3% in 2025. The OECD puts G20 headline inflation at 4.1% in 2026. These measures cover different groups of countries, so compare them with care.
- **United States:** The IMF forecasts 2.3% growth in both 2026 and 2027. The OECD forecasts 2.2% for 2026.
- **Euro area:** The IMF forecasts 1.1% in 2026 and 1.2% in 2027, according to the Associated Press. The OECD forecasts 1.0% in both years.
- **Emerging and developing economies:** The IMF forecasts 3.7% in 2026 and 4.4% in 2027. The World Bank forecasts 3.6% and 4.2%.

## The risks all three flag

- **Energy and the Middle East.** The World Bank says growth could fall to 1.3% in 2026 if energy disruption is more severe and comes with substantial financial stress. The OECD lists prolonged disruption to Middle East exports among its main risks.
- **Debt and bond yields.** The IMF points to rising debt, including AI-related borrowing, and high borrowing costs. The OECD cites further rises in long-term government bond yields.
- **AI investment.** The IMF warns of a possible correction in AI-related stock prices. The OECD flags AI investment returns that fall short of expectations, and the World Bank lists equity corrections in technology.
- **Weather.** The OECD names a very strong El Nino and its effect on harvests and food prices. The World Bank cites more frequent weather-related disasters.

The IMF also says there is about a 10% chance that global growth in 2027 falls below 2%, down from 20% in its April estimate.

## What we do not know

- Whether oil and gas shipments resume on the IMF's timetable. Its 3.4% forecast depends on it.
- Whether the World Bank will revise its June forecast. The sources we checked show nothing newer.
- The OECD's 2027 forecasts for inflation and for the United States, which the pages we read did not give.
- Which weighting method each institution uses.

This article is for information only and is not investment advice.

Sources: IMF, World Economic Outlook, October 2026 (imf.org, 13 October 2026) and Chapter 1; Associated Press coverage via NBC New York (13 October 2026); CGTN (13 October 2026); OECD, Interim Economic Outlook, September 2026 (oecd.org) and Euronews (23 September 2026); World Bank, Global Economic Prospects, June 2026 (press release, 11 June 2026); IMF Finance & Development, Purchasing Power Parity: Weights Matter.""",
    },
    {
        "slug": "gta-6-physical-copy-uk-code-in-box-no-disc-your-rights",
        "title": "GTA 6 Physical Copy in the UK: No Disc, What Is in the Box",
        "category": "Entertainment",
        "meta_description": (
            "GTA 6 boxed copies in the UK hold a download code, not a disc. What is in the box, the £64.99 price, and what your rights are if the code fails."
        ),
        "summary": (
            "• Rockstar confirmed that physical GTA 6 copies contain a code for the digital download and no disc, with boxes reaching stores on 12 November, a week before the 19 November launch.\n"
            "• UK reports list the boxed Standard Edition at £64.99 at Argos, against £69.99 for the digital download, with a code, an empty disc spindle and an A3 poster in the box.\n"
            "• If a code fails, the Consumer Rights Act 2015 covers faulty digital content, but whether a boxed code counts as goods or digital content is not settled in the sources we checked."
        ),
        "image_url": "https://theglobalpulseai.com/articles/gta-6-physical-copy-uk.png",
        "content": """If you bought GTA 6 in a UK shop, the box does not contain a game disc. Rockstar confirmed that physical copies hold a code for the digital download instead. This guide explains what is in the box, what it costs, what you give up compared with a disc, and what the law says if the code does not work. Details come from the sources named below and can change.

## What Rockstar confirmed

GamesRadar reported on 24 June 2026 that Rockstar confirmed physical copies are "a code in a box". The listing states that "a disk will not be included in the box". According to GamesRadar, physical copies reach stores on 12 November, a week before the 19 November launch, so buyers can pre-load the game.

TechRadar adds that players get a digital licence for the game instead of a disc. Both outlets say fans reacted with disappointment. TechRadar offers one explanation, that Rockstar may be trying to reduce leaks, and presents it as speculation.

## What is in the UK box

ShopAppy, summarising reports from the Mirror and the Express, lists three things in the box:

- A download code.
- An empty plastic disc spindle.
- A double-sided A3 poster.

The code works on consoles without a disc drive, such as the PS5 Digital Edition, according to ShopAppy.

## Price and where to buy

| Version | UK price | Source |
|---|---|---|
| Standard Edition, download | £69.99 | Novuna Personal Finance, via ShopAppy |
| Standard Edition, boxed code | £64.99 at Argos | The Mirror, via ShopAppy |
| Ultimate Edition | £89.99, digital only | ShopAppy |

ShopAppy, citing the Mirror, lists Argos, Currys, Amazon UK and GAME as stockists of the boxed copy. Prices change often, so confirm the figure at checkout.

## What you give up compared with a disc

- **You must download the game.** The box holds a code, not the game itself.
- **Resale is unclear.** GamesRadar's writer argues that anyone hoping to resell the game or keep a lasting physical version is out of luck. We did not find a statement from Rockstar on resale.
- **No boxed Ultimate Edition.** ShopAppy says the Ultimate Edition has no boxed version.

## If your code does not work

ShopAppy reports, citing Power Up Gaming on 13 November, that some sealed copies had codes that were rejected or already redeemed. It says the scale is not established. Contact the retailer that sold you the box first.

On your legal rights, the Consumer Rights Act 2015 covers digital content:

- **Repair or replacement.** Section 43 says the trader must fix or replace faulty digital content within a reasonable time, at no cost to you.
- **Price reduction.** Section 44 lets you ask for a reduction, which can be the full price, if repair or replacement is impossible or not done in a reasonable time.
- **Refund.** Section 45 gives the right to a refund of all money paid, within 14 days of the trader agreeing you are entitled to it, using your original payment method.

For changing your mind, Which? explains that to get a download within the 14-day cancellation period you must agree to waive your cancellation rights, and that you lose the right to cancel once the download starts. It also lists software with a broken seal among the exemptions.

## Before you buy

- **Check the retailer's returns policy** before you open the box.
- **Keep your receipt** and a photo of the code's packaging if the code is rejected.
- **Do not redeem the code until you are ready to download**, because opening the seal and downloading may affect your cancellation rights.
- **Buy from a shop, not a private seller**, if you want the strongest protection, as ShopAppy advises.

## What we do not know

- Whether the law treats a boxed code as goods or as digital content. The sources we checked do not say, so ask the retailer or Citizens Advice.
- How many boxes shipped with faulty codes.
- Whether Rockstar will release a disc version later. GamesRadar's writer hopes the code-in-a-box approach is temporary, but gives no evidence for it.
- Current stock and prices at each UK retailer.

This article is for information only and is not legal advice.

Sources: GamesRadar, "GTA 6 physical copies are a code in a box" (24 June 2026); TechRadar, "GTA 6 physical copies have a download code in the box" (24 June 2026); ShopAppy, "GTA 6 in the UK: boxed code vs download" (updated 28 November 2026); Consumer Rights Act 2015, sections 43 to 45 (legislation.gov.uk); Which?, Consumer Contracts Regulations guide.""",
    },
    {
        "slug": "amazon-decart-7-5-billion-deal-explained",
        "title": "Amazon's $7.5 Billion Decart Deal Explained: What It Means for the AI Chip War",
        "category": "AI & Tech",
        "meta_description": (
            "Amazon agrees to buy Decart's AI optimization tech for a reported $7.5B to boost Trainium chips and rival Nvidia. What is confirmed and what is not."
        ),
        "summary": (
            "• Amazon announced on November 23 a deal to buy the core Decart Optimization Stack (DOS) technology and bring Decart's three co-founders and research team into Amazon, reportedly for $7.5 billion.\n"
            "• Decart's software will help optimize AI inference and Amazon's custom Trainium silicon to train and run AI models faster and at lower cost, challenging Nvidia's AI chip dominance.\n"
            "• The deal awaits regulatory clearance with no confirmed timeline, Amazon has not officially confirmed the $7.5B figure, and external Trainium sales terms remain unconfirmed."
        ),
        "image_url": "https://theglobalpulseai.com/articles/amazon-decart.png",
        "content": """Amazon has signed an agreement to buy the core technology of Israeli AI startup Decart for $7.5 billion, one of the largest AI talent-and-technology acquisitions of the year. The deal, announced by Amazon on November 23, hands the e-commerce and cloud giant the proprietary software behind the Decart Optimization Stack (DOS) — and brings Decart's three co-founders, Dean Leitersdorf, Moshe Shalev and Orian Leitersdorf, along with their team of AI researchers and engineers, into Amazon.

## What Amazon is actually buying

Unlike a traditional acquisition, Amazon is purchasing the technology behind DOS rather than the company's entire product line. Decart Optimization Stack is software designed to make AI models run faster and more efficiently across a range of hardware. According to Amazon's own announcement, Decart's technology will help Amazon optimize both AI inference and its custom silicon performance, "so more customers can train and run AI models faster and at lower cost."

Since 2025, Decart's team had already been working closely with Amazon, delivering performance results on Trainium — Amazon's in-house AI training chip — using a full-stack approach that spans both software and hardware. That collaboration was effectively a long trial run before the purchase.

## Why it matters: the AI chip war

The deal is aimed squarely at Nvidia's dominance in AI chips. Amazon has spent years building its own silicon portfolio — from Graviton (general purpose) to Trainium (AI training and inference) — and reports from Calcalist suggest the acquisition follows the collapse of earlier Decart acquisition talks with Anthropic and Nvidia.

"Every leap forward in AI starts with getting more out of every chip," said Peter DeSantis, Senior Vice President of foundational AI models, custom silicon and quantum computing at Amazon. "More efficient compute means better training, better reinforcement learning, faster inference, and better models for customers at a lower cost."

Decart co-founder and CEO Dean Leitersdorf said joining Amazon "gives our team the scale, the customers, and the infrastructure to pursue that mission faster than we could on our own."

## The bigger picture

The purchase lands amid a wider debate about how much power a handful of technology companies now hold over the global economy. Commentators and business leaders have warned that advanced AI and concentrated tech power are creating "hostage-like" conditions, where attempts to rein in the biggest firms could themselves trigger downturns. TechCrunch reports the deal comes as Amazon prepares to sell Trainium chips more broadly, turning its internal chip effort into an external business.

For customers, the near-term impact is efficiency: faster AI inference at lower cost on AWS. For the industry, it signals that custom-silicon players like Amazon are willing to spend billions to reduce their dependence on Nvidia — and that elite AI engineering talent has become one of the most expensive assets in technology.

## What we do not know

- The deal has not closed yet. Amazon says completion is subject to "customary closing conditions, including regulatory clearance," and there is no confirmed timeline.
- The $7.5 billion valuation comes from Bloomberg and Calcalist reporting; Amazon's official announcement does not state the deal value.
- What happens to Decart's remaining business and products outside the DOS technology was not specified.
- Whether Trainium chips will actually be sold to external customers, and on what terms, remains unconfirmed.

## Sources

- Amazon (official announcement, Nov 23, 2026): https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization
- Bloomberg (Nov 23, 2026): https://www.bloomberg.com/news/articles/2026-11-23/amazon-is-said-to-pay-7-5-billion-for-ai-startup-decart-s-tech
- Calcalist / CTech (Nov 23, 2026): http://www.calcalistech.com/ctechnews/article/g0mtcg4mi
- TechCrunch (Nov 23, 2026): https://techcrunch.com/2026/11/23/amazon-snaps-up-decarts-ai-optimization-tech-for-7-5b-as-it-prepares-to-sell-trainium-chips/
- SiliconANGLE (Nov 23, 2026): https://siliconangle.com/2026/11/23/amazon-acquires-key-assets-of-ai-startup-decart-for-reported-7-5b/""",
    },
    {
        "slug": "cyber-monday-gaming-deals-2026-ps5-switch-2",
        "title": "Cyber Monday Gaming Deals 2026: PS5, Switch 2, GTA 6 — What's Actually Worth Buying",
        "category": "AI & Tech",
        "meta_description": (
            "Cyber Monday 2026 gaming deals: Switch 2 + Mario Kart World $499, PS5 refurbished from $499.99, DualSense $54, and why GTA 6 bundles above retail are a trap."
        ),
        "summary": (
            "• The Nintendo Switch 2 + Mario Kart World bundle is $499 ($50 off) through December 5, while standalone Switch 2 consoles are $469 at Woot and a 512GB microSD Express card is $98.99.\n"
            "• New PS5 Digital ($599) and PS5 Pro ($899.99) consoles remain at list price, though Sony's certified refurbished store offers savings from $499.99 alongside discounts on DualSense controllers and games.\n"
            "• GTA 6 launched on November 19 with no Cyber Monday discount; Mashable and 9to5Toys warn against unofficial reseller bundles priced above retail."
        ),
        "image_url": "https://theglobalpulseai.com/articles/cyber-monday-gaming-2026.png",
        "content": """Cyber Monday 2026 is here, and for gamers it lands at a strange moment: the PlayStation 5 is back in stock but stubbornly full-priced, the Nintendo Switch 2 has real discounts for the first time this season, and GTA 6 — the year's biggest game — is being bundled by resellers at inflated prices. Here is what is actually worth buying today, and what to skip.

## Nintendo Switch 2: the best Cyber Monday deal

The headline deal is the Nintendo Switch 2 + Mario Kart World bundle at $499, down from $549.99, available at Amazon, Walmart, Target, Best Buy and Nintendo. That $50 discount effectively reverses the console's recent price bump, and the deal runs through December 5 or while supplies last, according to Mashable. If you do not want the bundle, the standalone Switch 2 is $469 at Woot — $30 below its $499 list price.

Accessory deals are also strong: a SanDisk 512GB microSD Express card is $98.99 (normally $129.99) — worth noting because older, cheaper microSD cards cannot run Switch 2 games — while Pokémon Legends: Z-A is down to $49.94 from $69.99.

## Is the PS5 on sale for Cyber Monday 2026?

Not really. The PS5 Digital Edition is in stock at $599 at major retailers, but at list price. The PS5 Pro sits at $899.99 with no discount either. The genuine saving is Sony's certified refurbished store: $499.99 for a refurbished Digital Edition, $549.99 for the Disc Edition and $849 for the PS5 Pro — each with a one-year warranty, making it a safe way to save roughly $50–$100.

The real PlayStation discounts are on games and controllers:

* DualSense controller: $54 (was $74.99), or $59 for the Chroma Teal color (was $79.99)
* DualSense Edge pro controller: $169 (was $199.99)
* Sony Inzone H9 wireless headset: $138 (was $329.99)
* Elden Ring: $15
* Marvel's Spider-Man 2: $29.99 at Best Buy
* Ghost of Yōtei: $34.97
* Astro Bot: $37
* Marvel's Wolverine: $49.97

## GTA 6 and Cyber Monday: what to know

[GTA 6](/news/gta-6-physical-copy-uk-code-in-box-no-disc-your-rights) launched on November 19, and new AAA releases almost never get discounted in their launch window — so any "GTA 6 Cyber Monday deal" you see deserves suspicion. Mashable and 9to5Toys both warn that unofficial reseller bundles are listing GTA 6, and PS5 consoles, above retail price. If a bundle costs more than buying the items separately at a major retailer, it is not a deal.

## What to avoid today

* **Reseller bundles** priced above retail, especially GTA 6 and PS5 bundles on marketplace listings.
* **Third-party marketplace sellers** on Amazon or Walmart — buy from the retailer itself.
* **Old microSD cards** marketed for the Switch 2 — only microSD Express cards run Switch 2 games.
* **Fake markdowns** — if the "regular price" is not a price the item actually sold for recently, the discount is theater.

## FAQs

**Is the PS5 on sale on Cyber Monday?**
No — it is in stock at $599 list price. Sony's certified refurbished Digital Edition at $499.99 is the cheapest route.

**What is the best gaming deal on Cyber Monday 2026?**
The Switch 2 + Mario Kart World bundle at $499, since it includes a full-priced game.

**How long do Cyber Monday gaming deals last?**
The Mario Kart bundle runs through December 5; most other deals end tonight or when stock runs out.

**Is GTA 6 discounted for Cyber Monday?**
No. Watch out for resellers bundling it above retail price.

## What we do not know

- Prices and stock can change hourly; everything above was reported by CNN Underscored, Mashable and 9to5Toys as of November 29–30, 2026.
- UK and EU pricing for these deals was not confirmed; UK shoppers should check local retailers directly, as Cyber Monday promotions vary by region.
- Whether further console discounts will appear before December 5 is unknown — retailers have not announced any.

## Sources

- CNN Underscored (Nov 29, 2026): https://www.cnn.com/cnn-underscored/deals/nintendo-switch-cyber-monday-deals-2026-11-29
- TheTechHacker, citing Mashable and 9to5Toys (Nov 29, 2026): https://thetechhacker.com/2026/11/29/cyber-monday-ps5-switch-2-deals-2026
- GamesRadar PS5 deals live (Nov 29, 2026): https://www.gamesradar.com/live/news/the-best-cyber-monday-ps5-deals-live-2026
- TechRadar Switch deals live (Nov 29, 2026): https://www.techradar.com/live/news/nintendo-switch-cyber-monday-2026-nov-29""",
    },
    {
        "slug": "gta-6-album-first-game-soundtrack-billboard-200-no-1",
        "title": "GTA 6 Soundtrack Makes History as First Game Album to Top Billboard 200",
        "category": "Entertainment",
        "meta_description": (
            "GTA VI: The Album debuts at No. 1 on the Billboard 200 — the first video game soundtrack ever to top the chart. Here are the numbers behind the record."
        ),
        "summary": (
            "• Grand Theft Auto VI: The Album debuted at No. 1 on the Billboard 200 dated December 5, earning 165,000 equivalent album units — the first video game soundtrack ever to top the chart.\n"
            "• First-week totals included 85,000 album sales (with 57,000 vinyl copies across 11 variants) and 80.79 million on-demand official streams.\n"
            "• Released November 20 by Atlantic Records and Rockstar Games, the album features unreleased tracks from Lana Del Rey, Dua Lipa, Future, Travis Scott, SZA and Morgan Wallen."
        ),
        "image_url": "https://theglobalpulseai.com/articles/gta6-album-billboard.png",
        "content": """Grand Theft Auto VI: The Album has debuted at No. 1 on the Billboard 200, becoming the first video game soundtrack in history to top the chart — and the first to even reach the top 20. Billboard revealed the chart, dated December 5, on Sunday, November 29, based on data from Luminate for the week ending November 26.

## How many copies did the GTA 6 soundtrack sell?

The album earned 165,000 equivalent album units in the United States in its opening week. The breakdown, according to Billboard and Luminate:

* 85,000 album sales
* 78,000 streaming equivalent units — equal to 80.79 million on-demand official streams
* 2,000 track equivalent units

Of the 85,000 sales, 57,000 were vinyl copies sold across 11 variants — the largest vinyl sales week for a multi-artist soundtrack since Luminate began tracking sales electronically in 1991.

The album also debuted at No. 1 on Billboard's Top Album Sales chart and Top Streaming Albums chart.

## What records did GTA VI: The Album break?

* First video game soundtrack to reach No. 1 on the Billboard 200. No game soundtrack had previously reached even the top 20.
* Largest opening week by units, album sales and streams for any video game soundtrack on record.
* Biggest week by units for a multi-artist soundtrack since A Star Is Born debuted with 231,000 units in October 2018.
* First soundtrack of any kind to top the Billboard 200 in over a year, since KPop Demon Hunters in October 2025.

## Who is on the GTA 6 soundtrack?

The soundtrack features previously unreleased music from major artists including Lana Del Rey, Dua Lipa, Future, Travis Scott, SZA and Morgan Wallen. The album was released on November 20 by Atlantic Records and Rockstar Games. The standard edition contains 34 tracks. A deluxe edition followed on November 23 with 23 additional songs, and an exclusive iTunes version combined all 57 tracks with four more.

## Chart context

Olivia Rodrigo's former chart-topper You Seem Pretty Sad for a Girl So in Love held at No. 2 with 64,000 equivalent album units, up 4 percent. The [GTA 6](/news/cyber-monday-gaming-deals-2026-ps5-switch-2) album beat it by more than 100,000 units.

## FAQs

**Did the GTA 6 soundtrack go No. 1 on Billboard?**
Yes. Grand Theft Auto VI: The Album debuted at No. 1 on the Billboard 200 dated December 5, 2026, with 165,000 equivalent album units.

**Has a video game soundtrack ever topped the Billboard 200 before?**
No. GTA VI: The Album is the first, and no game soundtrack had previously reached even the top 20.

**How many streams does the GTA 6 album have?**
The album logged 80.79 million on-demand official streams of its tracks in its first week, worth 78,000 streaming equivalent units.

**When was GTA VI: The Album released?**
November 20, 2026, alongside the [game's launch](/news/gta-6-physical-copy-uk-code-in-box-no-disc-your-rights), via Atlantic Records and Rockstar Games. A deluxe edition followed on November 23.

**Who sings on the GTA 6 soundtrack?**
The album features previously unreleased music from artists including Lana Del Rey, Dua Lipa, Future, Travis Scott, SZA and Morgan Wallen.

## What we do not know

- How long the album will hold No. 1 — next week's chart has not been released and streaming momentum is unpredictable.
- Whether Rockstar or Atlantic will release additional soundtrack volumes; neither has announced any.
- Exact international chart positions outside the US were not confirmed at the time of writing.
- Full per-artist tracklist contributions (which songs belong to which artist on the 57-track versions) have not been fully detailed by the labels.

## Sources

- Billboard (Nov 29, 2026): https://www.billboard.com/music/chart-beat/gta-6-album-first-game-soundtrack-number-one-billboard-200-1236390682
- Music Business Worldwide (Nov 30, 2026): https://www.musicbusinessworldwide.com/gta-vi-album-becomes-the-first-video-game-soundtrack-to-top-the-billboard-200-with-57000-vinyl-sales-in-week-one/
- Arise News (Nov 30, 2026): https://www.arise.tv/gta-vi-the-album-becomes-first-video-game-soundtrack-to-top-billboard-200/""",
    },
    {
        "slug": "claude-ship-anthropic-pull-request-review-approvals-explained",
        "title": "Claude Ship: What It Is, Who Gets It and What It Costs",
        "category": "AI & Tech",
        "meta_description": (
            "Anthropic launched Claude Ship in beta on 23 November 2026, letting Claude review pull requests, fix them and approve changes that team policy allows."
        ),
        "summary": (
            "• Anthropic launched Claude Ship in beta on 23 November 2026, letting Claude review pull requests, fix them and approve changes that team policy allows.\n"
            "• It is available for GitHub repositories on Claude Team and Enterprise plans, with usage billed by tokens, and some security setups are excluded.\n"
            "• Gartner's analyst warns that AI models are unsuitable as the sole quality gate, and Anthropic advises starting in observation-only mode."
        ),
        "image_url": "https://theglobalpulseai.com/articles/claude-ship-explained.png",
        "content": """Claude Ship is Anthropic's new beta service for software teams that want AI agents to help move code from a finished change to a merged pull request. It was announced on 23 November 2026. This guide explains what it does, who can use it, how it is billed and what the evidence says so far. Details come from the sources named below and may change as the beta develops.

## What Claude Ship is

According to InfoWorld, Claude Ship lets teams delegate code approval to AI agents within limits set by each repository's policies. It has three parts:

| Part | Status | What it does |
|---|---|---|
| Code Review | Generally available | Checks a pull request and posts findings. Each repository can use Quick, Standard or Deep review levels. |
| PR Steward | Beta | Works on failing checks, merge conflicts and review feedback. It is designed not to approve or merge. |
| Claude Approvals | Beta | Applies an approval policy the team writes as a file in the repository, approving routine changes and sending sensitive ones to a human. |

TestingCatalog adds that PR Steward comments after each push to describe what it changed and how to undo it. Developers can steer it with an @claude comment or stop it with @claude stop.

## How developers use it

Developers can run the /ship command in Claude Code once a change is ready. According to InfoWorld, Claude then opens the pull request and works toward merge readiness. TestingCatalog reports the command is rolling out in the Claude Code command line and the desktop app, and that it counts as regular Claude Code usage.

Teams can also enable Claude Ship for a whole repository. Existing branch protection rules and permissions still decide whether a change can be merged.

## Who can use it

- **Plans:** Claude Team and Enterprise, according to Verdict and TestingCatalog.
- **Code hosting:** GitHub repositories only, according to InfoWorld.
- **Not available** to organisations that use Zero Data Retention, the HIPAA configuration or customer-managed encryption keys.

## What it costs

- Code Review and PR Steward are billed by tokens, and administrators can set spending limits, according to InfoWorld.
- Claude Approvals has no fixed charge, but its natural-language classifiers use tokens. InfoWorld says reviews that feed approval policies are billed even in observation mode.
- Verdict reports that eligible Enterprise organisations can claim at least $10,000 in Claude Ship credits by 15 January 2027, and must use them within 30 days of claiming.

## Anthropic's own results

Anthropic says pull requests merged by its Claude Code team more than doubled from June to September. A second figure, a fall of more than 40%, is described differently by two outlets. InfoWorld calls it the share of pull requests merged later, while TestingCatalog calls it the share of reverted changes. Both note that Anthropic did not say how much of the gain came from Claude Ship alone.

## What analysts say

InfoWorld quotes three analysts:

- **Nitish Tyagi, Gartner:** "AI models are inherently non-deterministic, which makes them unsuitable as the sole quality gate." He called Claude Ship an evolution of existing AI code review rather than a breakthrough.
- **Deepika Giri, IDC:** GitHub and GitLab have an advantage because their AI tools integrate more closely with their own platforms.
- **Lian Jye Su, Omdia:** The Claude Code integration may appeal to enterprises that already use Anthropic's coding tools.

## Before you try it

- **Start in observation-only mode.** Anthropic recommends this before requiring the agent's approval for merges.
- **Keep sensitive changes with humans.** The policy file lets you decide which changes need a person.
- **Set a spending limit.** Costs vary with pull request size and number, review level and PR Steward workload, according to Verdict.

## What we do not know

- How much of Anthropic's reported improvement comes from Claude Ship.
- What the 40% figure measures, because outlets describe it differently.
- When the beta will reach other plans or code hosts. The sources checked do not say.
- Pricing beyond token billing, which the sources do not detail.

This article is for information only. GlobalPulse AI has no commercial relationship with Anthropic.

Sources: InfoWorld, "Anthropic launches Claude Ship, extending AI-assisted development to pull request approvals" (24 November 2026); 9to5Mac, "Anthropic launches new Claude Ship feature for builders" (23 November 2026); TestingCatalog, "Anthropic launches Claude Ship to review and approve PRs"; Verdict, "Anthropic launches Claude Ship beta to support developer workflows" (25 November 2026).""",
    },
    {
        "slug": "mlb-lockout-2026-explained-salary-cap-what-fans-need-to-know",
        "title": "MLB Lockout Explained: What Fans Need to Know for 2027",
        "category": "Sports",
        "meta_description": (
            "MLB owners locked out the players at 12:01 am ET on 2 December 2026 after salary cap talks failed, the league's 10th work stoppage in its history."
        ),
        "summary": (
            "• MLB owners locked out the players at 12:01 am ET on 2 December 2026 after salary cap talks failed, the league's 10th work stoppage in its history.\n"
            "• Owners want a salary cap and floor with a 50% revenue share, while the players' union opposes any cap and wants changes to luxury tax and pay for young players.\n"
            "• No trades or free agent signings can happen during a lockout, and Opening Day is scheduled for 24 March 2027, with spring training due to start in February."
        ),
        "image_url": "https://theglobalpulseai.com/articles/mlb-lockout-2026-explained.png",
        "content": """Major League Baseball owners locked out the players at 12:01 am ET on 2 December 2026, after the collective bargaining agreement expired at 11:59 pm ET on 1 December. CBS Sports calls it the 10th work stoppage in MLB history. This guide explains what a lockout is, what the two sides want, what stops now and what it could mean for the 2027 season. All figures come from the sources named below.

## What a lockout is

A lockout is not a strike. Yahoo Sports (via the New York Post) explains that owners are shutting players out, rather than players refusing to work. Commissioner Rob Manfred announced it just after 7 pm ET on Tuesday, according to CBS Sports.

## What the two sides want

| | Owners | Players' union (MLBPA) |
|---|---|---|
| Salary cap | Want a cap and a floor | Oppose any cap |
| Proposed range | $258.2 million ceiling and $180.2 million floor, possibly from 2028 (reported) | Not applicable |
| Revenue | 50-50 split of defined baseball revenue | Want changes to the luxury tax |
| Pay | $1 million minimum salary, a 30% larger Pre-Arbitration Bonus Pool | Want higher minimums and better pay for younger players |

CBS Sports also lists the end of the Qualifying Offer system among the owners' proposals. Yahoo Sports says other issues include how quickly players reach free agency, a possible shorter season and changes to how international prospects are signed.

## What each side says

- **Rob Manfred, commissioner:** "The owners want a deal with a salary cap and floor." According to Yahoo Sports, he said a majority of fans want a cap and floor, "and on that, we will not compromise."
- **Bruce Meyer, MLBPA interim executive director:** "To date, the league's proposals are totally unserious and completely contingent on remaking the game," as quoted by Deseret News.

## The numbers behind the dispute

- MLB reported about $12.9 billion in revenue for 2026, according to Deseret News.
- Deseret News cites Spotrac figures of about $433.1 million for the Dodgers' luxury-tax payroll and about $84.4 million for the Marlins, a gap of $348.7 million.
- CBS Sports cites a different measure, a $451 million spending gap between the highest- and lowest-spending clubs. The two figures use different measures, so they are not directly comparable.
- Under the league's proposal, eight teams would have to spend less and 12 would have to spend more, according to CBS Sports. Yahoo Sports says eight teams were above the proposed cap and 12 below the floor in 2026.
- The two sides have met 24 times since talks began in May, according to Deseret News.

## What stops now

CBS Sports reports that no major-league transactions, including free agent signings and trades, can happen until the lockout ends. Players are locked out of team facilities and lose access to coaches, trainers and team doctors, and teams cannot contact them.

## What it could mean for 2027

- **Spring training** is due to begin in February, and Opening Day is scheduled for 24 March 2027, according to Deseret News.
- **The last lockout** ran from 2 December 2021 to 10 March 2022, which is 99 days. The 2022 season was still played, with a slight delay, according to Yahoo Sports.
- **A normal spring training** seems highly unlikely, Yahoo Sports says. Its best case resembles 2022, with a deal in March and a delayed Opening Day.
- **Missing games:** Yahoo Sports says a settlement is likely needed by early-to-mid March to avoid lost games. CBS Sports says the 2027 regular season is at risk if the dispute drags on, but calls that the worst case and unlikely.

## What we do not know

- How long the lockout will last.
- Whether the 24 March 2027 Opening Day will hold.
- The exact terms of the owners' offer. The $258.2 million ceiling and $180.2 million floor are reported figures, not an official document we saw.
- What the union will propose in response. Its statements quoted so far reject a cap but give no counter-offer.
- How the lockout affects players' pay, health cover and minor leaguers. The articles we read do not cover it.

This article is for information only and is not betting or financial advice.

Sources: CBS Sports, Dayn Perry, "MLB to lock out players amid owners' push for salary cap: Inside the 10th work stoppage in league history" (1 December 2026); Deseret News, "MLB lockout looms over owners' demand for a salary cap" (1 December 2026); Yahoo Sports via the New York Post, Greg Joyce, "Answering the biggest MLB lockout questions with sport about to come to a halt" (1 December 2026).""",
    },
    {
        "slug": "nsa-post-quantum-encryption-warning-bitcoin-two-year-low-explained",
        "title": "NSA Encryption Warning: What It Means and Why Bitcoin Fell",
        "category": "AI & Tech",
        "meta_description": (
            "The NSA urged owners of US national security systems on 2 December 2026 to speed up post-quantum encryption, and Bitcoin hit a two-year low a day later."
        ),
        "summary": (
            "• The NSA urged owners of US national security systems on 2 December 2026 to speed up post-quantum encryption, and Bitcoin hit a two-year low a day later.\n"
            "• Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed the guidance, while a joint US statement said there is no immediate and widespread threat.\n"
            "• The specific AI discoveries behind the warning have not been published, so the risk to everyday banking and websites is still unclear."
        ),
        "image_url": "https://theglobalpulseai.com/articles/post-quantum-nsa-warning.png",
        "content": """On 2 December 2026 the US National Security Agency (NSA) told owners and vendors of national security systems to "immediately accelerate" their move to post-quantum cryptography. Eight big technology companies backed the guidance, and on 3 December Bitcoin fell to its lowest level in more than two years. This guide explains what was said, what was not, and what it could mean for ordinary users. All figures come from the sources named below.

## What happened, in order

- **Monday 30 November:** Anthropic published research on a theoretical attack on the mathematics behind two post-quantum standards. Anthropic said the results do not have practical, real-world consequences for current systems, according to Yahoo Finance. GitGuardian says four academic papers were published on lattice-based algorithms.
- **Wednesday 2 December:** The NSA said unnamed "frontier AI companies" had reported findings that affect the security of some cryptographic systems in use today. It called these findings, together with long-standing quantum computing concerns, a significant threat to some systems that protect sensitive information.
- **Wednesday night:** Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed guidance urging organisations to adopt the NIST post-quantum standards as soon as possible, according to Yahoo Finance. Reuters (via the Korea Times) also notes that Elon Musk said SpaceX was left off a version of the list by mistake.
- **Thursday 3 December:** Bitcoin fell to its lowest level in more than two years.

## Two statements that do not match

The NSA also released a joint statement with the White House Office of the National Cyber Director and CISA. It says recent advances do not present an immediate and widespread threat to that cryptography. Reuters, quoted by the Korea Times, says it could not reconcile the two statements.

## What the markets did

| Market | Move | Source |
|---|---|---|
| Bitcoin | About $51,600, down roughly 12% in 24 hours | Yahoo Finance |
| Ether | Down about 7%, to around $1,545 | Yahoo Finance |
| Leveraged crypto bets | More than $1 billion liquidated in four hours (CoinGlass) | Yahoo Finance |
| Cloudflare | Up about 7% | Yahoo Finance |
| CrowdStrike and Palo Alto Networks | Up more than 13% in early New York trading | Reuters via Korea Times |
| IonQ and D-Wave Quantum | Up more than 15% and 11% | Reuters via Korea Times |

Yahoo Finance adds that Bitcoin had its worst month since June 2022 in November, and that traders were also betting on a US interest rate hike in December. So the encryption news was not the only pressure on prices.

## Why the details matter

GitGuardian points out that the Anthropic papers describe attacks that would need a quantum computer far larger than any that exists. It calls them "galactic" in scale. The NSA advisory, by contrast, appears to refer to classical cryptanalysis, which would not need a quantum computer. GitGuardian says no official source confirms a link between the two. It also notes that some cryptographers read the advisory's choice of algorithms as a hint about elliptic curve security, but this is unconfirmed.

Cloudflare chief executive Matthew Prince said people should assume "anything that uses RSA or Elliptic Curve cryptography" is affected, and said "this is no longer a drill". He also said no such attack has been publicly disclosed.

## What it could mean for you

- **Banking and websites:** RSA and elliptic curve cryptography help protect online banking and card payments, according to Yahoo Finance. Britain's CTO Ollie Whitehouse, said about 70% of UK internet traffic is already post-quantum protected and that people should not worry about their bank accounts, as reported by Reuters via the Korea Times.
- **Adoption so far:** Cloudflare Radar shows about 72% of HTTPS traffic using post-quantum encryption and about 30% of web servers ready, according to GitGuardian. GitGuardian found only about 1% of private keys it observed in November 2026 were post-quantum.
- **Crypto:** Yahoo Finance says stablecoins, tokenised assets, listed crypto companies and Bitcoin ETFs are exposed through the blockchains they rely on. Whale Alert reported that at least four wallets untouched for about 17 years moved 50 bitcoins to newer address formats. That does not show an attack took place.
- **Deadlines:** The EU roadmap recommends moving high-risk systems to post-quantum cryptography by the end of 2030, and Britain's cyber agency advises finishing early migration by January 2031.

## What organisations are told to do

GitGuardian suggests keeping an inventory of where cryptography is used, building the ability to switch algorithms quickly and preparing migration plans. It says existing plans to adopt the NIST lattice-based standards can continue, and that fixing leaked private keys and weak certificates may be a higher priority for many teams.

## What we do not know

- What the AI discoveries are. None had been published at the time of the sources we read.
- Whether the NSA warning is about classical attacks, quantum attacks or both.
- Whether any practical attack exists. Anthropic and outside cryptographers say its own results have little practical impact.
- How much of the Bitcoin fall was caused by this news, and how much by interest rate bets and a weak November.
- Whether the old wallet movements were routine upgrades or something else.

This article is for information only and is not financial, investment or security advice.

Sources: Yahoo Finance, "Bitcoin plunges to two-year low after NSA warns AI discoveries threaten cryptography" (3 December 2026); Reuters via The Korea Times, "Big Tech sounds encryption alarm as AI fuels cryptosecurity fears" (4 December 2026); GitGuardian blog, "Post-Quantum Cryptography After Anthropic and the NSA" (3 December 2026); Anadolu Agency, "Morning Briefing: Dec. 4, 2026" (4 December 2026).""",
    },
    {
        "slug": "openai-retires-gpt-5-o3-api-models-dec-11",
        "title": "OpenAI Shuts Off GPT-5 and o3 in Its API Today",
        "category": "AI & Tech",
        "meta_description": (
            "OpenAI removes six GPT-5 and o3 models from its API on Dec 11, 2026. Here is what breaks, the listed replacements, and the Dec 15 fine-tuning cutoff."
        ),
        "summary": (
            "• OpenAI is removing six model families from its API on December 11, 2026: GPT-5, GPT-5 mini, GPT-5 nano, GPT-5 Pro, o3 and o3-pro, along with fine-tuned versions built on them.\n"
            "• OpenAI's deprecations table lists gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna as replacements, though outside write-ups differ on some mappings and short alias behavior.\n"
            "• OpenAI will also stop accepting new self-serve fine-tuning jobs on December 15, 2026, earlier than the previous January 6, 2027 cutoff."
        ),
        "image_url": "https://theglobalpulseai.com/articles/openai-retires-gpt-5-o3-api-models-dec-11.png",
        "content": """Today, December 11, 2026, OpenAI is removing six model families from its API: GPT-5, GPT-5 mini, GPT-5 nano, GPT-5 Pro, o3 and o3-pro. Developers who still send requests to these models should expect them to stop working. This affects the API that apps and websites use. It is not a story about the ChatGPT app.

The date is not a surprise. OpenAI first told developers on June 11, 2026, exactly six months earlier. But with a shutdown happening today, plenty of teams are only now finding out which parts of their code still point at the old models.

## What is being removed

OpenAI's official deprecations page lists six rows with a shutdown date of December 11, 2026. Each row covers both the short model name and the dated snapshot:

| Model removed | Replacement OpenAI recommends |
|---|---|
| gpt-5 (gpt-5-2025-08-07) | gpt-6.2-sol |
| gpt-5-mini (gpt-5-mini-2025-08-07) | gpt-6.1-terra |
| gpt-5-nano (gpt-5-nano-2025-08-07) | gpt-6-luna |
| gpt-5-pro (gpt-5-pro-2025-10-06) | gpt-6.2-sol, with `reasoning.mode: pro` in the Responses API |
| o3 (o3-2025-04-16) | gpt-6.2-sol |
| o3-pro (o3-pro-2025-06-10) | gpt-6.2-sol, with `reasoning.mode: pro` in the Responses API |

The page also says fine-tuned versions of these models follow the same shutdown schedule as the base model they were built on. If a company trained a custom version on top of GPT-5 or o3, that custom version goes away on the same day.

## A second deadline: fine-tuning

Four days later there is another date to watch. The same page says that on December 15, 2026, OpenAI will stop accepting new self-serve fine-tuning jobs. It describes this as earlier than the previous cutoff of January 6, 2027. This is a separate change from the model shutdowns, but it matters for any team that planned to train a replacement model over the next few weeks.

## What this means for developers

The practical risk is simple. A program that asks for a removed model by name will get an error instead of an answer. For a small project this can mean a broken feature. For a business, it can mean a chatbot, a support tool or an automated report that quietly stops.

A few steps most developers will want to take, based on the migration advice published by outside consultants and the structure of the official table:

- Search code, settings files and scheduled jobs for the old model names, both the short names and the dated ones.
- Switch to the replacement listed in the table, then test the outputs on your own tasks. A newer model can respond with a different tone, length or format, which can break code that expects a certain shape of answer.
- Check cost and speed after the switch, not only quality.
- Keep the model name in one setting rather than scattered across the code, so the next change takes minutes.

This notice covers the API only. We did not review any changes to the ChatGPT app.

## What we do not know

Several details are not clear from the sources we read:

- **The replacement names are disputed.** One consulting firm's write-up, from Private DevOps, lists different replacements (such as gpt-5.5 and gpt-5.5-pro). OpenAI's own page lists the gpt-6.x names shown above. We followed OpenAI's page, but the mapping can change, so check it before you switch.
- **What happens to the short names is not settled.** OpenAI's page lists the short names (for example gpt-5) alongside the dated ones. One roundup says the short aliases are removed too. Another outside write-up says some aliases keep working but point to newer models. We could not confirm which is true for each name, so test a real request rather than assume.
- **Price and performance of the replacements.** The sources we read do not compare the cost or quality of the old and new models for specific jobs.
- **Other platforms.** The same article from Private DevOps says Azure OpenAI follows a separate retirement schedule. We did not review Azure's own pages.

## Why it matters

AI companies release new models quickly, and the old ones do not stay around for long. Six months of notice is a normal window, but a deadline like this shows how much of the AI software people use is built on something that can be switched off. Teams that keep their model choice easy to change will have a calmer day than teams that hard-coded it.

## Sources

- [OpenAI API deprecations page](https://developers.openai.com/api/docs/deprecations)
- [Private DevOps: OpenAI retires GPT-5 and o3 snapshots](https://privatedevops.com/news/openai-retires-gpt-5-o3-snapshots-december-2026)
- [FourWeekMBA: OpenAI shuts off GPT-5, o3 and 4 other API models on Dec. 11](https://fourweekmba.com/ai-openai-shuts-off-gpt-5-o3-and-4-other-api-models-on-dec-11/)
- [AI Tools Recap: AI News, 11 December 2026](https://aitoolsrecap.com/Blog/ai-news-december-11-2026)""",
    },
    {
        "slug": "public-domain-day-2027-what-enters-january-1",
        "title": "Public Domain 2027: Dracula, Frankenstein and More",
        "category": "Entertainment",
        "meta_description": (
            "Dracula, Frankenstein, Nancy Drew books and As Time Goes By enter the US public domain on 1 January 2027. See what you can use and what stays protected."
        ),
        "summary": (
            "• Works from 1931 and sound recordings from 1926 become free to use in the United States on 1 January 2027.\n"
            "• The list includes the films Dracula, Frankenstein and City Lights, plus Pluto and Babar.\n"
            "• Only the original versions are free, and other countries follow different rules."
        ),
        "image_url": "https://theglobalpulseai.com/articles/public-domain-2027.png",
        "content": """On 1 January 2027, a new batch of books, films, songs and artworks enters the public domain in the United States. That means anyone there can copy, share and adapt them without asking permission or paying a copyright fee. The new arrivals are works from 1931 and sound recordings from 1926, according to [Duke University's Center for the Study of the Public Domain](https://cspd.law.duke.edu/publicdomainday/2027).

Films

The best known names are horror classics: Dracula with Bela Lugosi and Frankenstein with Boris Karloff. The novels behind them were already free. What is new is the material the 1931 films added.

Also on the list:

City Lights, starring Charlie Chaplin
Fritz Lang's M
The Public Enemy
Dr. Jekyll and Mr. Hyde
Monkey Business, with the Marx Brothers
A dozen Mickey Mouse shorts, including The Moose Hunt, where the dog is first called Pluto

Books and characters

The Good Earth by Pearl S. Buck
The Waves by Virginia Woolf
Sanctuary by William Faulkner
The Glass Key by Dashiell Hammett
The Sittaford Mystery by Agatha Christie
The Joy of Cooking, first edition
Two Nancy Drew books: The Secret at Shadow Ranch and The Secret of Red Gate Farm
Histoire de Babar, which introduced Babar the elephant
The literary version of The Shadow also joins them.

Music and art

Songs include As Time Goes By, All of Me, Mood Indigo, Minnie the Moocher and Goodnight, Sweetheart.

Among the artworks is Salvador Dalí's The Persistence of Memory, the painting with the melting clocks.

What you still cannot use

This is where people can get into trouble.

You can use (in the US)

Still protected or restricted

The original 1931 Frankenstein film
New material in later sequels and remakes
The words and music of a 1931 song
Later recordings of that song
The 1931 version of a book
New translations and added material
An early version of a character
Later additions, and possibly trademarks

Songs need extra care. The composition and the recording have separate copyrights. You could record your own version of As Time Goes By, but that does not make someone else's recording of it free.

Donald Duck fans will have to wait. The familiar Donald does not enter until 2030, according to the Duke center.

Outside the United States

These dates apply to US law. Other countries count differently. The Duke center notes that The Sittaford Mystery stays under copyright in some places until 2047. If you publish or sell to readers outside the US, check the law where they are.

Before you use a work

Confirm that the version in front of you is the 1931 original.
Check whether the name or character is also protected by a trademark.
Check the rules in the countries where you will distribute it.
For anything commercial, ask a lawyer.

What we do not know yet

Which studios, publishers or independent creators will release new versions of these works.
How rights holders will respond where trademarks or later material are involved.

Sources

[Duke Center for the Study of the Public Domain: Public Domain Day 2027](https://cspd.law.duke.edu/publicdomainday/2027)
[Duke Center: US copyright terms and public domain chart](https://cspd.law.duke.edu/publicdomainday/chart/)""",
    },
]


def publish_or_update_article(db, item: Dict[str, Any], dry_run: bool = False) -> Dict[str, Any]:
    slug = item["slug"]
    title = item["title"]
    category = item["category"]
    meta_desc = item["meta_description"]
    summary = item["summary"]
    content = item["content"]
    image_url = item.get("image_url")

    existing = db.query(Article).filter(Article.slug == slug).first()

    if existing:
        action = "updated"
        article_id = existing.id
        if not dry_run:
            existing.title = title
            existing.category = category
            existing.content = content
            existing.summary = summary
            if image_url is not None:
                existing.image_url = image_url
            existing.status = ArticleStatus.PUBLISHED.value
            existing.is_noindex = False
            if hasattr(existing, "meta_description"):
                setattr(existing, "meta_description", meta_desc)
            if hasattr(existing, "updated_at"):
                setattr(existing, "updated_at", datetime.now(timezone.utc))
            db.commit()
            db.refresh(existing)
    else:
        action = "created"
        article_id = None
        if not dry_run:
            kwargs = {
                "title": title,
                "slug": slug,
                "category": category,
                "summary": summary,
                "content": content,
                "author_name": "GlobalPulse AI Desk",
                "source_name": "GlobalPulse AI Desk",
                "source_url": None,
                "image_url": image_url,
                "status": ArticleStatus.PUBLISHED.value,
                "is_noindex": False,
                "published_at": datetime.now(timezone.utc),
                "views": 0,
            }
            if hasattr(Article, "meta_description"):
                kwargs["meta_description"] = meta_desc
            if hasattr(Article, "video_status"):
                kwargs["video_status"] = "IDLE"

            new_art = Article(**kwargs)
            db.add(new_art)
            db.commit()
            db.refresh(new_art)
            article_id = new_art.id

    # Call IndexNow if applied
    if not dry_run:
        try:
            notify_search_engines_new_article(slug)
        except Exception as e:
            print(f"[IndexNow Warning] Could not notify search engines for {slug}: {e}")

    return {
        "slug": slug,
        "action": action,
        "article_id": article_id,
        "url": f"https://theglobalpulseai.com/news/{slug}",
        "title": title,
        "category": category,
        "word_count": len(content.split()),
        "image_url": image_url,
    }


def main():
    parser = argparse.ArgumentParser(description="Publish or update manual articles")
    parser.add_argument(
        "--apply",
        dest="dry_run",
        action="store_false",
        help="Apply changes to DB and notify IndexNow",
    )
    parser.add_argument(
        "--dry-run",
        dest="dry_run",
        action="store_true",
        default=True,
        help="Validate without modifying database or pinging IndexNow (default)",
    )
    parser.add_argument(
        "--slug",
        dest="slug",
        type=str,
        default=None,
        help="Target only one specific slug from predefined list",
    )
    args = parser.parse_args()

    mode = "DRY-RUN" if args.dry_run else "APPLY (LIVE DB)"
    print("=" * 65)
    print(f"  GLOBALPULSE AI - MANUAL ARTICLE PUBLISHER [{mode}]")
    print("=" * 65)

    db = SessionLocal()
    try:
        targets = MANUAL_ARTICLES
        if args.slug:
            targets = [a for a in MANUAL_ARTICLES if a["slug"] == args.slug]
            if not targets:
                print(f"[Error] Slug '{args.slug}' not found in predefined articles.")
                sys.exit(1)

        results = []
        for item in targets:
            res = publish_or_update_article(db, item, dry_run=args.dry_run)
            results.append(res)
            print(f"\n[{res['action'].upper()}] {res['slug']}")
            print(f"  Title     : {res['title']}")
            print(f"  Category  : {res['category']}")
            print(f"  Word Count: {res['word_count']}")
            print(f"  Image URL : {res.get('image_url')}")
            print(f"  URL       : {res['url']}")

        print("\n" + "=" * 65)
        print("SUMMARY:")
        for r in results:
            print(f"{r['url']} -> {r['action']}")
        print("=" * 65)

    finally:
        db.close()


if __name__ == "__main__":
    main()
