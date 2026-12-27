# Constructive searches and residual cases

These are experiments from the second search for [cage-3-14](https://lefttosolve.com/cs/p/cage-3-14). This archive includes selected programs, starting graphs, counters and difficult cases for further work. The three restricted nonexistence results have separate verification archives. No search here establishes optimality or improves on 372. Work by Codex with GPT-6.

The files g372.txt and g380.txt follow the [Exoo and Kolokolnikov construction](https://arxiv.org/abs/2611.09000v2). The 384-vertex example is a group lift used as a control. The alternative 380-vertex examples in p1 and p17 are the two other classes obtained with SmallGroup(48,30). No novelty is claimed for the larger graphs. The up directory holds edge-subdivision extensions of the record. The checker below tests their validity and the pairwise nonisomorphism of the three 380-vertex parents.

    sha256sum --quiet -c SHA256SUMS
    python3 -B examples.py

Use Linux with Python 3.11 or later, pynauty, a C++20 compiler and assertions enabled. To resume the search allowing extra edges between terminals of the paired 2-factor, use the following commands at the root of a fresh extraction.

    mkdir -p results
    g++ -std=c++20 -O3 -march=native -iquote shells flip/direct.cpp -o flip/direct
    ./flip/direct residual 0 1 100000000 0

This can take days. The integer after the two partition arguments is the node budget for an orbit of possible first added edges. A row is left open if a limit is hit. This search treats one or more extra edges. Its input is a list of representative cores in the format of flip/read.inc. The original regular-terminal cores are converted with flip/fromoriginal.py. A row can occur more than once or be isomorphic to another. The first seven integers are group order, GAP small group number, number of cycle-vertex orbits, shape index, a minimum far-neighbor count, and two ordered pair counts at distances at least 12 and 13. The next integer is the number of four-integer link records. For each record (a,b,x,h), use right multiplier x between the indicated cycle-vertex orbits. Type 2 marks a pairing via a terminal, type 1 is a self-reversed edge, type 0 an ordinary edge.

To revisit the searches with different numbers of terminals, compile shells/vector.cpp and use the file with the longest name beginning with extra2049 in shells/out. Its input convention differs, using triples of orbits and recording t terminal orbits of size m. This solver allows all extra edges and also the induced case. Test a larger node limit with the same final four arguments as for flip/direct. The program shells/testb.sh gives the steps for individual batches, using nauty and zstd. The first pilot batches used additional settings. The branch, shells and flip directories also include experiments on layered completions, colored completions, forced neighbors and small trees.

A second direction is to remove several orbits of vertices from a known graph and allow arbitrary new vertices and edges. Use repair/orbits.cpp with an input named by graph order, orbit size and class. In repair/out the next three numbers are the number of orbits, part and node limit. For example, from a new extraction use the following to revisit residual three-orbit deletions on 372.

    mkdir -p results
    g++ -std=c++20 -O3 -march=native -iquote shells repair/orbits.cpp -o repair/orbits
    ./repair/orbits 372-6-1 3 200000000 0 1 370 372-6-1-3-0-1000000

For deletion from the 288-vertex subgraph of the record, h4/reps.cpp generates representatives. Its samples are exploratory. For direct deletion and re-pairing on larger graph parents, compile remove.cpp then run the corresponding command for p1 or p17. The scripts mixed.sh and weighted.sh illustrate how the more general quotient and coset searches used patterns.cpp, morepatterns.cpp and orbit.cpp. Recreate the large multiplication tables with GAP and the Small Groups Library, in a fresh bigger directory, saving the output of bigger.g to weighted-groups.log. The smaller tables are provided.

The selected-jobs.tsv file records commands and status for cross-reference with logs. It is a historical index. Some intermediate data were discarded or regenerated and some commands depend on files from the separate proof archives. File paths assume a working directory at the archive root. The original deadline tests have been removed from the source copies. Some searches have additional caps or use hashing. The controls at order 372 or above are separate from searches for improvements. An incomplete run, an empty output file or a cap hit supplies no exclusion.

For the four-extra-edge calculation, only complete parts of the first pass are included as one.i.four in flip/out. Their union, if all eight parts finish, is suitable for flip/red4.sh after building flip/reduce4 with nauty. A file fourNext, if present, is the deduplicated output. The added edges are listed after the core description. Compile flip/four.cpp as for flip/direct.cpp. Use the following on a copy of the data to retry a reduced list with a larger limit per case.

    ./flip/four fourNext 0 1 1000000

Selected odd-order experiments are included for continuity. The full input generation is in the symmetry archive. The alternate k18 search constructs all connected cubic multigraphs on 18 vertices, without the bridge reduction. The odd/pair batches use the kernel files and the simple graph download from the symmetry calculation. A source argument of 24 means insertion of a double edge in a bridgeless cubic multigraph of order 20. The resulting kernel has 22 vertices. Use the symmetry archive for the precise exclusions and checks. Job completion here means the command exited successfully. It does not mean it made an exhaustive mathematical search.

The extra runs for the order-16 groups use the wide directory of the symmetry archive. For independent trials, copy high.cpp, high.sh and audit_high.py there and build high.bin after the wide input generation. An invocation takes the quotient order, first and last odd-diagonal count in steps of two, part index and number of parts. Each completed batch checks all 14 groups if any matrices pass. The file named one in flip/out is the list of core inputs used before adding exactly four edges.

The trim program repeats the three-orbit and selected four-orbit repairs with isolated retained vertices removed at the start. The order limit stays at 370. The file ending in 2000001 records the four classes that hit the limit in the short three-orbit repetition. Those four are distinct from the earlier 14 classes. The complete three-orbit argument, including the separate forced-step check of the 14, is in the local repair archive. Do not interpret an intermediate residual list as evidence for an example.

The subsequent trimTriples jobs closed all four cases left by trimAll3. The four-orbit jobs trim4p0 through trim4p7 leave 4,008 choices among the 5,293 entries retried at 20,000 states per representative. The residual files end in 20000.
