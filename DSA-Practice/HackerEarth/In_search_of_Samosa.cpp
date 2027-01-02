/*
 * Problem   : In search of Samosa
 * Platform  : HackerEarth
 * Link      : https://www.hackerearth.com/practice/algorithms/greedy/basics-of-greedy-algorithms/practice-problems/algorithm/in-search-of-samosa-pledge-easy-3/
 * Difficulty: Easy
 * Topics    : Greedy, Sorting
 * Date      : 2027-01-02
 *
 * Approach  : Greedy. To maximize the number of samosas bought with budget K,
 *             sort the prices in ascending order and buy the cheapest first,
 *             stopping when the next price exceeds the remaining budget.
 *
 * Time      : O(N log N), dominated by sorting
 * Space     : O(N) for storing the prices
 */


// ----------------------------------------------- Solution ----------------------------------------------------------


#include <iostream>
#include <algorithm>
using namespace std;

int main() {
    int num, k;
    cin >> num >> k; 

    int cost[1000];
    for (int i = 0; i < num; i++) {
        cin >> cost[i];
    }

    sort(cost, cost + num);   

    int eaten = 0;
    while (eaten < num && cost[eaten] <= k) {
        k -= cost[eaten];
        eaten++;
    }

    cout << eaten << endl;
    return 0;
}
