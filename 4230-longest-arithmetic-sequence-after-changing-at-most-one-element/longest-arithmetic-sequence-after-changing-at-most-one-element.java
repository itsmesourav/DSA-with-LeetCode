class Solution {
    public int longestArithmetic(int[] nums) {
        int n = nums.length;

        // left[i]: length of longest arithmetic subarray ending at i
        int[] left = new int[n];
        left[0] = 1;
        left[1] = 2;
        int ans = 2;

        for (int i = 2; i < n; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) {
                left[i] = left[i - 1] + 1;
            } else {
                left[i] = 2;
            }
            ans = Math.max(ans, left[i]);
        }

        // right[i]: length of longest arithmetic subarray starting at i
        int[] right = new int[n];
        right[n - 1] = 1;
        right[n - 2] = 2;

        for (int i = n - 3; i >= 0; i--) {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) {
                right[i] = right[i + 1] + 1;
            } else {
                right[i] = 2;
            }
        }

        for (int i = 0; i < n; i++) {
            // Case 1: Replace nums[i] to extend the left subarray
            if (i > 0) {
                ans = Math.max(ans, left[i - 1] + 1);
            }
            // Case 2: Replace nums[i] to extend the right subarray
            if (i < n - 1) {
                ans = Math.max(ans, right[i + 1] + 1);
            }
            // Case 3: Replace nums[i] to bridge nums[i - 1] and nums[i + 1]
            if (i > 0 && i < n - 1) {
                int diff = nums[i + 1] - nums[i - 1];
                if (diff % 2 == 0) {
                    int d = diff / 2;
                    int leftLen = (i >= 2 && nums[i - 1] - nums[i - 2] == d) ? left[i - 1] : 1;
                    int rightLen = (i + 2 < n && nums[i + 2] - nums[i + 1] == d) ? right[i + 1] : 1;
                    ans = Math.max(ans, leftLen + 1 + rightLen);
                }
            }
        }

        return ans;
    }
}