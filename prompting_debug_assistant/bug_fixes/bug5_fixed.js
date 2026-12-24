function calculateTotal(prices) {
    let total = 0;

    for (const price of prices) {
        total += Number(price);
    }

    return total;
}

const prices = ["10.50", "20.00", "5.25"];
const total = calculateTotal(prices);

console.log("Shopping cart prices:", prices);
console.log("Total: $" + total);
