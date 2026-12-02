# MiniNetOps
Python based network simulation, traffic analysis, and performance testing using Mininet, iperf3, and Linux

## Task 1: Network Connectivity
Ran `python3 project.py` (Mininet: 3 hosts h1/h2/h3 + 1 switch s1).
`pingAll()` result: **0% dropped (6/6 received)**; all three hosts can reach each other.

![Task 1 - pingAll](img/task1_ping.png)

## Task 2: Normal Traffic
h1 ran the iperf3 server; h2 ran `iperf3 -c 10.0.0.1 -t 5`.
Bandwidth: **15.0 Gbits/sec** (sender and receiver, 8.76 GBytes in 5.03 s).

![Task 2 - Normal traffic](img/task2_normal.png)

## Task 3 - High Traffic Testing

The high traffic test uses five parallel TCP connections from h3 to h1. I ran the test using iperf3 for 5 seconds to measure the total bandwidth.

Command:
`iperf3 -c 10.0.0.1 -P 5 -t 5`

Results:
- Normal traffic: 56.9 Gbits/sec
- High traffic: 88.1 Gbits/sec

The five parallel connections produced higher aggregate throughput than the single connection.

![High Traffic Results](img/task3-high-traffic.png)

## Task 4 - Bandwidth Modification

For this task, I modified the connection between h1 and s1 using TCLink and set the bandwidth limit to 5 Mbps.

The modified connection in `modified.py` is:

`self.addLink(h1, s1, cls=TCLink, bw=5)`

After applying the change, I ran the tests again.

Results:
- Configured bandwidth: 5 Mbps
- Network connectivity: 0% packet loss
- Normal traffic receiver: 3.49 Mbits/sec
- High traffic receiver: 2.48 Mbits/sec

The modified network showed much lower throughput than the original network. The results demonstrate how limiting bandwidth affects network performance.

### Bandwidth Configuration

![Bandwidth Configuration](img/task4-bandwidth.png)

### Modified Network Results

![Modified Network Results](img/task4-bandwidth-results.png)


### Task 5: Compare Results
<table> <tr> <th align="left">Scenario</th> <th align="left">Command</th> <th align="left">Bandwidth</th> </tr> <tr> <td>Normal traffic</td> <td><code>iperf3 -c 10.0.0.1 -t 5</code></td> <td>56.9 Gbits/sec</td> </tr> <tr> <td>High traffic</td> <td><code>iperf3 -c 10.0.0.1 -P 5 -t 5</code></td> <td>88.1 Gbits/sec</td> </tr> <tr> <td>After change, normal traffic</td> <td><code>iperf3 -c 10.0.0.1 -t 5</code></td> <td>3.49 Mbits/sec</td> </tr> <tr> <td>After change, high traffic</td> <td><code>iperf3 -c 10.0.0.1 -P 5 -t 5</code></td> <td>2.48 Mbits/sec</td> </tr> </table>

All numbers are from the receiver. For high traffic we used the [SUM] line.

For the change we limited the h1 to s1 link to 5 Mbps with bw=5.

- Normal traffic went from 56.9 Gbits/sec down to 3.49 Mbits/sec, which is over 16,000 times lower.
- High traffic went from 88.1 Gbits/sec down to 2.48 Mbits/sec. The 5 streams all share the same 5 Mbps link, and the receiver took 6.77 seconds instead of 5.
- Before the change, the 5 streams gave a higher total than 1 stream (88.1 vs 56.9 Gbits/sec), but each stream was slower (about 16 to 19 Gbits/sec). They also had 565 retransmissions, while the single stream had 0.

