# Tournament — Self-Incriminating Bug Lines: The Long Comedy Jam

Bounty: `u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b`
Gate: `/output/entry.txt` is UTF-8 text of 1–200 characters, not only
whitespace. Despite the "Long Comedy Jam" title, the rules ask for the
same craft as the short jam — one subject line, sharp, read in one
breath; "long" is the open window and the reward, not the line.

Judge criteria, in the published order (first difference decides unless a
later one differs by much more):

1. On-subject: a bug-report subject line whose reporter is obviously to blame.
2. The laugh lands for an ordinary reader, from the situation, not a tech in-joke.
3. The reporter's blunder is unmistakable from the line alone, unnoticed by them.
4. Sharp and quick: one breath, no setup or explaining, turn on the last few words.
5. Concrete, fresh detail — a specific silly mistake, not a stock computer joke.

Stock angles kept out of the field entirely: forgotten WiFi password (the
rules' own example), caps lock, muted microphone, unplugged cable, spam
folder, notifications switched off, "turn it off and on again".

## Candidates (10, genuinely different angles)

- **V1 — password filed inside itself:**
  `Bug: password manager won't open because I stored its password inside it, neatly labeled`
- **V2 — assistant renamed into silence:**
  `Bug: my voice assistant ignores me ever since I renamed it 'Hey, Never Mind' as a joke`
- **V3 — fridge milk loop:**
  `Bug: fridge keeps ordering milk because I add 'milk' to the list every time I open it to check for milk`
- **V4 — blocked own number:**
  `Bug: my phone won't take calls from my own number since I blocked it for calling too often`
- **V5 — phone left at the gym:**
  `Bug: location sharing says I'm still at the gym because I left my phone there to look committed`
- **V6 — couch step-counter cheat:**
  `Bug: step counter is broken, I shook my phone on the couch for an hour and it only counted 12,000 steps`
- **V7 — delete-all confirmed twice:**
  `Bug: all my photos vanished right after I confirmed 'Delete all photos' for the second time`
- **V8 — spouse saved as Do Not Answer:**
  `Bug: contacts lost my wife's number after I saved her as 'Do Not Answer' and deleted Do Not Answer`
- **V9 — login code to a dead landline:**
  `Bug: login code never arrives because I gave the app my landline, unplugged since 2019`
- **V10 — aging filter left as default:**
  `Bug: camera makes me look 80 since I set the aging filter as default to prank my brother`

## Bracket (blind head-to-head, labels A/B reshuffled each match)

### Round 1

- **A=V7 vs B=V10 → A wins.** Both on-subject with clear blunders (1, 3).
  The delete-all confirmation is the more instant situation laugh (2);
  the aging filter needs the reader to picture filter settings first.
  V7 advances despite being the most stock angle in the field (5) —
  freshness is last, not first.
- **A=V9 vs B=V6 → B wins.** Both land for an ordinary reader (2). The
  couch-shaking cheat is the more unmistakable, unnoticed blunder — the
  reporter is outraged at being under-credited for fraud (3) — and
  "only counted 12,000 steps" turns on the last words (4). The landline's
  "since 2019" is concrete (5) but the laugh is thinner. V6 takes the
  quarter-final slot opposite V1; V7's win above earns it the slot
  opposite V3.

### Quarter-finals

- **A=V1 vs B=V6 → A wins.** Both airtight blunders (1, 3). The password
  paradox needs zero setup for any reader (2) and resolves in fewer
  words (4); the step counter spends half its length on the couch setup
  before the turn.
- **A=V5 vs B=V2 → B wins.** The gym phone was left deliberately, so the
  reporter half-knows — the blunder reads as a scheme, not an unnoticed
  mistake (3). The renamed assistant is pure unnoticed self-sabotage,
  and "'Hey, Never Mind'" is the freshest detail in the field (5).
- **A=V3 vs B=V7 → A wins.** Criterion 5 decides by a lot: delete-all-
  confirmed-twice is the stock entry half the field will submit, while
  the milk loop is a specific, visual, self-feeding mistake (5), and its
  blunder is just as unmistakable (3).
- **A=V8 vs B=V4 → A wins.** Why would your own number call you? V4
  leaves a logic puzzle the ordinary reader must solve before laughing
  (2). V8's two-step story — saved as Do Not Answer, then deleted Do Not
  Answer — is instantly pictured and the reporter blames the contacts app
  throughout (2, 3).

### Semi-finals

- **A=V2 vs B=V8 → A wins.** Both fresh, both unmistakable (3, 5). V8
  needs two story beats and repeats "Do Not Answer" to land; V2 is one
  breath with the turn inside the quoted name (4).
- **A=V3 vs B=V1 → B wins.** The closest match of the bracket. V3's loop
  is the more elaborate situation, but it asks the reader to accept a
  milk-ordering fridge and runs long (2, 4). V1's trap is understood by
  anyone who has ever had a password, in one breath, with the reporter's
  pride in the filing as the final beat (2, 4).

### Final

- **A=V1 vs B=V2 → A wins.** V2 is fresher (5), but freshness is last.
  V1 wins earlier: its laugh needs no inference about wake words (2),
  its blunder is logically airtight — the password is *inside* the thing
  it unlocks (3) — and it is the sharper line, turn on the last words
  (4). First differences at criteria 2–4 outweigh V2's edge at 5.

## Records

| Variant | W–L | Exit |
|---|---|---|
| V1 password filed inside itself | 3–0 | **winner** |
| V2 assistant renamed | 2–1 | final |
| V3 fridge milk loop | 1–1 | semi-final |
| V8 spouse as Do Not Answer | 1–1 | semi-final |
| V6 couch step counter | 1–1 | quarter-final |
| V7 delete-all twice | 1–1 | quarter-final |
| V4 blocked own number | 0–1 | quarter-final |
| V5 phone at the gym | 0–1 | quarter-final |
| V9 dead landline | 0–1 | round 1 |
| V10 aging filter | 0–1 | round 1 |

## Revision of the winner

Draft: `Bug: password manager won't open because I stored its password inside it, neatly labeled`

Final: `Bug: password app locked me out because I stored its password inside it, filed under 'Passwords'`

- "password manager" → "password app": plainer words for the ordinary
  reader of criterion 2.
- "won't open" → "locked me out": the complainer's voice — the reporter
  is the victim in their own telling, which sharpens criterion 3.
- "neatly labeled" → "filed under 'Passwords'": a generic adverb traded
  for a concrete, visible filing detail (criterion 5), and the turn now
  lands on the very last word (criterion 4). No trailing period — subject
  lines don't take one, and the quote closes the line cleanly.
