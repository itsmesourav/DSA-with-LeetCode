
class Solution(object):
    def minimumBuckets(self, hamsters):
        n = len(hamsters)
        hamsters = list(hamsters)
        buckets = 0

        for i in range(n):

            if hamsters[i] == 'B':
                continue

            if hamsters[i] == 'H':

                # Already fed by left bucket
                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                # Place bucket on right
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'B'
                    buckets += 1

                # Otherwise place bucket on left
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'B'
                    buckets += 1

                else:
                    return -1

        return buckets