## Sun Dec 27
Started today with the official note taking from Spong. Because I knew ahead of time that notation could get confusing if I only understood one, I wrote a section on comparing the Spong and Craig notation for robotics. Then I wrote notes on rotation matrices, and Euler rotation. I started writing some numpy scripts in the repo, but its pretty messy. 

## Mon Dec 28
I spend a lot of today at the library, learning the fundamentals of Forward Kinematics. Within my robotics notebook, I wrote more notes on Euler Angles, and the differnece between ZYX Euler and Roll Pitch and Yaw. I guess its important to unsderstand two different ways at arriving to the same rotation matrix, but I'm a bit confused on if knowing both matters later. Especially because getting the angles from R is done the same way for both. Idk, maybe its imortant somewhere else. 

I also did rotation about arbitrary axis, and learned about the homogenous transform. I already knew what the homogenous transform looked like previous to this, so I found that borning. But what I DID find interseting was the SO(3) and SE(3), aka the special orthogonal group, and the special euclidean group. I've seen that notation before, without fully understanding it, so I dove into that a bit and got a lot better meaning of what those are and why classifying a matrix as SO(3) or SE(3) means specific things. 

I worked out an example problem with transformation matrix by hand, and saved some space in my notebook for doing compound transformation problems by hand, as well as inverse transformations. 

Then I started withe the foward kinematics stuff. I learned how to assign the standard DH convention to an arm, and what revolute vs prismatic joints are. I also got the intuition on how to take a standard DH table, and apply it to an arm to get each coordinate frame. 

Around 5:00PM I was done with the library, and wanted to go home to test things out on the SO-101. I started with setting up my repo as a virtual environment using `uv`. I found that to be cool, but Im still shakey on all the things `uv` can do. I ran the lerobot `find-port` and `calibrate` commands, and named my arm Charlie. 

After, I asked claude to generate a standard DH table for the arm, and coded a script that could take the DH table, and for a 0 degree rotation of each join, plot the coordinate frames on a 3D matplotlib graph. It was super cool, and now 3D MatPlotLib plotting feels a lot more managable. 

After I got that working, I learned the commands to read out angles from the arm which are `get_observatoion()` and `send_action()` both of which use a dictionary as their data structure. I then make `stream_angles.py` to show a real terminal readout of the angles `q` by the SO101's library. In that script I learned about `end="\r"` which is a nifty way to have a print statement refresh in place instead of reprinting on a new line every time.

To continue that, I make a `visualizer.py` script to learn more about `FuncAnimation` and and how to do realtime plotting using it. I got it working where using an `update(_)` function that you pass into `FuncAnimation`, the arm can continuously stream the DH table to the coordinate frame drawer, and it will realtime update with the arm. To pull this off, I needed to disable the arm torques though and maintain the encoder readouts, so I had to use the `arm.bus.disable_torque()` function.

## Tue Dec 29
Today I learned that I have a long way to go in terms of writing larger python projects. I've been spending the morning of today moving around componenets from my code into their own classes and modules (which is a new term I learned today).

I started today with writing down the matrix for MODIFIED DH parameters, so that when I encounter them in the future, I know how to compute them. 

I created a `transforms.py` all by myself that has different classes within it for `Rotation` `FK` and `IK` so that I can place commonly used functions within one file, and only pull in the class of function I need in a given script. This should be reuseable as well in future projects. I make it so for the `FK` class, you can `get_frames` using a DH table, and you can specific with a parameter `convention=` if your table uses the standard DH or modified DH. I think this is called a flag, but Im not sure. Flags might be when running a actual script in the terminal. Huh idk. 

Then I made a `draw.py` where I placed all of the functions that handle drawing coordinate frames, drawing links, and drawing the arm itself in a provided MatPlotLib plot. I also placed a `draw_cylinder()` function in there just in case I want to put the actuators in the visualizer in the future. 

With those created, I got a lot of help from claude to figure out the following:
- how do I integrate my `draw.py` and `transforms.py` into my `/scripts` folder when they are one level higher?
- How can I move the arm to its 0 position in small increments to not damage the motors?
- How can I increase the torque output of the motors themselves?
- What do I have to do to draw the arm and update the motor targets in the same loop?

