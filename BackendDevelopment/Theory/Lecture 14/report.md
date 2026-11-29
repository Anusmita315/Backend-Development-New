# Lecture 14: Database Schema Design and Normalization

## Objective

Design relational schemas using keys and relationships, then normalize order data to reduce duplicated facts and dependencies.

## Technologies Used

- Relational database concepts
- SQL DDL and DML
- Entity-relationship modeling
- Markdown design notes

## Project Structure

~~~text
Lecture 14/
├── library_schema_design.md
├── library_er_diagram.md
├── library_schema.sql
├── order_normalization.md
└── normalized_orders.sql
~~~

## Implementation

The library design defines Author, Book, Member, Loan, and Book_Author entities. SQL tables implement primary keys, foreign keys, uniqueness constraints, and the Book–Author junction table. The order exercise explains 1NF, 2NF, and 3NF, decomposes the original order data into Customers, Orders, Products, and Order_Details, and provides SQL table definitions and sample inserts.

## Important Code

~~~sql
CREATE TABLE Order_Details (
    order_id INT,
    product_name VARCHAR(100),
    quantity INT NOT NULL,
    PRIMARY KEY (order_id, product_name),
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (product_name) REFERENCES Products(product_name)
);
~~~

## Testing and Verification

These are schema documents and SQL scripts. No database execution log, automated tests, or screenshots were found, so successful execution is not claimed.

## Screenshots / Evidence

No screenshot files were found. Recommended evidence: a rendered ER diagram and database output showing the normalized tables and sample rows.

## Key Learning Outcomes

- Model one-to-many and many-to-many relationships.
- Use primary and foreign keys to preserve relationships.
- Decompose a repeated order table into normalized entities.
- Apply composite keys to order line items.

## Conclusion

The materials provide a library schema and a normalized order schema with supporting design explanations and SQL examples.
