#include <stdio.h>
#include <string.h>

void vuln_function(char *input) {
    char buffer[16];
    strcpy(buffer, input);  // Potential buffer overflow
    printf("Input: %s\n", buffer);
}

int main(int argc, char **argv) {
    if (argc < 2) {
        printf("Usage: %s <input>\n", argv[0]);
        return 1;
    }
    vuln_function(argv[1]);
    return 0;
}
