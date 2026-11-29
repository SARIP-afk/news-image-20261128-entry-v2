# AUDIT — news-image-20261128 v2 (29 Nov 2026, re-audit from zero)

Re-verified every v1 story against live reporting (browser search,
29 Nov 2026) and verified every new story before inclusion. Nothing was
copied unchecked from v1's FACTS.md.

## Tally
- Total stories: **72** (3 heroes + 66 tiles + 3 footer) vs v1's 60.
- Verified: **72 / 72**.
- Cannot verify / dropped: **0 remaining in the image** (all failures
  below were dropped or reworded, not kept).
- Corrections to v1: **8 tile rewords + 2 hero detail updates + 2 footer
  replacements + 5 tile drops = 17 changes**.

## v1 stories kept as-is (41 tiles)
US disables ship; Iran to Iraq; 8 nations PA vote; MSF Gaza; Riyadh
missile; school blast Afghanistan; Pakistan backs Saudi; Lebanon UN
troops; India inflation; Meituan Q3; Lyon dropped; Zelenskyy; Spain
votes; France protests; Albania clashes; migrant boat 14 dead; de Cos
ECB; Russia 162 drones; Kyiv grain truce; Moscow 1,246 drones; Italy
warns Kyiv; UK migration; Black Friday AI; online $13.1B; S&P +1.6%;
Anthropic +11%; Bitcoin below $60k; bank failure; FDIC $1.83B; Puerto
Rico protest; LA schools Google AI; Quebec ban; Supreme Court gun
bans; pilot seaplane; Steelers 27-5; Utah 52-28; Kenya cult chief;
Malinin; Shin; Hase/Volodin; USC band. Heroes: Victoria (detail kept).

## v1 stories reworded (8 tiles + 2 hero details)
1. Pakistan building toll "RISES TO 8" -> "TOLL HITS 13" (toll reached
   13 on Sat 28 Nov).
2. Stocks "BEST WEEK IN A YEAR" -> "BEST THANKSGIVING WEEK" (best week
   since April 2025; best Thanksgiving week since 2008).
3. Macy's "PARADE DO-OVER AFTER STORM" -> "100TH PARADE AFTER STORM"
   (100th parade, first-ever weather postponement).
4. NVIDIA "US OKS 580K CHIPS TO CHINA" -> "CONGRESS PROBES NVIDIA CHIP
   SALES" (the approval was disclosed 19-20 Nov; the 28-Nov news is
   Congress scrutinising it).
5. EPA "CLEARS ARMY BLAST SITE" -> "NO LEAD IN AIR AFTER IOWA BLAST"
   ("clears" was too strong; lab results still pending, monitors showed
   zero airborne lead).
6. Air Force "BREACH HIT NO KEY SYSTEMS" -> "HACKERS BREACH AIR FORCE
   CLOUD" (v1's claim was contradicted by the Reuters report).
7. Sheinbaum "US WON'T STRIKE MEXICO" -> "HOPES FOR US TRADE DEAL"
   (the strike line is a standing position; the 28-Nov news is her
   Friday statement hoping for a December trade deal).
8. Israel "HAMAS MEN KILLED IN GAZA" -> "IDF SAYS 10 HAMAS MEN KILLED"
   (v1's tile duplicated the MSF strike tile; reworded to the IDF's
   separate 28-Nov claim of 10 Hamas/PIJ killed).
9. LA quake hero detail "NO DAMAGE REPORTED" -> "BIGGEST QUAKE SINCE
   2014" (damage was reported: LAX ceiling tiles, broken windows,
   collapsed chimney, 40+ aftershocks).
10. Taiwan hero detail "22 CITIES, NUCLEAR VOTE" -> "DPP DOUBLES ITS
    SEATS" (final result: DPP 10 of 22, doubled from 5).

## v1 stories dropped (5 tiles)
1. TSMC "LOSES FAST-TRACK US STATUS" — wrong framing. The real story
   is the 19 Nov BIS rule; TSMC halted some China chip orders. Not a
   28-Nov event in v1's wording.
2. CANADA-US TRADE TALKS — no 28-Nov development found; the only
   reporting was Carney's 14 Nov Manila remarks.
