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
        System.out.println(maxWindowSum(numbers, 5)); // expected 20
        System.out.println(maxWindowSum(numbers, 1)); // expected 10
        System.out.println(maxWindowSum(new int[] {-5, -2, -9}, 1)); // expected -2
        try {
            maxWindowSum(numbers, 6);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage()); // expected an error for k=6
        }
    }
}
