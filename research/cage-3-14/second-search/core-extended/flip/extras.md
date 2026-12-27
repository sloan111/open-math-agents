# Adding edges between terminals

In the main statement of this extension, consider a copy of H as a subgraph, along with the extra edges of X having both ends in that copy. Write j for their number. Only terminals have spare incidences, so these extra edges form a matching. Use the symmetry hypothesis on H **before** adjoining those edges. Neither the matching nor any of the other edges of X have to respect any symmetry.

All these cases use the original catalogue generation and the separate small-component checks. The screen requiring seven disjoint pairs at distance at least 12 is still necessary in the weaker form actually tested, which counts all far pairs without testing disjointness. Indeed, each external tree component produces at least one such pair. A component consisting of a single edge now gives a pair at distance at least 13. The same degree count still requires at least seven tree components including the single edges.

For j positive use the rows having at least one pair at distance at least 13. The 60,605 rows here are a concatenation of four lists and can have repetitions. The file fromoriginal.py converts regular terminal-orbit coordinates into the numbering used for the other rows. All graphs are reconstructed from their group tables. Every translated terminal can be found by translating a cycle neighbor and finding the unique terminal adjacent to the result. This also works when a terminal stabilizer has order two.

For j = 1 mark each orbit of possible edges and test one representative. The program checks that the number marked agrees with the number of eligible pairs. For j = 2 the analogous enumeration is over unordered pairs of disjoint eligible edges. Edges xy and zw would create a short cycle if either of the two sums of old distances, xz + yw or xw + yz, were less than 12. More precisely, the two paths and the edges would give a nonbacktracking closed walk of length below 14, even if the paths intersect. Keep only the compatible pairs. Take the lexicographically least representative under group translation, sorting the endpoints and then the two edges. The code checks that the sum of orbit sizes, computed from stabilizers, agrees with the full compatible count.

For j = 3, choose a triple with all three pairs compatible. With the first edge oriented, try both orders and all directions of the other two edges around a putative cycle. Three intervening old paths would need a combined length of at least 11. If a shorter sum of distances occurs, the paths and the three new edges form a nonbacktracking closed walk of length below 14. The program verifies the same orbit-size identity on these triples and checks each insertion again.

After adding j edges there are 96−2j open terminals and a budget of 82 new vertices. There must therefore be at least 7−j more trees. Use the induced-case packing test with these new parameters. The metric search for the remaining rows forbids all further edges between terminals. As before, reaching a search limit leaves a case open. Each such case is written with its chosen edges so that later runs can resume the same question. A zero residual count is required for an exclusion.

The audit checks totals and that each stage passed all of its unresolved records to the next. As with the original search, it is necessary to rerun the computations to verify the actual eliminations.

| Extra edges | Orbit representatives tested | Unresolved after successive passes | Completion states including repeated work |
|---:|---:|---:|---:|
| 1 | 71,706 | 79, 8, 0 | 204,370,428 |
| 2 | 350,086 | 246, 21, 0 | 266,255,892 |
| 3 | 893,321 | 846, 24, 1, 0 | 276,631,139 |