All of these questions let me to using a lot of AI to get the answers, and I eventually got to working code and a  `robot.py` module under my `so101` package that allows me to move the arm smoothly now (see `position_control.py`). But I realized I had a lot of systems level thinking to wrap my head around with both Python (how to write a good repo, and packagegs) and general robot control (Pos A to Pos B smoothly, how do to it).

Its 2:30PM as of right now. I'll continue later in the day and probaly take some python notes in a python notebook.

Okay im back, its 5:15PM and I've decided to focus mainly on how I'm going to go about my python learning for the next few days. I decided that I want it to be in a notebook, and I've setup the notebook into:

Data types

Numbers and basic types: int, float, complex, bool, range, None
Strings, f-strings, re
Lists, tuples, dicts, sets
collections: deque, defaultdict, Counter
Stacks, queues, heaps (heapq), linked lists, trees
Dataclasses and enums
Bytes and C structs (struct)

Python fundamentals

Loops and comprehensions
Functions
Built-in functions and math
Mutability and copying
Exceptions and try/except
Classes (self, __init__)
Modules, packages, imports
Type hints and naming, from __future__ import annotations

Deeper Python

@staticmethod, @property, decorators
Dunder methods
Inheritance and abstract classes
Generators and iterators
Context managers (with)
threading and queue
GIL and parallelism
Calling C and C++: ctypes, pybind11

Built-in modules

os and pathlib (Path)
sys
argparse
time and loop timing
Logging and debugging
json and CSV
SQLite
socket: sending JSON packets, waiting with select
Terminal keyboard input: termios, select
tkinter

External packages

NumPy arrays
NumPy linear algebra
SciPy, including simulation with solve_ivp
pandas
Matplotlib 2D
Matplotlib 3D and animation
Data analysis and plotting
OpenCV
Rerun
rclpy
I2C and serial
CAN: python-can, cantools

Managers and cleanup

uv and conda
Ruff, pre-commit, Git
pytest
REPL (bpython, IPython, Jupyter)

Layout and design

pyproject.toml, setuptools, folder layout
SOLID and application design

I've gotten the notebook setup so each of these pages is where I can write whatever I learn about these topics, as I learn them. Less of a focus on taking courses and structured learning, but more for application and what I encounter in my own code process. 

I've also found that Jordaine Wisdom was working on a SO101 project as well, and found the link to his repo here [SO101-Leap-Teleop](https://github.com/Jordaine777/so101-leap-teleop). It has a lot of scripts I can look through for inspo. 

Because of that too, I found that there's a mujoco model for the SO101. To get it I just downloaded the full [SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) repo, pulled out just the `SO101` folder in the `Simulation/` folder and added it to my repo under my own `models` folder. Then I added mujoco to my uv environment using `uv pip install mujoco` and ran the mujoco viewer with `python -m mujoco.viewer --mjcf=models/so101/scene.xml`. 

Thats it for today, I think tomorrrow I want to jump back into the robotics learning, and maybe a bit of python. Im finding it hard to learn python because of how much I feel like I dont' know, where the robotics theory stuff is fun/easier because I feel like Im just learning how to apply things I already kinda know. We'll see how tomorrow goes. 

Its 11:39PM, I ended up taking notes on REPL, pyproject.toml, functions, and lists in my Python notebook. Goodnight.

## Wed Dec 30

Starting off the morning at the library learning about the fundamentals of linear transforms, and learning about the Jacobian. So far I've covered what it's primarilly used for (finding singularities, finding forces and torques, and getting joing velocities). I also learned how its important to usually have the jacobain in respect to the base frame, and how to convert back to the base frame using $J_0 = R_{0i} * J_i$. 

My overall understanding of Jacobians so far is that once they are computed for a specific point in space, they can be used to calculate the torque, velocites, and forces at each joint. And one of their key abilities is to help find the **singularities** of a manipulator. 

I've been messing around while trying to construct a Jacobian creation function. And I've realized how nice Jupyter notebooks are for this kind of mathematical coding. I had Claude help make a function that converts Numpy Arrays into LaTeX, which then can be displayed in cells below the code, which is GREAT to make sure that the arrays being computed actually align with what I'm trying to do. However, those np array to latex conversions had a lot of new concepts in them including:
- enumerate()
- zip()
- np.round() to make -0 and +0 -> 0
- np.reshape()
- .join 

I want to take some time tonight to understand these functions, so I can write my own LaTeX conversion functions. I forsee myself doing that a lot in the future. 

