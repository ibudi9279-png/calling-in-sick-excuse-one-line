# Build log

Competition: One Line: The Funniest Excuse for Calling in Sick
(`u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82`), $2, free.
Gate from kit competition.yaml/RULES.txt: `/output/entry.txt` UTF-8 text of
1 to 160 characters, not only white space; judge brief asks for a single
one-line excuse for calling in sick that lands hardest.

## Candidates drafted (~10)

Stock field premises discarded first (immune system unionising/striking,
smartwatch crash alert, Roomba hostage, cat filing the sick note, soul
saw the inbox, thermometer filed for overtime) — thousands of entries
already use them.

1. Steam sinuses over the rice cooker, work trousers dropped in, neighbour
   pays to watch the salad-tong rescue.
2. Microwaved phone in dressing-gown pocket, landlord offered £40 for his
   spare, refuses: "Keep the fever, love."
3. Slept in the bath to break the fever, woke pruned and locked in, sister
   charging £15/hour to pass soup through the window.
4. Work shoes in the freezer; Mum thaws one, wears it to Tesco, wants £30
   for the other.
5. Sweat it out in three jumpers, got stuck, flatmate auctioning rescue
   photos to the group chat at £5 each.
6. Steamed head over a kettle, eyebrows curled, Dad offers £25 for a
   video call to the boss like this.
7. Vicks on toast by mistake, ate half, wife hides the car keys until the
   menthol breathing stops.
8. Fever says the washing machine hums my name; brother paid £20 to
   unplug it, unplugs the fridge instead.
9. Frozen peas on head thaw into the pillow; landlord thinks it is a
   £40-a-month indoor allotment.
10. Meat thermometer beeps "medium rare"; Mum charges £10 for silence.

## Selection

Lessons applied: own domestic shame (wrong thermometer, not someone
else's fault) + cost/negotiation (£10 for silence) + witness reacts
(Mum) + one rare detail ("medium rare") instead of three generic ones.
Candidate 10 chosen; 3 and 5 were runners-up but their scenes need more
setup to read in three seconds.

Revision after the first test (131 chars, gate passed): the close
"charging me £10 to tell no one" was flat, so it became Mum wanting
£10 not to send the photo to the family group chat — a second social
consequence, witness reacting, spending the budget to 154 of 160
characters. Re-tested after the revision.

## Tests

- Two local runs to separate temp output dirs with
  `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`: byte-identical.
- Gate check: single line, character count within 1–160, no trailing
  newline.
- Negative test: the guard rejects blank, multi-line, and over-160
  lines with exit 1.
