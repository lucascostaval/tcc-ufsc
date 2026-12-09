int validate_integer_string(const char *s, int length) {
    if (length <= 0) return 0;
    int i = 0;
    if (s[0] == '-' || s[0] == '+') {
        if (length == 1) return 0;
        i = 1;
    }
    while (i < length) {
        if (s[i] < '0' || s[i] > '9') {
            return 0;
        }
        i++;
    }
    return 1;
}