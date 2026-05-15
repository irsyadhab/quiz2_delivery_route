import networkx as nx
import matplotlib.pyplot as plt


def draw_graph(
    graph,
    highlighted_path=None,
    start_node=None,
    destination_nodes=None
):

    G = nx.Graph()

    # ====================================
    # ADD EDGES
    # ====================================

    for node in graph:
        for neighbor, weight in graph[node].items():
            G.add_edge(node, neighbor, weight=weight)

    # ====================================
    # FIXED NODE POSITIONS
    # ====================================

    pos = {

        # CENTER
        "Warehouse": (0, 0),

        # LEFT
        "Station": (-4, 0),
        "Airport": (-7, 0),

        # TOP
        "Cafe": (0, 3),
        "Hotel": (-2, 5),
        "Restaurant": (2, 5),

        # RIGHT
        "Mall": (4, 0),
        "School": (7, 0),
        "Apartment": (10, 0),
        "Park": (10, -3),

        # BOTTOM
        "Office": (0, -4),
        "Hospital": (-3, -7),
        "Library": (3, -7),
        "Supermarket": (0, -10),
        "University": (3, -11)
    }

    # ====================================
    # CLEAR OLD WINDOWS
    # ====================================

    plt.close('all')

    fig = plt.figure(figsize=(14, 10))

    # ====================================
    # DRAW NORMAL EDGES
    # ====================================

    nx.draw_networkx_edges(
        G,
        pos,
        edge_color='gray',
        width=2
    )

    # ====================================
    # DRAW HIGHLIGHTED PATH
    # ====================================

    if highlighted_path:

        path_edges = list(zip(
            highlighted_path,
            highlighted_path[1:]
        ))

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=path_edges,
            edge_color='red',
            width=5
        )

    # ====================================
    # DEFAULT NODE COLORS
    # ====================================

    node_colors = []

    for node in G.nodes():

        # START NODE
        if node == start_node:
            node_colors.append('green')

        # DESTINATION NODES
        elif (
            destination_nodes and
            node in destination_nodes
        ):
            node_colors.append('orange')

        # NORMAL NODE
        else:
            node_colors.append('lightblue')

    # ====================================
    # DRAW NODES
    # ====================================

    nx.draw_networkx_nodes(
        G,
        pos,
        node_color=node_colors,
        node_size=3000
    )

    # ====================================
    # DRAW LABELS
    # ====================================

    nx.draw_networkx_labels(
        G,
        pos,
        font_size=10,
        font_weight='bold'
    )

    # ====================================
    # EDGE LABELS
    # ====================================

    edge_labels = nx.get_edge_attributes(
        G,
        'weight'
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels,
        font_size=10
    )

    # ====================================
    # TITLE
    # ====================================

    plt.title(
        "Smart Delivery Route Planner",
        fontsize=18,
        fontweight='bold'
    )

    plt.axis('off')

    plt.tight_layout()

    plt.show(block=False)