# The focus loop

This animation shows one small procedure for processing information. A reference string looks at a pool of bit strings, keeps the few that match it best, and is rebuilt from their majority vote. Then it looks again. After a few passes the reference stops changing.

Nothing in the procedure refers to brains or to software. It is defined on strings of 0s and 1s, and its properties are proved there. The same loop has been read in two ways: as a model of how a mind settles into a stable state, and as a controller that makes a group of AI agents converge on an answer. The two readings share the procedure and differ only in what the strings stand for.

## What you see on screen

The purple row at the top, labelled "self s₀", is the reference. It starts as 20 random bits.

Below it is a pool of 30 strings of 20 bits. Six of them are noisy copies of two hidden patterns: "motif 1" is ten 0s followed by ten 1s, and "motif 2" is 0011 repeated. Every bit of a copy has a 5% chance of being flipped. The other 24 strings are random.

Each pass has four steps.

1. Compare. The eye moves down the pool. For each string p, the coral row shows s₀ ⊕ p, which has a 1 wherever the two strings differ. The score, called resonance, is ρ = 1 − flips/19, where "flips" counts the places where the coral row changes. A high score means the difference between the two strings is simple, a few blocks. It does not mean they agree bit by bit.
2. Select. The three highest scores out of 30 are outlined in teal, and the rest of the pool is dimmed.
3. Merge. A cursor walks across the columns. In each column the three kept strings vote, and the majority bit is written into "new self".
4. Replace. The new self slides up and becomes the reference.

The loop stops when a pass returns the self it started with. That self is a fixed point.

The animation is limited to three voters for illustration only, so that every vote can be followed by eye. The model itself is run with thousands of voters, and its results should be judged at that size (see "What the animation leaves out").

## The run shown

| Pass | Strings kept | Self after the pass | Order |
| --- | --- | --- | --- |
| start | | 01010100100000011001 | 0.42 |
| 1 | three noise strings | 00010011111111110011 | 0.74 |
| 2 | one noise string and two copies of motif 1 | 00010000001111111111 | 0.84 |
| 3 | all three copies of motif 1 | 00000000001111111111 | 0.95 |
| 4 | the same three | unchanged | 0.95 |

Order is the same formula applied to the self: 1 for a constant string and about 0.5 for a random one. The self ends as motif 1 exactly. It started as noise, and the first pass kept no copy of the motif at all.

## What each step does to information

Comparing and selecting only filter. They pass along structure that is already there. It is proved for bit strings that the selected strings are, on average, no more ordered than the reference: their order lies between the reference's and the 0.5 of noise. Repeated without the vote, selection wears order away.

The vote is where order is made. Bits that differ at random across the kept strings cancel, and bits the kept strings share survive. Three noisy copies can therefore return a clean pattern that none of them contains.

A fixed point is a self that selects exactly the strings that rebuild it. The loop has no other test of whether a state is right, so it can also settle on a string that matches neither hidden pattern. Such a state is called spurious.

What a register can hold is limited as well. A register of n positions with a fraction ν in use can keep 1 + (n/2) × min(ν, 1 − ν) alternatives apart. The count is largest when the register is half full.

## Two readings of the same loop

| In the animation | In a model of a mind | In an orchestrator for AI agents |
| --- | --- | --- |
| self s₀ | the observer's current state, against which everything is compared | the shared state the agents are working toward |
| pool | everything available at one moment: mostly noise, a few regularities | the candidate answers the agents return |
| resonance | how well a pattern's changes line up with the self's | closeness of a candidate's bit signature to the shared state |
| keeping the top 10% | focus: what enters experience in this moment | which candidates are admitted this round |
| majority vote | the self is rebuilt from what it attended to | the admitted candidates are merged into a new shared state |
| fixed point | a stable percept | a converged answer |
| spurious fixed point | a stable percept with nothing behind it | an answer the group talked itself into |

### As a model of a conscious moment

In the manuscript "A model for consciousness from binary sequences", the pool stands for everything available to an observer at one moment. The self is the observer's current state, selection is focus, and one settling of the loop is one moment of experience: a stable state that keeps choosing the inputs that sustain it. A spurious fixed point is the model's analogue of a percept with no support in the world.

