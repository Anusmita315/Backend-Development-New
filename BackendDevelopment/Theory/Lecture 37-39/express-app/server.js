const express = require("express");

const app = express();
const port = process.env.PORT || 3000;

const students = [
  { id: 1, name: "Aarav", course: "Backend Development" },
  { id: 2, name: "Diya", course: "Backend Development" },
];

app.use((req, res, next) => {
  const startedAt = process.hrtime.bigint();
  res.on("finish", () => {
    const durationMs = Number(process.hrtime.bigint() - startedAt) / 1e6;
    console.log(
      `${req.method} ${req.path} ${res.statusCode} ${durationMs.toFixed(2)}ms`
    );
  });
  next();
});

app.get("/", (req, res) => {
  res.json({
    application: "Student API",
    framework: "Express",
    status: "running",
  });
});

app.get("/health", (req, res) => {
  res.json({ status: "healthy" });
});

app.get("/students", (req, res) => {
  res.json(students);
});

app.listen(port, "0.0.0.0", () => {
  console.log(`Student API (Express) listening on 0.0.0.0:${port}`);
});
