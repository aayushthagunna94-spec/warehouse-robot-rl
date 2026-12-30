# Explainable virtual warehouse robot trained using Q-learning
This is a fun project I did to teach myself about Q-learning and explainable AI. I created a 5X5 grid and imagined a robot on the top left corner which has to reach a package on the bottom right corner of the grid, while navigating through obstacles.
To achieve this goal I used a Q-learning algorithm to train an agent that can not only navigate to the package but also explain the moves it chose to reach there. Simple? Yeah but a few twists along the way made this project longer than it should have been.

## The game
Since this was a fun project, I decided to have some fun and make a file that allows the user to play as the robot before deploying my agent in it later.
The maps and "game engine" that I developed during this were really useful as later on lot of that same mechanism were used to let the agent play. This game is the file `play_manual.py`.

## Q-learning
After building the manual version of the game I basically had all of the mechanism to play the game, all that was needed was to let the computer decide what steps it wants to take at each step of the game. After looking up on the internet I found I had quite a few approaches to make this happen, among which I decided to implement three algorithms to pick a move: epsilon-greedy, greedy and softmax.
Greedy is basically choosing the highest scored move , epsilon-greedy is choosing a random move with probability epsilon and the highest possible move the rest of the time, finally softmax changes scores to e^score and and selects a move randomly with the weights being their e^scores.
#### How did I actually score the moves:
I defined a Q-table which was basically a nested list, where for every point in my 5X5 grid had a list with 4 float values. First of which corresponded to an up move, second to a down move, third to a left move and the last to a right move. For example: if a list [1, 2, 3, 4] exists on the second row and third column of the Q-table, then that means if our robot is at the second row and third column of our grid then it knows going up is scored 1, down is scored 2, left 3 and right 4.
I initially start with an empty Q-table (all values 0), and then using the epsilon greedy algorithm(or the other two) we make the robot pick its first move and then make changes to the Q-table using the following equation:

After letting this process repeat until that game is finished and letting games like these happen 500 times, Q-table being tuned in every steped, I considered the agent as trained.
(*Note: I refer to the Q-table as "memory" in my code*)

## Average recovery
At this point I could have moved on to making the agent explain its move but curiosity hit me, which of those move-picking algorithm would perform best here? And on what basis shall we compare them? So after some thought, and discussions with claude, we decided to make a second grid. From now on our main grid was grid1 and the second one grid2. We would use each algorithm to train the agent on the first grid and then deploy the agent on the second grid and see which of them could "recover" and adapt to the second grid faster. We test by looking at its games in the second grid and noting down by which game does the average point of its last five games go above -5. We do this whole process 100 times and take the average, thats our average recovery. You can see the result of this by running `avg_recovery.py`.

Will finish tomorrow...




