# 2026

**2026-12-01 18:23:03** - As usual, I'm using
[aocd](https://pypi.org/project/advent-of-code-data/) to fetch my data.

## Day 1

[`day_01.py`]
As usual, Day 1 is pretty easy. Python's Counter makes this a trivial problem.

## Day 2

[`day_02.py`]

This wasn't really awful, except that I was *very* tired. If you've ever coded
on too-little sleep then you know. Part 1 was pretty trivial again. Previous
AOC's exposed me to deque and I almost never use it, but if you need it it's
great.

The biggest thing that tripped me up was not realizing I needed to
`rotate(-1)`.

## Day 3

[d`ay_03.py`]

All in all, not *too* bad. In prior years I may have just given up at this
point because the effort wasn't really proportionate to the reward of just
like... some fake internet points.

Part A was, again, pretty trivial.

Part B I actually figured out the skewed part pretty quick. What I struggled
with was incorporating the skew into the overall process. I'm pretty certain
there are some *faster* ways to do it -- I'm likely doing duplicate work when
generating squares. Pre-computing all of the square coordinates and then
comparing values would likely be much faster, but I probably won't come back
and play with it. I did think about using `textual` to help visualize the
problem process. :shrug:


## Day 4

[`day_04.py`]

This one may be a bit more of a livestream thought process. I'm coming into
this slightly more prepared; one of my SaltStack friends said it was a bit
confusing, also didn't get great sleep last night. Knowing my brain is gonna be
foggy and the puzzle tricky means I'm gonna have to make sure I'm doing simple
things.

THe first thing I notice is that I'm going to need to break things down. I'm
starting to run this offline, though I do have the page and examples loaded.

I want to ensure that my puzzle input matches the expected output; `assert
result == 16`.

I was thinking about doing splitlines but honestly that doesn't matter too much
for this problem since each line is distinct. Just using `io` and doing `for
line in file:`  is actually probably better. So I'll do that.

So now I can break it down into lines. I know that the color pattern is
`roygbv` (RIP indigo), so I know that I'm going to need to build my pattern out
of that.

If it's going to be repeating maybe I can use zip? Or izip/`zip_longest`? Well,
`zip_longest` is to just keep returning the `fillvalue` so that won't work very
well. I should go ahead and add `from itertools import *` to my template
though.

Oh, `logging` + `lnav` will probably be more useful than just print logging
from here on out so I'm going to take that approach. `/tmp/aoc.log` is probably
a good approach and `basicConfig` will handle setting all of that up for me.

Okay, so now let's take a look at the sequences. Well, what if I multiply out
this pattern to try and build a pattern? I'm thinking if I do something like

    roygbvroygbv
    rgbrgbrgbr

Then I can slowly whittle down the non-matching values in the pattern until I
get what matches, e.g. remove the `o` and have:

    rygbvrygbv
    rgbrgbrgbr

then `y` to make `rgbv`

    rgbvrgbvrg
    rgbrgbrgbr

Finally `s/v//` for `rgb`:

    rgbrgbrgbrgb
    rgbrgbrgbr

And hey look, we match now!

So... oh hey! I just used `deque` which I think should iterate forever? If
that's the case then I can actually just build a list:

    order = list('roygbv')

And then turn that into a deque... and I guess I can pop the value out of the
deque? 🤔 Might be overcomplicating it.

Okay, so looks like deque doesn't... oh hey there's `itertools.repeat`. That's
exactly what I want. Oh wait no it isn't. I need cycle. Apparently it's been
too long since I've been in here 😅 and I don't even need zip_longest!

I should be able to use `break/else` in the zipped sequence to find this
pattern.

Though. Now that I'm thinking a bit more -- are there tricks? I'm starting from
the longest; I should start from the shortest:

    rrrrrrrrr
    rgbrgbrgbr

Then `rg`:

    rgrgrgrgrg
    rgbrgbrgbr

And finally, `rgb`. I should be able to use islice for this. Let's play?

    >>> from itertools import islice
    >>> for thing in islice('smooth'):
    ...     print(thing)
    ...
    Traceback (most recent call last):
      File "<python-input-1>", line 1, in <module>
        for thing in islice('smooth'):
                     ~~~~~~^^^^^^^^^^
    TypeError: islice expected at least 2 arguments, got 1

Ah, so is stop the length? Oh. I guess I don't even really need that I can just
slice it myself, derp.

### 2026-12-04 07:37:10

Oooo. Okay so I'm on the right track here but clearly made a goof. I'm trying
to simply remove whatever doesn't match instead of removing... huh. Looking
back at the instructions it could actually be any sequence. `bvbg` repeats, and
there aren't any other colors. So `roygbv` doesn't have anything to do with the
order. Derp.

So scaling it back, what I need to do is:

1. Find the order that letters appear
2. Find the shortest sequence of those letters that match the line

I had initially thought a tree might be useful in this problem, and I still
think it might? Though I'm not 100% certain how it would apply.

### 2026-12-04 07:52:20

Okay; I think this is the right track. Let's start with the *minimum* length,
which is simply a set of the unique possible letters.

If the number is less than 2 (0 or 1) then we can simply return 1.

### 2026-12-04 08:04:27

Okay, I can use permutations to check the shortest patterns. I'd probably end
out doing repeated work if we do that for each letter that we can add, though.
But maybe not. I definitely need to re-implement my pattern checking with the
cycle though. That part worked a treat.

### 2026-12-04 08:09:21

Okay, that worked great for the short sequences. Let's just try brute force and
see if adding new letters is a pain.

### 2026-12-04 08:12:55

I'm thinking that there's a good approach to be had for grabbing the longest
sequence from the barcode and trying those with adding letters.

After all, we know that it has to be in there. For instance

    ??bg?v??

This *must* contain `bg` as a sequence. So trying `vgb` and `bgv` makes sense.

### 2026-12-04 09:25:19

Took a bit of a break, but I was right. We were too high. But I'm on the right
track about a tree/bfs approach I think. 

We know:

1. `?` means any or every letter.
2. `*` any letter matches that letter.
3. Any sequence of two letters requires that sequence in the final answer.
4. Sequences at the start of the pattern must start our minimum sequence.
5. Any other sequence can appear roughly anywhere.

sooo.

Let's check for the ones that we don't /know/. I'm going to start with the ones
that I'm actually probably sure of.

### 2026-12-04 09:40:48

Looks like that's fine. Every one of those looks correct, so it's going to be
one of the weirder cases. Looks like there are ~590 that I'm not positive
about. Oh. I see. There are some that I didn't find at all.

    ??rr??v

Huh. That doesn't make sense, I'm deffo not doing the right matching there
since that 100% should be found. `vrr`? `vvrr` for sure.

Okay, logging says that it only looked for `rvr, `rvv` and `rvrv` which isn't
right. Let's add some more logging.

### 2026-12-04 09:53:59

Okay something is *definitely* wrong here. It tries `vrvr` and then never hits
combinations again. Or rather, passes on through, so clearly I don't grok how
that one works.

Ah. Yeah - it's not what I thought; `itertools.combinations('blerp', 40)` yeets
itself. That's what's going on. I need to use `product` with `repeat` instead.

I'm still going to be doing extra work, though, I think? Though that went fast.
Cool, heck yeah!

### 2026-12-04 10:05:55

On to part B. Oh criminy lol. I may have to go through with the refactor here
XD

### 2026-12-04 10:10:53

Oh that *definitely* needs help. 20s or so and we weren't even close to done
with the example that only needs 16 long.

My data is 20,000 chars long.

### 2026-12-04 10:35:45

Okay, so I think I'm seeing the right approach here. I'm pretty certain that I
want to take the pattern that I know I have to start with and then start adding
letters that I need to add. That might actually be wrong and I need to use some
kind of tree to assemble the existing patterns up into the full pattern, but
we're going to try this approach. I just need to change my match to return the
index/letter of the mismatch.

### 2026-12-04 10:40:57

Okay, I'm going to need to see the matching bits side by side (or top and
bottom).

### 2026-12-04 10:49:13

Ahhhhh. I see that what I need to do is start filling in the matching barcode.
I know where it starts, and I may not know what needs to have between this
letter and the next, but I can find out!

So I can walk the two patterns that way.

### 2026-12-04 11:16:34

Okay, so this is definitely heading in the right direction.

I was just thinking that I could use the `? ` in the pattern against the final
barcode, and that's true but I definitely have to check because it *could* be
multiple letters.

For instance:

    rro???g?g?rrob??gyg?rrog??gvg?
    rrob??g?

We know things like this:

    rro
    rro???g

Huh... okay so I was thinking that it *could* be:

    rrob??g
       ^   

And maybe that's true! I guess we'll take this approach and see if it works;
eagerly filling up the pattern. So here we'd choose the above and then... Hrm.

Okay I was thinking that we might be able to know that `b` is the next letter
but is that true? We at least know that we need to hit up to the `g` but maybe
that's not right because our pattern *could* change if we extend. So it might
end out at:

    rro???g?g?rrob??gyg
       ^

As the pattern, and then the `b` is wrong. 

Hey but what about bisection?

If we take the full pattern we can divide it in half, half, half, half
searching to see if it matches?

### 2026-12-04 13:04:34

🤦 Okay. That was ridiculous.

I know there's a better way to do that but... oof.

It's pretty obvious that by this point making a choice to name things was no
longer important. I had the epiphany that I didn't really need to get the
*actual* barcode sequence. `?` was a red herring. We can find the minimum
pattern to start with, and then we can start reaching from there. I could have
also ensured that we had all of the required letters but... turns out I didn't
need to.

## Day 5

[`day_05.py`]

Okay, so we want to know all the numbers we can reach with 3 button presses?
That sounds like a tree. Do we want a tree?

Or dynamic programming, I suppose. But let's give recursion a shot here.

### 2026-12-05 10:10:52

Okay, looks like we're pretty OK here. I think I have a function for apply
button to value.

### 2026-12-05 10:21:24

Okay, application function is fine (first time using a match case in Python)
but this recursive approach isn't right.

My base case: We have 1 press left. We should return the current state,
modified by each button press.

Otherwise, return every state after button press for each button in the
buttons.

### 2026-12-05 10:34:28

Yeah, that's not working well. I'm pretty sure our search is far too deep. Even
with LRU cache I'm doing too much work here. Let's pivot to a DP approach

### 2026-12-05 10:46:50

Yep. that worked. Shouldn't be too much more difficult to extend this. Funny
thing is it might have been easy to modify the recursive approach to just use
the same function but hey, whatever.

### 2026-12-05 10:56:07

Ah, sweet. Had a slight goof where I was doing `to_add` instead of
`to_add.difference(states)`, but got that sorted, easy peasy lemon squeezy.


## Day 6

[`day_06.py`]

This one looks interesting. Unless I'm mistaken, there will be a bit of trick
to it, but maybe not.

Stepping through the example:

    7--8

Then


    7--8--6--9

And now we can't just keep going in lines. We could randomly choose:

          1--4
          |
    7--8--6--9

And now, how do we connect 5 to 7 and 6? We could shift stuff around...

          1--4
          |
       8--6--9
          |
       5--7
       
But it's not obvious. We'll have to think about it. I don't think that anything
is going to have more than 4 connections, since they're orthogonally connected.
I guess I'll do a quick check

### 2026-12-05 23:49:11

Yep, 4 is the most, so we know they're gonna be on the inside. We might need to
look at some kind of flip but I don't know if we'll need that for sure. There
should be 4 corners... More than 4 with 2, but those aren't completely
accurate, becuase 2-3 == 3-2. Maybe I should switch to edges instead. Except
that won't really work, since each edge just has two lights. But the lights
could be connected differently before I know that my 2 is accurate.

### 2026-12-06 08:56:22

Okay, a quick data-fix. I know that each "light" connects to other ones, and
that 2->3 == 3->2.

It's possible that the data contains both links. So I think I'm going to make
an arbitrary decision that the links come from the smallest numbers. So the
above example, as far as we got it:

    {1: {4, 6},
    #No 4, since it doesn't connect to any "larger" numbers
     5: {7},
     6: {7, 8, 9},
    }

So 6 doesn't keep the connection to... okay so thinking about it, that doesn't
make any sense. I could navigate it that way but what I actually need to do is
go fill in those missing(?) links that I wasn't sure about last night.

### 2026-12-06 09:06:14

Okay, we haz it working. I have too many things with "connection" in their name
and had goofed with

        for conn in all_connections:
            all_connections[conn].add(node)

Do you see what the problem would be?

Anyway, that confirms that the most any node gets is 4 connections.

### 2026-12-06 09:08:43

Flippin' sweet. Our data does, in fact, only have 4 "corners", i.e. nodes that
have only two connections.

So the next task is to determine which of the nodes are kitty-corner. Catty
corner? Opposite corners?

The easy answer should be just based on distance. Given:

    4--9--2
    |  |  |
    1--6--5
    |  |  |
    3--8--7

3 is 2 edgets from 4, but 4 edges from 2. Also 2 edges from 7. So it should be
pretty trivial to get those numbers.

### 2026-12-06 10:36:19

Hm. Not sure I like this corner code, I think it might read better refactored.
But maybe not.

### 2026-12-06 12:21:15

Been doing other things, coming to look at this for a bit, I think I want to
track threads... oh. Now that's a thought.

I *should* know what only has 3 connections, which would be edge pieces. So I
can just pick a corner and start building out the chart. Hmmmm! Lemme try that.

### 2026-12-06 14:20:43

Oh. I don't need to seek. I can *know*.

I just need to convert graph to map. Give me a corner, any corner. How about 7?
Or 2.

    2

Let's do it both ways:

I can pick 5 and work my way across:

    2--5--7

Now I can go over the row - 2 only has 9 left

    2--5--7
    |
    9

5 only has 6 left

    2--5--7
    |  |
    9--6

And 7 only has 8

    2--5--7
    |  |  |
    9--6--8

We build up the rest of the map like this.

### 2026-12-07 10:58:21

Programming while watching a TV show doesn't work very well.

### 2026-12-07 11:20:10

Okay, so I need to get part 2 sorted, theres a few problems that I can see
right now:

1. Translation
2. Orientation
3. Transformation/flipping

Let's get just oriented first. Where are we even?

I think the first thing we need to do is move to the "lowest left" IoW, 0,0 is
at the bottom left. So whichever number/id has the smallest x/y, we need to
figure out where that needs to move to.

Technically we should figure out if we need to flip/rotate first, but it will
be easier to find that out when we're in the correct place.

### 2026-12-07 16:55:47

I *think* I might be able to just math this out (without looking up the
formula).

Translation (moving the grid around) is just taking x,y and adding an
offset/vector.

A flip is just multiplying x/y (either or both) by -1, basically? I think
there's some other maths involved there. But I should be able to detect that by
using the `shift_to` points.

### 2026-12-07 17:10:12

Ahhh. I see; I wasn't trying to grab the full offset, just for some random
element. We actually know what the origin element is (`grid[0][0]`, sort of).
And its coordinate is `(0,0)`, duh. So the origin `shift_to` *is* the offset.

### 2026-12-07 17:22:21

Yep! Currently the translation puts our origin correctly, but we may need to
mirror or flip. Let's think about this for a minute:

**one**

        C
        
    A   B

**two**

    C   B
        
    A   

**three**

    B   C
        
    A   

**four**

        B
        
    A   C

I think these are the types of changes we can have. Obviously the origin, A,
has to be the origin. Though thinking about it, the origin ID doesn't *have* to be
at `(0,0)`, though it is for this basic example. I did have that right, I was
just looking at the wrong thing, I think.

So let's math this... let's use `(1,1)` as the origin, so we can have some
proper offset:


     2        C

     1    A   B

     0
       0  1   2

Let's say we have the correct orientation as:

    A: (2,2)
    B: (2,3)
    C: (3,2)

I think that means swap row/col to mirror about XY? But how do we know if we
need to flip? I think 

### 2026-12-07 23:28:15

Derrrrrrrpppp. Somehow I got a typo in there and then back in there. Oh well,
done!

## Day 7

[`day_07.py`]

### 2026-12-08 01:12:13

yeeeh. This is gonna be some fun. We've got a lot of work to do here; part A
was pretty easy but it looks like we're gonna need to do a class-based
approach to easily dig through this data.

We went from a pretty staightforward link to a new approach where X isn't one
of the `A->D`. I wondered about the `H` in the example data.

- WayneWerner, 2026-12-08

### 2026-12-08 09:06:50

Okay, pretty sure that class based recurion is going to be the easiest thing here.

If we know our `where` then we can simply return it, otherwise we're gonna have
to compute the `where` using the `how` of our `relations`.

It would, of course, be possible to write it sans classes, but sometimes that's
just the easiest way to follow the process.

So let's get this started; we generally have the parsing done already, there
are probably some length calculations we need to change but let's give this a
shot.


### 2026-12-08 10:22:20

I definitely have a recursion issue here. I know it's with some of the tricky
data; I had hoped it would be pretty straightforward, but it looks like I need
to dig down through the connections... the `repr` of my items pretty quickly
shows some recursive links:


    Mark(
        name="PNHQ",
        how="surrounding",
        relations={
            "next": Mark(
                name="MFPM",
                how="between",
                relations={
                    "left": Mark(
                        name="RGH",
                        how="surrounding",
                        relations={
                            "next": Mark(
                                name="MFPM", how="between", relations={...}, where=None
                            ),
                            "far": Mark(
                                name="PNHQ", how="surrounding", relations={...}, where=None
                            ),
                        },
                        where=None,
                    ),
                    "right": Mark(
                        name="PNHQ", how="surrounding", relations={...}, where=None
                    ),
                },
                where=None,
            ),
            "far": Mark(
                name="RGH",
                how="surrounding",
                relations={
                    "next": Mark(
                        name="MFPM",
                        how="between",
                        relations={
                            "left": Mark(
                                name="RGH", how="surrounding", relations={...}, where=None
                            ),
                            "right": Mark(
                                name="PNHQ", how="surrounding", relations={...}, where=None
                            ),
                        },
                        where=None,
                    ),
                    "far": Mark(
                        name="PNHQ", how="surrounding", relations={...}, where=None
                    ),
                },
                where=None,
            ),
        },
        where=None,
    )

There doesn't seem to be a way with the way I'm storing my data to nail that
down.

### 2026-12-08 11:01:16

Well, I tried to just iterate over data but it looks like the puzzle input has
a different format/expectation.

Hm. I know what I'm missing; let's check the missng list data to see if there
are any elements I *do* know about.

### 2026-12-08 11:07:55

OK so it looks like I might be missing something as `VVBFFM` reports that we know
both sides! So that should have been computed. Let's find out.

### 2026-12-08 11:11:25

Okay we *definitely know that there is something going on with this. I'm
probably just not correctly updating things because instructions does tell me
that

    VVBFFM is between FR and QFNRM

And I know the coords for both `FR` and `QFNRM`.

I'm probably just putting `VVBFFM` in with the wrong relationship.

### 2026-12-08 11:15:02

Yeeeep. That's definitely what's happening here. Telling me that CFW HMRHK
are the ones, which I'm guessing might be a *different* between... 

    VVBFFM is between CFW and HMRHK

Yup. So it looks like between needs to be a list, instead.

### 2026-12-08 11:42:51

I thought I was close but something is very wrong here. I'm going to give it a
break and come back to it. I could probably do it the other way - look at the
positions that I know and then build out anything that I don't know, until I've
found the target.

### 2026-12-09 16:59:21

Okay, getting back from this after Day 9. Let's take a look-see at the
"growing" option. This is gonna be a fun thing to see if there are any tricks;
things where we can't know where they really are. Nothing to try except to try
it!

### 2026-12-09 18:10:22

Okay, so this was an attempt on the easy mode. It got us somewhere, but not far
enough I fear.

### 2026-12-09 19:01:28

Oh. I think I see. Maybe. Do I? Ugh. The solution is tickling at my brain but
it's just not showing up.

At this point I know tha tI'm getting about 1/3 of the coordinates in my
dataset. The problem that I'm facing is that I'm not seeing the way out. There
are a lot of pieces; I'm pretty sure that I can compute the location from here
by jumping to a few other locations but I'm not positive.

Like.... I think what we're seeing is something like:

    A is between C and D
    D is between P and Q
    Q is between R and V
    C is between X and Y

And so we've got this chain of values where we might know, eventually, where the
thing is. Hrrrnnngh. But I'm not certain.

### 2026-12-09 19:17:37

Ack. Okay. I think I see it now. We've got an algebra.

Right?

Or did I just miss a thing?

### 2026-12-09 19:31:41

Working on a theory. Can we see who's needed? Ah, looks like everyone.

### 2026-12-09 19:44:21

Okay, so 4 passes gets us all of the `from` relationships.

### 2026-12-09 19:49:43

OKay. Well, right now we do know that we'll be between some nodes that exist.

### 2026-12-09 19:50:55

Still increasing found after 5 passes, let's keep going

### 2026-12-09 19:52:32

Okay, hit a roadblock on this one. Now we probably need to do the surrounding
one. We may know X is between Y and Z; If we know any two of these we can solve
the rest.

### 2026-12-09 19:58:06

OK we deffo have a surrounding option...

### 2026-12-09 20:01:05

OKay, well we're basicall back where we started. Which is comforting, because
it means that my processes were all doing the right thing, or headed in the
right direction, anyway.

So I guess let's try... Can I run down the references from any point, kind of
like how I do just searching in vim? What is the process? I don't know my own
where-abouts, so I want to check if any of my relationships know about theirs.
Let's just try a silly seek with indent level and see what happens. I expect a
badness and cycles.

### 2026-12-09 20:15:48

Yeeeeh! Recursion cycles hit it for sure. But hey, this is promising!

### 2026-12-09 20:18:20

Yeeep. I think I'm seeing what I thought I would see. I need to look at it
through vim to confirm.

### 2026-12-09 20:33:20

Huuuuuuhhhhh. Am I doing this wrong because I'm focusing on the coordinates
instead of the distances? 

. 

Oh no.

Oh no no no.

I'm gonna hate myself, huh?

### 2026-12-09 22:33:06

Well, it wasn't obviously in the output an the point intersection didn't work
for the coords I chose... I'm not sure what else the "under a giant X" could
mean, because you can't find X, for certain. There *may* be a box out here
somewhere that makes up the corners of an X though. Let's see if we can find a
perfect square somewhere.

### 2026-12-09 22:43:19

Welp. I give right up on this one. I don't even know where to go from here.

---

## Day 8

I guess I can start this before I finish with Day 7. So I'm gonna.

[`day_08.py`]

### 2026-12-08 01:42:26

Yep... part one was trivial. Part 2 is not so good, heeeh.

I think I"m goint to need a tree *here*, but I'm not entirely sure. I do know

    >>> import math
    >>> math.log(100000000000000)
    32.23619130191664

That's suggesting that might work. I also know that I only need 8 for my test,
16 for my length. In theory I might be able to do some kind of cycle? Not
certain.

### 2026-12-09 22:46:29

OK, back here after flopping on day 7.a

We don't have to maintain the *entire* string, we just need to make it long
enough to get to our start. How many steps do we need to take to get to the
target string? What step size are we using?

### 2026-12-09 23:10:55

Way past bedtime, I can tell I'm on the right track, I just need some
sleepytime.

---

## Day 9

[`09.py`]: 09.py

### 2026-12-09 10:09:54

Assuming that part 1 of this one is easy-ish, I'm going to start on this before
I dive back into Day 7.

Okay, so let's change to just the day because typing `day_` is annoying. Quick
check for our data...

### 2026-12-09 10:25:56

Okay looking at the data and the problem it seems highly possible that we're
going to have a silly part of the puzzle where we display the traces, so I
should go ahead and convert to a 2d array so we can start building out the
correct schematic, and then display it for debugging and maybe for part B?

I do also need a func for calcing the μs for print time.

### 2026-12-09 11:00:02

Okay so that's looking right for the small grid sample time, how about the
example solution, should be 1853455... sweet! It does. So my time calc is
right, now we just need to build out the grid...

Fun fact, this is basically the process that I planned to do on Day 7!

### 2026-12-09 11:54:07

Okay, we're getting there. I definitely see that I was just thinking about the
`.` values. I'm going to have to change the knowable part. Right now I'm simply
counting the `.` around but that's not right - consider the `?` here:

    ...#..
    ......
    F?-.F.
    L..7..
    ......
    ...#.

At this point ? may have 2 periods but that doesnt' mean we can just give it a
'|'

Instead we need to ask what are the possible connections? With 2 or less
possible connections we will *know* what the shape should be.

So, possibile shapes:

     .   
   . ? .
     .

Now let's consider the value above. It's blocked if the value above is one of
`#, -, L, J`

For the left, one of `#,|, 7,J`.

For the right, one of `|,L,#,F`.

For below, one of `#,-,F,7`.

So what we need to know is connectable directions for a location. So my
`surrounding` function is good. But I need a different one for connectable
directions UDLR should be fine. I could `above`, `below`, etc. but I don't
think that would help anything.

### 2026-12-09 12:48:51

Okay, nearly there, just forgot the case where we already know connections as
opposed to just possibile.

### 2026-12-09 14:30:39

Hrrrrrrrrm. Looks like all of the samples are perfectly passing which means
that there's a case in the final data that I've got borked. I did have some
directions swapped in the examples. Lemme double check that, I guess.

### 2026-12-09 14:32:45

Ooooh. I bet there's a problem with verifying some things but having an
ambiguous option - it says "since there are already two adjacent traces
connecting to it" but do I have any where there's more than two?

### 2026-12-09 16:10:16

Hrm. Well, that didn't actually take. I did check & started just returning the
...

### 2026-12-09 16:28:38

Not sure what I was talking about there but I think I did find the smoking gun,
and it's basically what I thought.


Look at this `?`

    -7#F--
    7..?7F
    L..F7.

That would look like this:

    -7#F--
    7...7F
    L..F7.

Righ now I'm changing it to:

    -7#F--
    7..F7F
    L7.F7.

Yeah, that's not right. `F` should be `L`.

    -7#F--
    7..L7F
    L7.F7.

Let's think about this dude. It's going to get surrounding:

       F  
      .?7 
       F  

So U + R are definitely connected. So I guess if we have less than 2
connections is when we want to report the optional connections...

### 2026-12-09 16:51:58

Yep! That was it! Gonna jump back to Day 7 now.

[`day_01.py`]: day_01.py
[`day_02.py`]: day_02.py
[`day_03.py`]: day_03.py
[`day_04.py`]: day_04.py
[`day_05.py`]: day_05.py
[`day_06.py`]: day_06.py
[`day_07.py`]: day_07.py
[`day_08.py`]: day_08.py
[`09.py`]: 09.py
[`day_10.py`]: day_010.py
[`day_11.py`]: day_011.py
[`day_12.py`]: day_012.py
