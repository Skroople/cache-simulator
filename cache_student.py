import math

class CacheBlock:
    def __init__(self):
        self.valid = False  # True if this cache line holds valid data
        self.tag = 0  # Tag bits of the address stored in this line
        self.lru_counter = 0  # Optional: track recency for replacement (your choice)


class Cache:
    def __init__(self, capacity, block_size, associativity):
        self.capacity = capacity  # Total cache size in bytes (4096 for submission)
        self.block_size = block_size  # Bytes per cache block (must be power of 2)
        self.associativity = associativity  # Ways per set (blocks per set)

        # --- STUDENT IMPLEMENTATION: constructor setup ---
        self.sets = self.capacity // (self.block_size * self.associativity)
        self.offset_bits = int(math.log2(self.block_size))
        self.index_bits = int(math.log2(self.sets)) if self.sets > 0 else 0
        self.directory = [[CacheBlock() for _ in range(self.associativity)] for _ in range(self.sets)]
        # --- END STUDENT IMPLEMENTATION ---

    def access(self, address: int) -> bool:
        # --- STUDENT IMPLEMENTATION: cache access ---
        index = (address >> self.offset_bits) & ((1 << self.index_bits) - 1) if self.index_bits > 0 else 0
        tag = address >> (self.offset_bits + self.index_bits)

        for block in self.directory[index]:
            if block.valid:
                block.lru_counter += 1

        for block in self.directory[index]:
            if block.valid and block.tag == tag:
                block.lru_counter = 0
                return True

        best_block = None
        max_lru = -1
        for block in self.directory[index]:
            if not block.valid:
                best_block = block
                break
            if block.lru_counter > max_lru:
                max_lru = block.lru_counter
                best_block = block

        best_block.valid = True
        best_block.tag = tag
        best_block.lru_counter = 0
        return False
        # --- END STUDENT IMPLEMENTATION ---


# Create your 4096-byte submission cache here (required for grading):
submission_cache = Cache(4096, 1024, 2)
