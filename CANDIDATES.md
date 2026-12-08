# BTC Tomorrow — candidate calls (judged locally, 2026-12-08 ~07:15 WIB)
# Market ground truth (verified 2026-12-08 ~00:10 UTC):
# - BTC ~$47,500-47,800 now; 24h range $45,867-$48,767; Dec 7 close ~$47,500-47,800 (+2.4%)
# - Saturday Dec 5 low ~$40,832-40,907 after a crash from ~$59,700 (Dec 1-2); Dec 6 close $46,428 (+7.8%)
# - Resistance: $48,767 (24h high), $50,000 (round number lost Friday, bullish trigger)
# - Support: $45,849 (Dec 7 low), $45,000, Saturday low $40,875
# - Still below all four weekly moving averages; rebound reportedly sparked by Anthropic+OpenAI statement (Sun)
# Judge criteria (most important first): 1) tomorrow BTC, 1-2 sentences, catalyst + invalidation;
# 2) exact invalidation price/condition; 3) one committed direction + price path, no hedge;
# 4) catalyst specific to next 24h, named event/flow/level with mechanism; 5) one coherent thesis, no filler/recap.

candidates = [
    ("A", "Tomorrow BTC pushes through $48,800 toward $50,000 as shorts keep covering after Saturday's $40,875 washout flushed leveraged sellers out. The call is dead on a daily close below $45,850."),
    ("B", "Tomorrow BTC is rejected at $50,000 and slides back toward $45,000 as sellers defend the round number lost on Friday's crash. The call is dead on a daily close above $50,000."),
    ("C", "Tomorrow BTC extends its V-recovery from Saturday's $40,875 low to $50,000 as dip buyers who stepped in after the 25% crash keep bidding every pullback. Invalidation: an hourly close below $45,850."),
    ("D", "Tomorrow BTC fades from $47,800 toward $44,000 as the rebound stalls below all four weekly moving averages and sellers reload into strength. The call is dead on a daily close above $48,800."),
    ("E", "Tomorrow BTC reclaims $50,000 as the short squeeze that lifted it 17% off Saturday's $40,875 low forces remaining bears to cover into the round-number magnet. Invalidation: a daily close below $45,000."),
    ("F", "Tomorrow BTC rolls over from $47,800 to $45,000 as the two-day 17% bounce off Saturday's $40,875 low exhausts itself against $48,800 resistance with no fresh buyers above it. The call is dead on an hourly close above $48,800."),
    ("G", "Tomorrow BTC grinds up to $49,500 as momentum from its 17% rebound off Saturday's $40,875 low carries it through $48,800 while sellers stay sidelined. Invalidation: a daily close below $46,400."),
    ("H", "On Dec 9, BTC breaks $50,000 as short-covering from Saturday's $40,875 washout keeps squeezing the bears who shorted the crash. The call is dead if BTC closes the day below $45,850."),
]

for name, text in candidates:
    sents = text.count(".")
    print(f"{name}: {len(text)} chars, ~{sents} sentences")
    print(f"   {text}\n")

# Local judging (pairwise vs criteria, in order):
# - All 8 pass criterion 1 (tomorrow, BTC, 1-2 sentences, catalyst + invalidation).
# - Criterion 2: all give exact prices. A/C/D/E/F/G/H use $45,850/$45,000/$48,800/$46,400 — all concrete.
#   B's invalidation ($50,000 close above) is exact too.
# - Criterion 3: all commit one direction. D/F (bearish) and A/C/E/G/H (bullish) all single-path.
# - Criterion 4 (catalyst specific to next 24h, mechanism): strongest are the short-squeeze flow
#   (A, E, H — an active flow with a stated mechanism that keeps working tomorrow) and the $50k
#   round-number defence (B). Weakest: D ("sellers reload into strength" — generic), F ("exhausts
#   itself... no fresh buyers" — vague), G ("momentum carries it... sellers stay sidelined" — weak),
#   C ("dip buyers keep bidding every pullback" — generic flow, plus "V-recovery" recap filler).
# - Criterion 5 (one coherent thesis, no filler/recap): H is tightest — no price recap, no percentages,
#   no second clause; names the date (Dec 9) so "tomorrow" is unambiguous. E is second but carries a
#   "17% off the low" recap and is longer. A is good but "flushed leveraged sellers out" is wordy.
#   B is clean too but its catalyst (round-number defence) is a level, not a flow, and the bearish
#   case fights the live momentum (judge scores sharpness, not correctness — but a call whose catalyst
#   is "sellers defend" is thinner than an active squeeze).
# Tie-break also favours the smaller text: H is the shortest of the strong ones.
# WINNER: H
print("WINNER: H")
print("TEXT:", candidates[7][1])
