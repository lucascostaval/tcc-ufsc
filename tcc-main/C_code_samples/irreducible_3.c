int irreducible_flow(int x) {
    int state = 0;
    node_0:
    if (x > 10) goto node_1;
    else goto node_2;
    node_1:
    x += 1;
    goto node_2;
    node_2:
    return x;
}
