'''Reconstruct a signer from its shards.'''
def reconstruct(shards):
    return "".join(s.strip() for s in shards if s.strip())
