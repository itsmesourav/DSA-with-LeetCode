class Solution {
    public int secondHighest(String s) {
        Set<Integer> digits = new HashSet<>();

        for (char ch : s.toCharArray()) {
            if(Character.isDigit(ch)) {
                digits.add(ch - '0');
            }
        }

        List<Integer> list = new ArrayList<>(digits);
        Collections.sort(list, Collections.reverseOrder());

        if (list.size() < 2){
            return - 1;
        }

        return list.get(1);
    }
}