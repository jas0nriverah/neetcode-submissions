class Solution {
public:
    vector<int> getSums(vector<int>& nums,
                        int start, int end, int target) {
        vector<int> sums = {0};

        for (int i = start; i < end; i++) {
            vector<int> shifted;

            for (int s : sums) {
                if (s + nums[i] > target)
                    break;

                shifted.push_back(s + nums[i]);
            }

            vector<int> merged;

            // Merge while eliminating duplicate sums
            set_union(sums.begin(), sums.end(),
                      shifted.begin(), shifted.end(),
                      back_inserter(merged));

            sums = move(merged);
        }

        return sums;
    }

    bool canPartition(vector<int>& nums) {
        int total = accumulate(nums.begin(), nums.end(), 0);

        if (total % 2 != 0)
            return false;

        int target = total / 2;
        int mid = nums.size() / 2;

        auto left = getSums(nums, 0, mid, target);
        auto right = getSums(nums, mid, nums.size(), target);

        int i = 0;
        int j = right.size() - 1;

        while (i < left.size() && j >= 0) {
            int sum = left[i] + right[j];

            if (sum == target)
                return true;

            if (sum < target)
                i++;
            else
                j--;
        }

        return false;
    }
};