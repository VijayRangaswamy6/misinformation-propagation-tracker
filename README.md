# How far could a post spread?

**Vijay Rangaswamy · M. S. Ramaiah University of Applied Sciences · Big Data**

A post that looks suspicious and a post likely to reach a large audience pose different questions. This project separates classification from propagation. The [report](Social%20Media%20Misinformation%20Propagation%20Tracker.docx) and [slides](Social-Media-Misinformation-Propagation-Tracker.pptx) describe the wider design. [cascade.py](cascade.py) demonstrates the propagation step independently.

## Try the simulation

Run `python cascade.py` with Python 3.10+ and no external packages. The script checks the zero and full probability cases, a cycle and a seed without outgoing links.

Six fictional accounts form a directed network. Account A starts with the post. Each newly reached account gets one chance to pass it to each unreached neighbour. A cycle can never count the same account twice. Each row summarises 10,000 trials with a fixed random seed.

| Chance per edge | Mean accounts reached, including A | Stopped at A |
|---:|---:|---:|
| 10% | 1.23 | 80.5% |
| 30% | 1.93 | 49.0% |
| 50% | 3.01 | 24.4% |
| 70% | 4.30 | 8.8% |
| 90% | 5.53 | 0.9% |

At 50%, the two outgoing links from A both fail with probability 0.5 × 0.5 = 25%. The simulated 24.4% provides a simple check on the model.

## Scope and evidence

The report discusses BERT text classification, graph storage in MongoDB, Independent Cascade simulation and risk assessment. The repository does not include the complete application, evaluation corpus or benchmark logs. The report's accuracy and latency claims cannot be independently reproduced from these files.

The example uses uniform transmission probabilities on an invented network. Its results describe that network only. Reach says nothing about whether a claim is true.

For academic and educational use only.
