class Solution {
    public int countSubstrings(String s) {
        int ret = 0;
        for (int i = 0; i < s.length(); i++) {
            ret++;
            char curr = s.charAt(i);
            int l = i-1;
            int r = i+1;
            while (l >= 0 && r < s.length()) {
                if (s.charAt(l) == s.charAt(r)) {
                    ret++;
                    l--;
                    r++;
                } else {
                    break;
                }
            }
            l = i-1; r = i+1;
            // check middle value, if it's 2 letters
            if (l >= 0 && s.charAt(l) == curr) {
                ret++;
                l--;
                while (l >= 0 && r < s.length()) {
                    if (s.charAt(l) == s.charAt(r)) {
                        ret++;
                        l--;
                        r++;
                    } else {
                        break;
                    }
                }
            }
        }
        return ret;
    }
}
