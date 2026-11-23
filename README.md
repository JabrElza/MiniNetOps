# MiniNetOps-
Python based network simulation, traffic analysis, and performance testing using Mininet, iperf3, and Linux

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
