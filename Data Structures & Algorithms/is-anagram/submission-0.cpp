class Solution {
public:
    bool isAnagram(string s, string t) {
        unordered_map<char, int> check;
        for (char c : s)
        {
            check[c]++;
        }
        for (char c : t)
        {
            check[c]--;
        }
        for (auto &p : check)
        {
            if (p.second!=0) return false;
        }
        return true;
    }
};
