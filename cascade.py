"""Independent cascade on a small, synthetic directed graph."""
from random import Random
from statistics import mean

GRAPH = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D', 'E'],
         'D': ['A', 'F'], 'E': ['F'], 'F': []}


def cascade(graph, seed, probability, rng):
    """Each newly reached node tries each outgoing edge once."""
    if not 0 <= probability <= 1 or seed not in graph:
        raise ValueError('Check seed and probability')
    reached = {seed}
    frontier = [seed]
    while frontier:
        following = []
        for source in frontier:
            for target in dict.fromkeys(graph.get(source, [])):
                if target not in reached and rng.random() < probability:
                    reached.add(target)
                    following.append(target)
        frontier = following
    return len(reached)


def experiment(graph, seed, probability, trials=10000):
    rng = Random(42)
    sizes = [cascade(graph, seed, probability, rng) for _ in range(trials)]
    return mean(sizes), sizes.count(1) / trials


if __name__ == '__main__':
    assert cascade(GRAPH, 'A', 0, Random(42)) == 1
    assert cascade(GRAPH, 'A', 1, Random(42)) == 6
    assert cascade(GRAPH, 'F', 1, Random(42)) == 1
    assert cascade({'x': ['y', 'y'], 'y': ['x']}, 'x', 1, Random(42)) == 2
    print('Probability   Mean reach   Seed only')
    for p in (0.1, 0.3, 0.5, 0.7, 0.9):
        reach, stopped = experiment(GRAPH, 'A', p)
        print(f'{p:11.0%}   {reach:10.2f}   {stopped:9.1%}')
