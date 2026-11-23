import time
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import OVSBridge
from mininet.link import TCLink
from mininet.log import setLogLevel


class NetworkTopology(Topo):
    def build(self):
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        s1 = self.addSwitch('s1')

        self.addLink(h1, s1, cls=TCLink, bw=5)
        self.addLink(h2, s1)
        self.addLink(h3, s1)


def run():
    net = Mininet(topo=NetworkTopology(), switch=OVSBridge, controller=None)
    net.start()

    h1, h2, h3 = net.get('h1', 'h2', 'h3')

    print("\nNetwork connectivity")
    net.pingAll()

    h1.cmd('iperf3 -s &')
    time.sleep(2)

    print("\nNormal traffic")
    print(h2.cmd(f'iperf3 -c {h1.IP()} -t 5'))

    print("\nHigh traffic")
    print(h3.cmd(f'iperf3 -c {h1.IP()} -P 5 -t 5'))

    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    run()
