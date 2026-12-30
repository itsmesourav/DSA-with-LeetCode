
class Solution {
    public String kthDistinct(String[] arr, int k) {
        HashMap<String, Integer> freq = new HashMap<>();

        // Step 1: Count frequency of each string
        for (String s : arr) {
            freq.put(s, freq.getOrDefault(s, 0) + 1);
        }

        // Step 2: Find kth distinct string
        for (String s : arr) {
            if (freq.get(s) == 1) {
                k--;

                if (k == 0) {
                    return s;
                }
            }
        }

        return "";
    }
}
