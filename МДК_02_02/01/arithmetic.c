#include <stdio.h>

int main(void) {
    double a, b;
    printf("First number: ");
    if (scanf("%lf", &a) != 1) {
        fprintf(stderr, "Invalid first number\n");
        return 1;
    }
    printf("Second number: ");
    if (scanf("%lf", &b) != 1) {
        fprintf(stderr, "Invalid second number\n");
        return 1;
    }
    printf("Sum: %.10g\n", a + b);
    printf("Difference: %.10g\n", a - b);
    printf("Product: %.10g\n", a * b);
    return 0;
}
