public class Main {
    static long secondLargest(long[] nums) {
        long p1 = Long.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            if (p1 < nums[i]) {
                p1 = nums[i];
            }
        }

        long p2 = Long.MIN_VALUE;   
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != p1 && nums[i] > p2) {
                p2 = nums[i];
            }
        }

       if (p2 == Long.MIN_VALUE) return -1;
       else return p2;
    }

    public static void main(String[] args) {
        System.out.println(secondLargest(new long[]{4L, 9L, 9L, 6L}));
    }
}
