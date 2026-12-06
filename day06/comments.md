# Day 06

## Times

- Silver: ~47:00

- Gold: 27:26

## Experience

Hmm.
Well I woke up like 15 minutes late, still got rank 2 on gold I guess x).
Silver was really really fun, but gold was a little disappointing.

Silver took me quite some time. There probably are shortcuts that allow to
find the center node without having to build the entire grid;
I didn't go with such a shortcut for 2 reasons:
- I could not immediately think of an easy and reliable way to do it (while I could with building the grid),
- and building the grid would very likely be a huge investment for gold.
Pretty happy with my algo there, and again silver was a really really fun challenge.

Now let's talk about gold. First, my bet was right indeed.
But the phrasing of the problem was absolutely terrible (sorry :/).
Unlike usual, nothing was there to help define the coordinates system;
neither an origin, an orientation (even if it's kind of the point, ikr), nor a scale.
And the fact that the test input couldn't really be used to easily understand this made it a whole lot harder as well.
I decided to go for relative coordinates comparisons on a 1-1 scale when I noticed
that the fixed coordinates were *slightly* larger than my grid, and it ended up working.
