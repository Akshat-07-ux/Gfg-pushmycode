import random
class RandomizedCollection:

    def __init__(self):
        self.vals: list[int] = []
        self.indices: dict[int, set[int]] = {}

    def insert(self, val: int) -> bool:
        not_present = val not in self.indices or len(self.indices[val]) == 0
        self.indices.setdefault(val, set()).add(len(self.vals))
        self.vals.append(val)
        return not_present
        

    def remove(self, val: int) -> bool:
        if val not in self.indices or not self.indices[val]:
            return False

        remove_idx = self.indices[val].pop()
        last_idx = len(self.vals) - 1
        last_val = self.vals[last_idx]

        if remove_idx != last_idx:
            self.vals[remove_idx] = last_val
            self.indices[last_val].remove(last_idx)
            self.indices[last_val].add(remove_idx)

        self.vals.pop()
        if not self.indices[val]:
            del self.indices[val]

        return True
        

    def getRandom(self) -> int:
        return random.choice(self.vals)


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()