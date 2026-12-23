#include <assert.h>
#include <string.h>
#include "../src/rules.h"
int main(void) {
    assert(mr_valid_rules(""));
    assert(mr_valid_rules("192.168.2.5,64,100000 192.168.2.6,1500,500"));
    assert(!mr_valid_rules("1.2.3.4,64,64 1.2.3.4,65,65"));
    assert(!mr_valid_rules("1.2.3.4,64,64;"));
    assert(!mr_valid_rules("256.1.1.1,64,64"));
    assert(!mr_valid_rules("1.2.3.4,63,64"));
    assert(!mr_valid_rules("1.2.3.4,100001,64"));
    assert(!mr_valid_rules("1.2.3.04,64,64"));
    return 0;
}