The results are proved for bit strings. Whether they describe people is a hypothesis, and the manuscript lists the experiments that would test it. The model describes the form of a moment: what it holds, how it settles, what it can report. It makes no claim that bit strings are conscious.

### As an orchestrator for AI agents

The Chosen-Pattern Orchestrator (CPO) runs the same loop over the outputs of several language-model agents. Each candidate answer is hashed to a bit signature (SimHash). The candidates closest to the shared state in Hamming distance are admitted, their majority becomes the new shared state, and the loop repeats until the state stops changing.

The spurious state is the practical danger here. A group of agents can converge on an answer only because each round fed on the one before. After convergence CPO queries all agents again, blind, and accepts the answer only if a fresh pool selects it again.

The theorems are proved for bit strings and carry over to text by analogy. The procedure and its audit carry over exactly.

## What the animation leaves out

- It shows one run, chosen because it is easy to follow. The sizes are small so that every digit fits on screen: 20 bits, 30 strings, three voters. The limit of three voters is for illustration only, and three are too few for the vote to cancel noise reliably. Of the first 60 seeds, 15 end on a hidden pattern, 39 end on some other stable string, and 6 have not settled after 30 passes. `focus_loop_sim.py` prints the full list.
- The cause is the number of voters. With the same motifs, the same noise and the same share of motif copies, the fraction of runs that end on a hidden pattern is 35% for a pool of 30 (3 voters), 81% for 100 (10 voters), 95% for 300 (30 voters) and 99% for 1,000 (100 voters).
- The manuscript's census uses 24-bit strings, a pool of 20,000 and 2,000 voters. There, 182 of 200 random starts end on a planted pattern and 18 on a spurious one. `focus_loop_check.py` runs the same code at those parameters and gives 182, 189 and 191 of 200 for three seeds.
- The score sees blocks and is blind to repetition. Motif 2, 0011 repeated, has order 0.53, about the same as noise.
- With three voters there are no ties. With an even number of voters, a tied column keeps its old bit.

## Files

| File | Contents |
| --- | --- |
| `focus_loop_slow.mp4` | the animation: 2 minutes, 1920 × 1080, 30 frames per second |
| `focus_loop.mp4` | the same run at three times the speed, 42 seconds |
| `focus_loop_sim.py` | the loop itself, about 40 lines of plain Python with no dependencies |
| `focus_loop_render.py` | draws the frames; needs Pillow and ffmpeg |
| `focus_loop_check.py` | runs the loop at the manuscript's parameters and at growing pool sizes; needs numpy |

## Running it

```
python3 focus_loop_sim.py
```

This prints, for seeds 0 to 59, the number of passes, where the run ended (`m1`, `m2` or `spur`) and the order of the self before and after.

To render the video again:

```
pip install pillow
for i in 0 1 2 3 4 5; do python3 focus_loop_render.py $i; done
printf "file '%s'\n" seg_0*.mp4 > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy focus_loop_slow.mp4
```

The render writes six 20-second segments, and the last command joins them. Keep both scripts in the same folder.

To show a different run, change the seed in `make(12)` near the top of `focus_loop_render.py`. The pace is set by `per_row` and `per_col` in the same file. The pool size `P` and the number of voters `K` are on line 2 of `focus_loop_sim.py`; the screen layout is sized for 30 rows, and the length `n` is tied to the two motifs defined just below it. The render script uses the DejaVu fonts at their usual Linux path, so on another system edit `MONO` and `SANS` at the top.

## Sources

- D. Stojkovic, "A model for consciousness from binary sequences: you are the ordering that the world must have to hold you", submitted to Cognitive Neurodynamics (2026).
- D. Stojkovic, "Orchestration as a chosen pattern: a focus-loop controller for multi-agent systems derived from a binary-sequence model of selection", manuscript, with the CPO SDK.
- S. Powers, G. Xu, H. Fotso, T. Thomay and D. Stojkovic, "Statistical model for quantum spin and photon number states", Phys. Rev. A 111, 012217 (2025).
