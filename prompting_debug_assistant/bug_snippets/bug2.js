function calculateDiscount(price, discount) {
    const discountAmount = price * (discount / 100);
    const finalPrice = price + discountAmount;

    return finalPrice;
}

const price = 100;
const discount = 20;
const result = calculateDiscount(price, discount);

console.log(`Original price: $${price}`);
console.log(`Discount: ${discount}%`);
console.log(`Final price: $${result}`);
