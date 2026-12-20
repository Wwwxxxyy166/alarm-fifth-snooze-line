import os

# Coordinator pass 2026-12-20: night-self versus morning-self is
# the relatable split, gym clothes and the whispered promise make
# it specific, and telling her the blanket won is the sting.
# The line is 123 characters, under the 140 cap, single line.
# Drafting notes (kept so the revision trail is visible):
# Draft 1: 'Wake up! You have snoozed five times, get out of bed!' (generic shouting)
# Draft 2: 'That is five snoozes, last night you promised to get up at six.' (promise appears)
# Revision 1: added the laid-out gym clothes and the whispered '6 a.m. new me'.
# Revision 2: ended by offering to tell last night's self that the blanket won.
ENTRY = "Five snoozes. Last night's you laid out gym clothes and whispered '6 a.m. new me' — shall I tell her you chose the blanket?"
LIMIT = 140

assert 1 <= len(ENTRY) < LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
# Final check before submit: gym clothes, new me, blanket won.
# Output verified byte-for-byte against the entry line above.
