int irreducible_flow(int x) {
    int state = 0;
    node_0:
    if (x > 10) goto node_1;
    else goto node_2;
    node_1:
    x += 1;
    goto node_2;
    node_2:
    x += 2;
    if (x % 2 == 0) goto node_0;
    else goto node_3;
    node_3:
    x += 3;
    goto node_4;
    node_4:
    x += 4;
    if (x % 4 == 0) goto node_0;
    else goto node_5;
    node_5:
    x += 5;
    goto node_6;
    node_6:
    x += 6;
    if (x % 6 == 0) goto node_0;
    else goto node_7;
    node_7:
    x += 7;
    goto node_8;
    node_8:
    x += 8;
    if (x % 8 == 0) goto node_0;
    else goto node_9;
    node_9:
    x += 9;
    goto node_10;
    node_10:
    x += 10;
    if (x % 10 == 0) goto node_0;
    else goto node_11;
    node_11:
    x += 11;
    goto node_12;
    node_12:
    x += 12;
    if (x % 12 == 0) goto node_0;
    else goto node_13;
    node_13:
    x += 13;
    goto node_14;
    node_14:
    return x;
}
