int dense_switch(int val) {
    int result = 0;
    switch (val) {
        case 0:
            result += 0 * 2;
            break;
        case 1:
            result += 1 * 2;
            break;
        case 2:
            result += 2 * 2;
            break;
        default:
            result = -1;
    }
    return result;
}
