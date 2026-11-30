# Lab Experiment 13A: Mongoose User Management

## Objective and problem
Demonstrate signup, login lookup, and user listing through an Express app backed by MongoDB and a Mongoose model.

## Concepts and tools
Node.js, Express.js, Mongoose, MongoDB, JavaScript, schema/model definition, required/unique fields, document save/find, duplicate-key handling.

## Files
- `server.js` — MongoDB connection, User schema/model, forms, signup/login/list handlers.
- `package.json`, `package-lock.json` — Express/Mongoose dependencies.
- `report.md` — experiment report.

## Setup and run
Run `npm install`, start MongoDB locally at `mongodb://localhost:27017/userdb`, then run `node server.js`. The app listens on port 3000. MongoDB must be running separately.

## Routes and expected output
GET `/` shows forms; POST `/signup` creates a user; POST `/login` looks up a username and compares the password; GET `/users` lists stored users. Output depends on database connectivity. No app execution or automated tests were performed for this documentation update.

## Observations and result
The schema marks username/email required and unique and sets `createdAt` by default. Passwords are stored/compared as plain text and there is no session auth, so this is not production-ready authentication.
