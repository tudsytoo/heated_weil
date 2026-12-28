# Would you move the thermometer?

Imagine a thin metal ring with a tiny patch that leaks heat. You can send a short heat pulse into the ring and measure how much comes back to the starting point. You have a very accurate clock.

**Can you tell whether the leak is a quarter turn clockwise or a quarter turn counterclockwise?**

<details>
<summary>Try answering before opening</summary>

No. Reflect the ring across the diameter through your sensor. The two leaks trade places. The pulse and the sensor stay put. Every reading is identical, even if you watch forever.

Now move the source and sensor together a quarter turn clockwise and repeat. In one scenario you are on the patch. In the other you are halfway around the ring from it. At short times the leak right underneath you has a much bigger effect.

![In two mirrored worlds the sensor starts at the top. Moving clockwise puts it on one patch and opposite the other.](figures/reflection.svg)

</details>

That symmetry puzzle explains one way information can disappear. A more subtle problem starts when two curves differ, but the difference is so small that an ordinary measurement cannot resolve it.

A mirror can make two different worlds give exactly the same answer. Even when two curves differ, the gap may be too small to measure. And one thermometer can give a whole curve. So we have three questions. Can the answers differ? How much must they differ? How many readings do we get?

## Fifty readings, two ways

Imagine trying to estimate a whole pattern of leaks. We describe the pattern with 25 numbers, a constant and 12 pairs of increasingly fine ripples. Each ripple is called a **mode**.

In [this calculation](results/heat-sites.txt) the ring starts with no leaks. We ask how strongly the readings change when we make a small change to the pattern. Among all equally large changes, choose the one that is hardest to see. The table gives its effect on a typical reading in the units of the model. Larger is easier to observe.

| How to spend 50 readings | Weakest response |
|---|---:|
| 25 times at each of two sites | 0.00000000000487 |
| Once at each of 50 equally spaced sites | 0.00228 |

![Weakest response on a log scale for a two-site schedule and a grid.](figures/sampling.svg)

This is a calculation for two particular schedules. The weakest pattern can differ between the two. The figures do not predict the performance of a physical device. The [mathematical paper](pdf/XVI-B-Heat-design.pdf) goes further by asking what even the best choice of times could accomplish.

**What if we read the sensor much sooner?** On a very short trip, heat explores only the immediate neighborhood. An early reading can say a lot about that neighborhood. To resolve fine detail everywhere, the paper finds that the number of places sampled still has to grow in proportion to the number of modes if we want to stay within a fixed factor of the best sensitivity. That comparison assumes a specific way of charging for readings. Counting detected events and paying for detector time can lead to different answers.

## What counts as an observation?

| Short description | What the argument needs |
|---|---|
| One point | A whole curve at a suitable point, with the geometry known in the potential problem |
| Fifth moment | The spatial average of a fifth power at one time |
| A finite tuple | The set of matrices for all possible ordered tuples, keeping each tuple fixed across times |
| Three increments | A joint probability law, estimated in practice from repeated trials |

Take two of Milnor’s sixteen-dimensional tori. They have the same spectrum. Heat each at a point and pick a uniformly random spot to read the temperature. The average agrees, as do the averages of the square, cube and fourth power. Raise the readings to the fifth power before averaging and the two spaces separate at every positive time.

![Four equalities followed by a strict inequality for the fifth moment.](figures/moments.svg)

[Read the short proof](pdf/VII-Fifth-heat-moment.pdf) · [Try the number theory question](EDGE.md)

## Four ways into the collection

| If you like… | Try asking… | Next stop |
|---|---|---|
| Geometry | Can different spaces produce the same readings? | [VII, opening example](pdf/VII-Fifth-heat-moment.pdf) and [XI](pdf/XI-One-point.pdf) |
| Experiments | What extra information comes from following a particle for two consecutive steps? | [IX](pdf/IX-Diffusion-increments.pdf) |
| Logic and probability | Can all the observed pairs of outcomes come from a single classical model? | [The pentagon](correlation-ladders/research/pentagon.md) |
| Prime numbers | How much does a weighted average tell us about one exceptional zero? | [The arithmetic overview](PROGRAM.md#2-arithmetic-and-the-original-heated-weil-program) |

The arithmetic papers require the most background. A **zero** is an input where a function vanishes. Bounding how many zeros occur in a region can still leave one exceptional zero there. That distinction matters throughout the arithmetic work. The collection does not claim a proof of the Riemann hypothesis.

## Three words for reading the papers

- **Uniqueness** asks whether two different explanations can agree exactly.
- **Stability** asks how far apart the explanations can be when their readings almost agree.
- **Minimax** means choosing a strategy whose worst possible error is as small as possible within a specified model.

The Roman numerals identify manuscripts. They are not a course sequence. See the [question index](README.md#start-with-a-question) for other routes or the [review guide](review/publication.md) for assumptions and open problems.
