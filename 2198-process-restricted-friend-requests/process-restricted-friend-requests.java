
class Solution {
    public boolean[] friendRequests(int n, int[][] restrictions, int[][] requests) {

        int[] parent = new int[n];

        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }

        boolean[] result = new boolean[requests.length];

        for (int i = 0; i < requests.length; i++) {

            int u = requests[i][0];
            int v = requests[i][1];

            int pu = find(parent, u);
            int pv = find(parent, v);

            // Already in the same group
            if (pu == pv) {
                result[i] = true;
                continue;
            }

            boolean possible = true;

            // Check all restrictions
            for (int[] r : restrictions) {

                int px = find(parent, r[0]);
                int py = find(parent, r[1]);

                if ((px == pu && py == pv) ||
                    (px == pv && py == pu)) {

                    possible = false;
                    break;
                }
            }

            // Merge groups if no restriction is violated
            if (possible) {
                parent[pu] = pv;
                result[i] = true;
            }
        }

        return result;
    }

    private int find(int[] parent, int x) {

        if (parent[x] != x) {
            parent[x] = find(parent, parent[x]);
        }

        return parent[x];
    }
}