I made a function to make a Jacobian!! Its really ugly, and only works for 5DOF robots with all revolute joints, but it got the correct values. Here's what it looks like 
```python
J = np.vstack([np.column_stack([np.cross(Z[0], (P[-1]-P[0])), np.cross(Z[1],(P[-1]-P[1])), np.cross(Z[2],(P[-1]-P[2])), np.cross(Z[3],(P[-1]-P[3])), np.cross(Z[4],(P[-1]-P[4]))]),
                      np.column_stack([Z[0],    Z[1],   Z[2],   Z[3],   Z[4]])])
```

Yeah its very ugly, but I think its good to see how it lays out in code, to see how it actually computes it. I'll remake it later to be more efficient and use loops instead. 

I believe that the method Im using is the partial differentiation method, where Im using the DH table to construct frames (T matricies all in respect to base frame) and then picking apart those frames and applying the $z_{n-1} \times (o_i - o_{n-1})$. 

Im gonna take a break. Come back at 8PM to focus only on Python topics that I want to write down from today. I tomorrow I'll continue the more in depth Jacobian contents in the morning when my brain is fresh. 

Okay I did notes on zip and enumerate so I understand them well now. Also put a snippet of the `display_matrix()` code into the very back of my notebook because getting that function to display matricies in latex is my favorite thing I completed today. Makes me excited to use Jupyter notebooks more. Im calling it there for today. See ya.

Real quick, heres the plan for the rest of the week:
- [ ] More Jacobian Notes (analytical vs geometric, forces and torques, etc)
- [ ] Two DH problems where I practice assigning DH parameters to 3 joint arm. 
- [ ] Learn pytest basics, then code up a pytest for the zero-pose script that move the arm to zero position.
- [ ] GUI backend setup. Make some working buttons, maybe something that launches something else or pritns in the terminal idk.
- [ ] Make Jacobian pytest script
- [ ] 10-pose test + motion scripts
- [ ] Singularity plots

Once these are covered, I will allow myself to start IK. But these MUST be done first.

## Thur Dec 31

Started learning PyTest. Its definitely a cool way to build more robust applications.

Here's my first iteration of a test that checks the excpected output of the robot tip with my FK with how my script computes them: 
```python
@pytest.mark.parametrize("test_input, expected", [([30, 0, 0, 0, 0], [305.3, -176.3, 234.3]), ([0, -20, 0, 0, 0], [292.9, 0, 337.4])])
def test_checkpoint2(test_input, expected):
    dh = Arm.dh_from_q(test_input)
    T, _ = FK.get_frames(dh, convention= "standard")
    tip = T[:3, 3]
    assert np.allclose(tip, expected, atol=0.1)
```

The feedback I got on this testing structure is the following:
- I should use pytest.param() so I can assign IDs and make it more readable
- I should make the parameters multiple lines to make it more readable
- I should use `pytest.approx` rather than `np.allclose` because approx will give me tell me how off a measurement is off by when the test fails. 

The other things I learned are:
- `-v` for verbatim which gives extra info about the tests running
- `-q` for silent which supressed the top header information about versions and stuff
- `@pytest.mark.label` can be used to mark specific tests so you can run groups of them. 
- `pytest.ini` is probably important. But I don't understand much of it yet. <- Found I should ignore this. I use my pyproject.toml file instead.

I've put these pytest learnings in my python notebook, and Im going to spend the remaining 3-5 hours at the library here to do Jacobains, and DH practice. Then I can focus the rest of my week on coding the GUI backend, and IK. 

I just practiced DH parameters. I realized I had a misconception about Z at the end of the tool frame. I though It had to point along the previous link axis, but that's not true. Its more important for it to keep the rules of xi must be perpendicular to both zi-1 and zi, and xi must cross zi-1. That was a good refresher on what crossing looks like in geometric space as well. I got the DH tables mostly right once I got the proper frame axes, but I just flipped a sign on a rotation that was CW instead of CCW. And I misplaceded the theta value for a revolute joint. I also see why DH tables are useful more now because if you optimize them to have as many 0 and 90 as possible, the computations to get your T matrices become a lot simpler. It feels like a really useful way to streamline your future computations. 

Onto Jacobains now. I'm going to take a lot of notes on these, and I want to specifically do some examples where I write out the whole big thing. 