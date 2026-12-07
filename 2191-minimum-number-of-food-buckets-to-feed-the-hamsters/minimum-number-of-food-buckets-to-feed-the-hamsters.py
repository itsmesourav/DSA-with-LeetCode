class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # Try placing a bucket to the right to potentially feed hamsters[i + 2]
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 2  # Skip i + 1 (bucket) and i + 2 (already fed if it's 'H')
                # Otherwise, try placing a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                # If neither adjacent spot is available, it's impossible
                else:
                    return -1
            i += 1
            
        return buckets