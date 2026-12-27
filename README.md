# MiniNetOps

A small virtual network for testing what happens to traffic when one link gets slow.

It uses Mininet to make three computers and a switch inside one Linux machine, then uses iperf3 to measure the speed between them.

```
h1 ----\
h2 ----- s1 (switch)
h3 ----/
```

## Run it

You need Linux with Mininet and iperf3:

```bash
sudo apt install mininet iperf3
```

Normal network:

```bash
sudo python3 project.py
```

Same network, but with h1's link limited to 5 Mbps:

```bash
sudo python3 modified.py
```

Each one checks that all three computers can reach each other, then runs a test with 1 connection and another with 5 at once.

## What we found

| Test | Normal | With the 5 Mbps limit |
|---|---|---|
| 1 connection | 56.9 Gbits/sec | 3.49 Mbits/sec |
| 5 connections | 88.1 Gbits/sec | 2.48 Mbits/sec |

- **One slow link slows everything behind it.** The rest of the network didn't change, but the speed dropped by more than 16,000 times.
- **More connections only help if there's room.** On the normal network, 5 connections moved more data than 1. On the slow link they were fighting over the same 5 Mbps.
- **A ping test isn't enough.** Every ping still worked on the slow network, so it looked fine until we measured the speed.

The normal speeds are so high because the traffic never leaves the machine. You'll get different numbers on yours.

![Normal network](img/normal.png)

![Limited network](img/limited.png)

## Built with

Python, Mininet, iperf3, Linux

Made by a team of three. I worked on the write-up.
