const assert = require("node:assert/strict");
const mongoose = require("mongoose");

const Student = require("./models/student");
const { Post } = require("./models/post");

async function getValidationError(document) {
  try {
    await document.validate();
    return null;
  } catch (error) {
    return error;
  }
}

async function main() {
  const validStudent = new Student({
    name: "Aarav Sharma",
    email: "aarav@example.com",
    branch: "CSE",
    age: 20,
  });
  assert.equal(await getValidationError(validStudent), null);

  const invalidStudent = new Student({
    name: "A",
    email: "not-an-email",
    branch: "ARTS",
    age: 12,
  });
  const studentError = await getValidationError(invalidStudent);
  assert.ok(studentError);
  assert.ok(studentError.errors.name);
  assert.ok(studentError.errors.email);
  assert.ok(studentError.errors.branch);
  assert.ok(studentError.errors.age);

  const hasUniqueEmailIndex = Student.schema.indexes().some(
    ([keys, options]) => keys.email === 1 && options.unique === true
  );
  assert.equal(hasUniqueEmailIndex, true);

  const validPost = new Post({
    title: "Data Modeling Basics",
    body: "A short introduction to documents and relationships.",
    author: new mongoose.Types.ObjectId(),
    comments: [{ authorName: "Diya", text: "Helpful explanation." }],
  });
  assert.equal(await getValidationError(validPost), null);

  const invalidPost = new Post({
    title: "",
    author: "not-an-object-id",
    comments: [{ authorName: "", text: "" }],
  });
  const postError = await getValidationError(invalidPost);
  assert.ok(postError);
  assert.ok(postError.errors.title);
  assert.ok(postError.errors.body);
  assert.ok(postError.errors.author);
  assert.ok(postError.errors["comments.0.authorName"]);
  assert.ok(postError.errors["comments.0.text"]);

  console.log(
    "Mongoose validation checks passed: valid/invalid Student, unique index, valid/invalid Post and Comment."
  );
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
