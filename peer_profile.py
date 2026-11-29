from rdflib import Graph
from rdflib.namespace import FOAF, RDF


def load_peer_profile(file_path: str) -> list[str]:
    g = Graph()
    g.parse(file_path, format="turtle")

    friends: list[str] = []
    for person in g.subjects(RDF.type, FOAF.Person):
        for friend in g.objects(person, FOAF.knows):
            friends.append(str(friend))

    return friends


if __name__ == "__main__":
    trusted_peers = load_peer_profile("node1.ttl")
    print(f"Loaded trusted connections from FOAF profile: {trusted_peers}") 