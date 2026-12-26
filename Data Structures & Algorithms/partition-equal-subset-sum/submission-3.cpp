class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int total = accumulate(nums.begin(), nums.end(), 0);

        if (total & 1) return false;

        int target = total / 2;

        bitset<2501> dp(1);

        for (int num : nums) {
            dp |= dp << num;

            if (dp[target]) return true;
        }

        return false;
    }
};