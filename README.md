# Explainable virtual warehouse robot trained using Q-learning

This is a fun project I did to teach myself about Q-learning and explainable AI. I made a 5x5 grid and imagined a robot in the top left corner which has to reach a package in the bottom right corner, while navigating through obstacles.

To do this I used a Q-learning algorithm to train an agent that can not only navigate to the package but also explain the moves it chose to get there. Simple? Yeah, but a few twists along the way made this project longer than it should have been.

## The game

Since this was a fun project, I decided to have some fun and make a file that lets you play as the robot before I deploy my agent in it. The maps and "game engine" I built here were really useful, as the agent later plays using the same mechanism. You can play it with `play_manual.py`.

The rules:

| Event | Points |
|---|---|
| Moving to an empty square | -1 |
| Hitting a wall or an obstacle (the robot stays where it is) | -10 |
| Reaching the package | +10 |

These are the two maps I used (`R` = robot, `X` = obstacle, `P` = package):

```
   grid1          grid2
R . . . .      R . . . .
. X X . .      . . . . .
. . . . .      . X X . .
X . . X X      X . . . X
. X . . P      . X X . P
```

## Q-learning

After building the manual version I basically had everything needed to play the game, all that was left was to let the computer decide which move to make at each step. I tried three ways of picking a move:

- **Greedy:** always pick the highest scored move.
- **Epsilon-greedy:** pick a random move 10% of the time, and the highest scored move the rest of the time.
- **Softmax:** turn each score into e^score and pick a move randomly, using those as weights.

### How did I actually score the moves?

I defined a Q-table, which is basically a nested list where every square of the 5x5 grid has a list of 4 numbers: the scores for up, down, left and right. For example, if the list `[1, 2, 3, 4]` is in the second row and third column of the Q-table, then when the robot is on that square, up is scored 1, down 2, left 3 and right 4.

I start with all values at 0. The robot picks a move, sees what happens, and updates the score of that move with this equation:

```
Q(s, a) = Q(s, a) + α * [ r + max Q(s', a') - Q(s, a) ]
```

- `s` is the square the robot is on and `a` is the move it made
- `r` is the points it got for that move
- `s'` is the square it ends up on, and `max Q(s', a')` is the best score available there
- `α` is the learning rate (0.5 during training)

In words: move the old score towards "what I just got + the best I can do from here".

After 500 games of this (each capped at 100 moves), I considered the agent trained.

*(Note: I call the Q-table "memory" in my code)*

## Average recovery

At this point I could have moved on to making the agent explain its moves, but curiosity hit me: which of these move-picking algorithms would perform best here? And on what basis should I compare them?

After some thought, and discussions with Claude, I made a second grid. The agent is trained on grid1 and then moved to grid2, and I check which algorithm "recovers" fastest. It plays 500 games on grid2, and recovery is the first game by which the average points of the last 10 games goes above -5. I repeat this 100 times and take the average. You can see the results in `recovery_time.txt`.

This was just a curiosity test on two small maps, so it does not prove that any of these methods is better in general.

## Explainable AI

An AI explaining its actions sounded very sophisticated to me at first, but it's actually pretty simple, at least my version of it is. At every step the program writes down in plain language:

- where the robot is
- the scores of the four moves from there
- which move it chose, and whether that was the best scored move or random exploring
- what happened, and how the scores changed

If it crashes, it also notes that move down and doesn't try it again from that square in that game.

This explains *what* the robot based its choice on (its scores), not a deeper reason like a human would give. The code is in `explain.py`, and the outputs are in `explain_grid1.txt` and `explain_grid2.txt`.

## The twist

When I used `explain.py` to take an agent trained on grid1 and solve grid2, it took hundreds of steps. For a grid that size that was very poor in my eyes. When I looked into it, I realised that the way I had set this up, where the robot only knows which square it is on and cannot see obstacles, is not suited for training on one map and deploying on another.

What hurt my ego was that a blank Q-table was doing *better* than the one I trained on grid1. The training was backfiring: habits that were good for grid1 were bad for grid2.

So I tried changing things, and two helped the most:

1. **Learning rate of 1 on grid2**, so it learns quickly from its new environment.
2. **A bigger cost per step on grid2** (this brilliant idea of mine), so it gives up on unfruitful paths it learnt from grid1 sooner.

I wrote `comparison.py` to compare blank Q-tables against trained ones. Here is the average number of moves needed to reach the package the first time on grid2 (100 runs each, lower is better):

| Step cost on grid2 | Blank | Trained, α = 0.2 | Trained, α = 0.5 | Trained, α = 1 |
|---|---|---|---|---|
| -1 | 104.8 | 503.4 | 244.3 | 182.5 |
| -5 | 113.8 | 154.3 | 90.6 | 79.4 |
| -7 | 113.2 | 137.9 | 78.4 | 53.6 |
| -9 | 110.3 | 121.2 | 75.0 | 51.9 |

With the right settings, the trained agent went from losing to the blank one to needing less than half as many moves.

In this test the blank Q-table always used a learning rate of 1, and training on grid1 was always done with a step cost of -1. Only the run on grid2 used the other step costs. The full output is in `comparison_results.txt`.

## Files

| File | What it does |
|---|---|
| `maps.py` | The grids and drawing functions |
| `agent.py` | Moves, rewards, Q-learning and the move-picking algorithms |
| `play_manual.py` | Play the game yourself |
| `avg_recovery.py` | Compares the three algorithms |
| `explain.py` | Runs the trained agent and logs its explanations |
| `comparison.py` | Blank vs trained Q-table on grid2 |

To run any of them: `python file_name.py`

## Limitations

- Only one pair of 5x5 maps, so these numbers may not hold for other maps.
- The robot only knows its position. It cannot see what is around it.
- The best settings I found are just the best among the ones I tried.

A natural next step would be to let the robot see its surroundings, so that what it learns on one map can carry over to another.







