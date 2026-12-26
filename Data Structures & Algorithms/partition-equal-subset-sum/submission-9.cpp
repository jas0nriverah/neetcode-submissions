class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int total = accumulate(nums.begin(), nums.end(), 0);

        if (total & 1) return false;

        int target = total / 2;

        if (*max_element(nums.begin(), nums.end()) > target)
            return false;

        uint64_t dp[40] = {1};
        int high = 0;

        for (int x : nums) {
            high = min(target, high + x);

            for (int i = high / 64; i >= 0; --i) {
                uint64_t shifted = dp[i] << x;

                if (i > 0)
                    shifted |= dp[i - 1] >> (64 - x);

                dp[i] |= shifted;
            }

            if ((dp[target / 64] >> (target % 64)) & 1)
                return true;
        }

        return false;
    }
};