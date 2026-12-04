"""Independent reference for seedsong-remix/1, using Python's standard library."""
from hashlib import blake2b


def digest(data):
    return blake2b(data, digest_size=32, person=b"ckb-default-hash").digest()


def derive(dna_a, dna_b, first_tx_hash, first_index):
    """Parents are supplied in ascending Spore ID order; arguments are raw bytes."""
    if any(len(value) != 32 for value in (dna_a, dna_b, first_tx_hash)):
        raise ValueError("DNA and transaction hash must be 32 bytes")
    seed = digest(dna_a + dna_b + first_tx_hash + first_index.to_bytes(4, "little"))
    choices = digest(seed + b"inherit")
    mutations = digest(seed + b"mutate")
    child = bytearray(seed)
    for i in (*range(6), *range(10, 20)):
        child[i] = (dna_b if choices[i] & 1 else dna_a)[i]
        if choices[i] >> 4 == 0:
            child[i] = mutations[i]
    return bytes(child)
