
# Online Grocery Ordering System
## Test Cases

### Test Case 1: Valid Product Selection

Test Case ID: TC-01

Requirement ID: BR-01

Precondition: The system is running and products are available.

Test Data:
- Product: Rice
- Price: 2.000 OMR
- Quantity: 2

Test Steps:
1. Run the program.
2. Select product number 1.
3. Enter quantity 2.
4. Check the displayed cost.

Expected Result:
The system should calculate and display 4.000 OMR.

### Test Case 2: Invalid Product Selection

Test Case ID: TC-02

Requirement ID: BR-01

Precondition: The system is running.

Test Data:
- Product number: 9

Test Steps:
1. Run the program.
2. Enter product number 9.

Expected Result:
The system should display an invalid product number message.

### Test Case 3: Invalid Quantity

Test Case ID: TC-03

Requirement ID: BR-01

Precondition: The system is running.

Test Data:
- Product: Milk
- Quantity: 0

Test Steps:
1. Run the program.
2. Select product number 2.
3. Enter quantity 0.

Expected Result:
The system should display an invalid quantity message.

### Test Case 4: Discount Applied

Test Case ID: TC-04

Requirement ID: BR-02

Precondition: The system is running.

Test Data:
- Order subtotal: 10.000 OMR

Test Steps:
1. Select products with a total value of 10.000 OMR.
2. Finish the order.
3. Check the discount.

Expected Result:
The system should apply a 10% discount (1.000 OMR) and display a final total of 9.000 OMR.

### Test Case 5: No Discount Applied

Test Case ID: TC-05

Requirement ID: BR-02

Precondition: The system is running.

Test Data:
- Order subtotal: 8.000 OMR

Test Steps:
1. Select products with a total value of 8.000 OMR.
2. Finish the order.
3. Check the discount.

Expected Result:
The system should apply no discount and display a final total of 8.000 OMR.
