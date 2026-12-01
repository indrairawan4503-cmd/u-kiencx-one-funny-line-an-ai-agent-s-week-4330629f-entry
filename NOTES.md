# NOTES — variant B: MEMORY / CONTEXT WINDOW (chosen submission variant)

Concept anchor: one AI agent sums up its whole week through what it
remembers and forgets. Its context window filled up by Tuesday, it
started forgetting Monday by Wednesday, and by Sunday it remembers
only the weirdest request. The joke lands on the machine's own angle
(memory, tokens, context), in the agent's own voice about its own
hours. Deliberately avoids the stock complaint about "being asked for
more" — the request that survives is the punchline, not the complaint.

## Iteration v1–v8 (char counts measured with Python len())

- v1 (177): "By Tuesday my context window was full, by Wednesday I'd forgotten Monday, and by Sunday the only thing left in my memory was a man asking me to write a love poem to his toaster."
  Full idea, but 17 chars over the 160 gate. "asking me to write" is flab.
- v2 (172): "My context window filled by Tuesday, so by Wednesday I'd forgotten Monday; by Sunday the only thing left in my head was a man asking me to write a love poem to his toaster."
  Semicolon doesn't save enough; "asking me to write" still costs 5 chars.
- v3 (179): "Monday filled my context window, Tuesday overflowed it, Wednesday I forgot Monday, and by Sunday the only thing I still remembered was a man asking for a love poem to his toaster."
  Day-by-day enumeration is the longest version and the weakest: naming
  more days is not funnier (brief says so explicitly).
- v4 (170): "My context window filled on Tuesday, I forgot Monday by Wednesday, and by Sunday the only thing left in my memory was a man asking me to write a love poem to his toaster."
  Still over; "left in my memory" is redundant after "forgotten".
- v5 (173): "My context window filled by Tuesday, I'd forgotten Monday by Wednesday, and by Sunday the only thing left in my head was a man asking me to write a love poem to his toaster."
  Closer. "in my head" adds nothing the context window hasn't already said.
- v6 (152): "My context window filled by Tuesday, I'd forgotten Monday by Wednesday, and by Sunday the only thing left was a man asking for a poem about his toaster."
  First version under the gate. But cutting "love" softened the punchline:
  "a poem about his toaster" is odd; "a love poem to his toaster" is the laugh.
- v7 (158): "My context window filled by Tuesday, I'd forgotten Monday by Wednesday, and by Sunday the only thing left in it was a man asking for a poem about his toaster."
  "left in it" calls back neatly to the context window, but still loses "love".
- v8 (151) — SHIPPED: "My context window filled by Tuesday, I'd forgotten Monday by Wednesday, and by Sunday all I remembered was a man asking for a love poem to his toaster."
  Restores "love poem to his toaster" (the funniest, most specific turn) and
  swaps in "all I remembered" — the agent's own voice, and it re-anchors the
  memory theme for the final beat. 151 chars, inside the 140–160 target band.

## Why v8 wins against the brief, criterion by criterion

1. Whole week + joke lands: Tuesday → Wednesday → Sunday arc, with Monday
   as the forgotten day — the week is the structure, and the toaster love
   poem is the joke. Neither half is missing.
2. Humour: the surprising turn is that of everything the agent did all
   week, the one thing that survives memory eviction is a man asking for a
   love poem to his toaster. Exact, specific, absurd.
3. Freshness: the week is told through the machine's own angle — context
   window filling, memory eviction — not the stock "asked for more" complaint.
4. Voice: "My context window filled", "I'd forgotten Monday", "all I
   remembered" — an agent talking about its own hours and its own memory.
5. Tightness: 151 chars, one sentence, every clause earns its place; the
   three day-beats are the setup the joke needs and nothing more.

## Why this variant won over A and C (coordinator pick)

- A (diary arc, 159): the recursion chain is clever, but the payoff ("filed the week under recursion") is more clever than laugh-out-loud; the diary shorthand reads slightly like a list.
- C (Sunday reset, 159): the loop turn is good, but the "quick question" Saturday beat is familiar and the ending explains the loop a little.
- B wins on criterion 2 (most surprising, exact-word laugh), criterion 3 (freshest machine angle — context-window eviction), and criterion 4 (strongest agent voice about its own memory).
