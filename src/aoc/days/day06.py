"""Day 6: https://adventofcode.com/2026/day/6"""

from dataclasses import dataclass
import math
from collections import defaultdict
from typing import List, Mapping, Sequence, Set


@dataclass(frozen=True)
class Connection:
    lhs: int
    rhs: List[int]

    @classmethod
    def from_str(cls, data: str):
        parts = data.split("-")
        return cls(
            int(parts[0]),
            [int(x) for x in parts[1].split(",")],
        )


@dataclass
class Board:
    node_ids: Set[int]
    node_id_to_connections: Mapping[int, Sequence[int]]

    board: List[List[int]]

    @classmethod
    def from_str(cls, data: str):
        node_ids = set()
        node_id_to_connections = defaultdict(list)

        connections = [Connection.from_str(s) for s in data.splitlines()]
        for c in connections:
            node_ids.add(c.lhs)
            for rhs in c.rhs:
                node_ids.add(rhs)
                node_id_to_connections[c.lhs].append(rhs)
                node_id_to_connections[rhs].append(c.lhs)

        return cls(node_ids, node_id_to_connections, [])

    @property
    def size(self) -> int:
        return int(math.sqrt(len(self.node_ids) + 1))

    def fill_board(self):
        board = [[None for _ in range(self.size)] for __ in range(self.size)]

        # there should be exactly 4 nodes with two connections.  find
        # the first one and then start filling the board from there.
        origin_node_id = None
        for node_id, connections in self.node_id_to_connections.items():
            if len(connections) == 2:
                origin_node_id = node_id
                break
        assert origin_node_id is not None
        placed_ids = {origin_node_id}
        board[0][0] = origin_node_id

        # now, fill out the edges.
        next_hor_id = self.node_id_to_connections[origin_node_id][0]
        next_ver_id = self.node_id_to_connections[origin_node_id][1]
        for i in range(1, self.size):
            board[i][0] = next_hor_id
            board[0][i] = next_ver_id
            placed_ids.add(next_hor_id)
            placed_ids.add(next_ver_id)
            for j in self.node_id_to_connections[next_hor_id]:
                if j in placed_ids:
                    continue
                if len(self.node_id_to_connections[j]) > 3:
                    continue
                next_hor_id = j
            for j in self.node_id_to_connections[next_ver_id]:
                if j in placed_ids:
                    continue
                if len(self.node_id_to_connections[j]) > 3:
                    continue
                next_ver_id = j

        # fill out the last two edges
        # horizonal first:
        prior_node_id = board[-1][0]
        for i in range(1, self.size):
            for j in self.node_id_to_connections[prior_node_id]:
                if j in placed_ids:
                    continue
                if len(self.node_id_to_connections[j]) > 3:
                    continue
                board[-1][i] = j
                prior_node_id = j
                placed_ids.add(j)
        # and vertical last:
        prior_node_id = board[0][-1]
        for i in range(1, self.size):
            for j in self.node_id_to_connections[prior_node_id]:
                if j in placed_ids:
                    continue
                if len(self.node_id_to_connections[j]) > 3:
                    continue
                board[i][-1] = j
                prior_node_id = j
                placed_ids.add(j)

        # now fill in the inside.  at this point, when we proceed,
        # each cell will have at least two neighbors already filled
        # in.  this allows us to immediately pick the right node ID.
        for i in range(1, self.size - 1):
            for j in range(1, self.size - 1):
                prior_node_id_1 = board[i - 1][j]
                prior_node_id_2 = board[i][j - 1]
                prior_node_connections_1 = self.node_id_to_connections[prior_node_id_1]
                prior_node_connections_2 = self.node_id_to_connections[prior_node_id_2]
                next_node_set = (
                    set(prior_node_connections_1) & set(prior_node_connections_2)
                ) - placed_ids
                assert len(next_node_set) == 1
                (next_node_id,) = next_node_set
                board[i][j] = next_node_id
                placed_ids.add(next_node_id)
        self.board = board


def part1(data: str):
    board = Board.from_str(data)
    board.fill_board()
    assert board.size % 2 == 1
    return board.board[board.size // 2][board.size // 2]


def part2(data: str):
    # lines = parse(data)
    return None
