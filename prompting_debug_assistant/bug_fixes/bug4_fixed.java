/** Finds the largest sum of k consecutive numbers in an array. */
class MaxWindow {

    static int maxWindowSum(int[] numbers, int k) {
        if (k < 1 || k > numbers.length) {
            throw new IllegalArgumentException("k must be between 1 and " + numbers.length);
        }

        int best = Integer.MIN_VALUE;

        for (int start = 0; start <= numbers.length - k; start++) {
            int sum = 0;
            for (int i = start; i < start + k; i++) {
                sum += numbers[i];
            }
            best = Math.max(best, sum);
        }

        return best;
    }

    public static void main(String[] args) {
        int[] numbers = {1, 2, 3, 4, 10};
        System.out.println(maxWindowSum(numbers, 2)); // expected 14
    }
}
