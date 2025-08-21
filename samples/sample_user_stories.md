# Sample user stories (Login & Checkout)

US-01: As a registered user, I can log in with email and password so that I can access my account.
Acceptance:
- Valid credentials authenticate successfully.
- Invalid password shows an error and does not log in.
- Rate limiting after 5 failed attempts.

US-02: As a shopper, I can add items to cart and complete checkout with a credit card.
Acceptance:
- Required fields: name, address, card number, expiry, cvv.
- Show validation errors for missing/invalid fields.
- Orders persist to database with an order ID.
