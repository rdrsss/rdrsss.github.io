---
title: About
layout: about
summary: I’m Manuel Rodriguez. I’ve worked on game engines, online games and insurance software. I also build tools for coding agents at Locus Ipse.
---
I’m Manuel Rodriguez. I write software, mostly in Go and C++. I started out working on a game engine. These days I lead a backend team at Openly and build [Locus Ipse](https://locusipse.com/).

## A million players

How do you test a multiplayer game at scale before anyone can play it? That was one of my jobs ahead of the launch of *Fallout 76*.

I built a load tester that gave each simulated player a separate connection. We could run up to a million sessions at once. Some of the most useful things we learned came from looking at a single request. Why were we asking the database for something we’d just read? Which of those trips could we skip?

I’d come to Bethesda by way of BattleCry and, before that, IllFonic, where I worked on matchmaking and player progression for *Friday the 13th: The Game*. Earlier still, I worked on encrypted file sharing at Tent.is and developer tools for HeroEngine at Idea Fabrik.

## What the files leave out

Now I find myself asking a similar question about coding agents. If three agents each write a file, how can I tell whether they actually worked at the same time?

That question turned into [a small experiment](https://locusipse.com/writing/colours/). The answer was in the timing of the sessions. For just over nine seconds, all three were running.

That’s the kind of thing I’m exploring at [Locus Ipse](/projects/). I want to be able to follow a piece of work from the first version of a requirement to the moment someone checks the result.
