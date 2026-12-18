---
title: Centurion
weight: 1
repo: centurion
summary: Run coding agents in Lua workflows and replay the steps they took.
---
Three agents each write a file. How do you tell whether they ran at the same time?

That’s one of the questions I built Centurion to answer. A Lua workflow describes which steps can run together and which have to wait. The [underlying C++ engine](https://github.com/locusipse/centurion-engine) records each result in SQLite. On replay, the workflow can use those results without calling the model again.

In [Colours](https://locusipse.com/writing/colours/), all three sessions overlapped for 9.525 seconds. The timestamps let me measure something the finished files couldn’t tell me.

[Explore Centurion at Locus Ipse](https://locusipse.com/projects/centurion/)
