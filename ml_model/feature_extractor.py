def extract_features(packet):

    features = {

        "packet_length": len(packet),

        "has_tcp": 1 if packet.haslayer("TCP") else 0,

        "has_udp": 1 if packet.haslayer("UDP") else 0,

        "has_icmp": 1 if packet.haslayer("ICMP") else 0,

    }

    return features