3. "10 KILLED IN UKRAINE IN PAST DAY" — could not verify a matching
   28-Nov toll (the Nizhyn 7-killed report was not confirmed in this
   audit either).
4. PERU COPTER CRASH KILLS 8 — could not verify in this audit.
5. EU "PUTS HYBRID RULE OFF TO 2030" — wrong. The ENVI committee voted
   4 Nov; the plenary vote had not happened by 28 Nov; nothing was put
   off "to 2030" on 28 Nov.

## v1 footer items replaced (2)
- VAR ENERGI BUYS CONOCO ASSETS $4.43B — deal announced Mon 23 Nov,
  not 28 Nov. Replaced by IRAN RIAL HITS RECORD LOW (Reuters, 28 Nov).
- FDA PANEL VOTES DOWN CAPRICOR — the advisory vote was 29 July and
  the FDA rejection was 20 Nov; neither is a 28-Nov event. Replaced by
  THAI CAMBODIA CEASEFIRE HOLDS (27 Nov briefing, in the 28-Nov cycle).

## New stories added (17 tiles + 2 footer)
Ohio State 45-0 Michigan; Auburn 30-23 Alabama; USC 45-10 UCLA;
Man Utd 0-4 Brentford; Real Madrid 1-2 Alaves; Russell Qatar GP pole;
Kabayel keeps WBC crown; Mexico women reach World Cup; Canada women
qualify for World Cup; Zingas/Kolesnik win ice dance; Myanmar strike
kills 30 at school; Honduras bus crash kills 9; Iran used Starlink in
attacks; Greece rescues 41 migrants; Leeds 3-0 Coventry; Burhan vows
to fight on in Sudan; Germany passes record budget. Footer: Iran rial
record low; Thai-Cambodia ceasefire holds.

## Verified but NOT used (spares, all 28 Nov 2026)
Paderborn 8-1 Schalke; Bayern 0-0 Hamburg (Kimmich red card);
Inter 4-0 Genoa; Ipswich 2-2 Aston Villa; Atletico 3-2 Elche;
Athletic Bilbao 4-3 Malaga.

## Date-rule notes (late-27-Nov events in the 28-Nov cycle)
Steelers-Broncos (Fri 27 Nov 15:00 ET), Utah-WVU (Fri 27 Nov evening,
02:00 UTC Sat), bank failure (Fri 27 Nov evening), Meituan earnings
(Fri 27 Nov), MSF Gaza strike (Fri night 27 Nov), US ship disabling
(announced Fri 27 Nov), Pakistan/Saudi pact meeting (Fri 27 Nov),
Quebec ruling (Fri 27 Nov), USC band ban (Fri 27 Nov), Air Force
breach report (Fri 27 Nov), Zelenskyy BBC interview (broadcast Fri
27 Nov), Puerto Rico protest (Fri 27 Nov), LAUSD block (reported Fri
27 Nov), Meloni warning (Thu 26 Nov, covered 28 Nov), UK migration
figures (Thu 26 Nov, in the 28-Nov cycle), Germany budget (Fri 27
Nov), OPEC+ meeting preview (Sun 29 Nov). All are first reported /
dominant in the 28-Nov news cycle, per the bounty day rule.

## Render verification (29 Nov 2026)
- `MAKEFUN_OUTPUT_DIR=out1 python3 main.py` and `out2`: byte-identical,
  sha256 8da6fa6c17ebf22b718df3fcb16dbe76d43dd96236eb6af48339eb48090729fc.
- Valid PNG, 1024x1024, 35,450 bytes (< 1 MiB).
- Layout asserts pass (66 tiles, all headlines <= 3 lines at 13 chars,
  all tags <= 10 chars, hero details fit).
- Visual gate: full-size view clean after a leading fix (hero title
  spacing 21->23, tile spacing 14->15; first render had zero leading
  and lines visually merged). 300px thumbnail: masthead + heroes
  readable, tiles read as dense texture, same as v1 at that size.
- Side-by-side vs v1 verified PNG: v2 has 2 extra tile rows (11 vs 9),
  same type sizes, corrected facts, no truncation/overlap.
